"""
Atomic Trade Execution Service
Ensures Trading_Account balance and Transaction_Log are updated atomically
"""
from sqlalchemy.orm import Session
from sqlalchemy import and_
from decimal import Decimal
from datetime import datetime
from typing import Optional
from models.sql_models import (
    Stock, TradingAccount, TransactionLog, PredictionModel,
    TradeType, SectorRef
)
from schemas.request_schemas import PlaceOrderRequest
from schemas.response_schemas import TransactionResponse, ErrorResponse
import logging

logger = logging.getLogger(__name__)


class TradeService:
    """Service for executing trades atomically"""

    @staticmethod
    def execute_trade(db: Session, request: PlaceOrderRequest, current_price: float) -> TransactionResponse:
        """
        Execute a trade atomically:
        1. Validate account balance (for BUY orders)
        2. Update Trading_Account balance
        3. Create Transaction_Log entry
        All in a single database transaction
        """
        # Get stock (auto-create if doesn't exist)
        stock = db.query(Stock).filter(Stock.ticker == request.ticker).first()
        if not stock:
            # Auto-create stock if it doesn't exist
            logger.warning(f"Stock {request.ticker} not found, creating it...")
            # Get default sector (Technology)
            sector = db.query(SectorRef).filter(SectorRef.sector_name == "Technology").first()
            if not sector:
                # Create Technology sector if it doesn't exist
                sector = SectorRef(sector_name="Technology")
                db.add(sector)
                db.commit()
                db.refresh(sector)
            
            stock = Stock(
                ticker=request.ticker,
                company_name=f"{request.ticker} Inc.",
                sector_id=sector.sector_id
            )
            db.add(stock)
            db.commit()
            db.refresh(stock)
            logger.info(f"Auto-created stock: {request.ticker} (ID: {stock.stock_id})")

        # Get account
        account = db.query(TradingAccount).filter(
            TradingAccount.account_id == request.account_id
        ).first()
        if not account:
            raise ValueError(f"Account {request.account_id} not found")

        # Get model (optional)
        model = None
        if request.model_id:
            model = db.query(PredictionModel).filter(
                PredictionModel.model_id == request.model_id
            ).first()

        # Calculate trade values
        price = Decimal(str(current_price))
        quantity = request.quantity
        total_value = price * quantity
        
        # Calculate commission (0.1% as per frontend)
        commission = total_value * Decimal("0.001")
        total_cost = total_value + commission

        # Validate balance for BUY orders
        if request.trade_type == "BUY":
            if account.current_balance < total_cost:
                raise ValueError(
                    f"Insufficient balance. Required: {total_cost}, Available: {account.current_balance}"
                )

        # Atomic transaction (optimized for speed)
        try:
            # Update account balance
            if request.trade_type == "BUY":
                account.current_balance -= total_cost
            else:  # SELL
                account.current_balance += (total_value - commission)
            
            account.updated_at = datetime.utcnow()

            # Create transaction log entry (minimal fields for speed)
            transaction = TransactionLog(
                stock_id=stock.stock_id,
                model_id=request.model_id if request.model_id else None,
                account_id=account.account_id,
                trade_type=TradeType(request.trade_type),
                price=price,
                quantity=quantity,
                commission=commission,
                total_value=total_value,
                timestamp=datetime.utcnow()
            )
            # Add transaction and commit (optimized)
            db.add(transaction)
            db.flush()  # Flush to get transaction_id without full commit
            db.commit()  # Commit both account update and transaction
            db.refresh(transaction)

            logger.info(
                f"Trade executed: {request.trade_type} {quantity} {request.ticker} @ {price}"
            )

            # Build response
            return TransactionResponse(
                transaction_id=transaction.transaction_id,
                ticker=request.ticker,
                trade_type=request.trade_type,
                price=transaction.price,
                quantity=transaction.quantity,
                timestamp=transaction.timestamp,
                commission=transaction.commission,
                total_value=transaction.total_value,
                model_id=transaction.model_id,
                model_name=model.algorithm_name + "-" + model.version if model else None
            )

        except Exception as e:
            db.rollback()
            logger.error(f"Trade execution failed: {str(e)}")
            raise

    @staticmethod
    def get_account_positions(db: Session, account_id: int) -> list:
        """
        Calculate current positions from transaction log using FIFO (First In First Out) method.
        Aggregates BUY/SELL transactions to determine net position and average entry price.
        
        Returns:
            List of position dictionaries with:
            - ticker: Stock ticker symbol
            - quantity: Net position quantity (positive for LONG, negative for SHORT)
            - avg_entry_price: Average entry price (weighted by quantity)
            - total_cost: Total cost basis for the position
        """
        transactions = db.query(TransactionLog).filter(
            TransactionLog.account_id == account_id
        ).order_by(TransactionLog.timestamp).all()

        # Aggregate positions by ticker using FIFO
        positions = {}
        for tx in transactions:
            ticker = tx.stock.ticker
            if ticker not in positions:
                positions[ticker] = {
                    "quantity": 0,
                    "total_cost": Decimal("0"),
                    "transactions": []
                }
            
            if tx.trade_type == TradeType.BUY:
                # BUY: Add to position
                positions[ticker]["quantity"] += tx.quantity
                positions[ticker]["total_cost"] += tx.total_value
            else:  # SELL
                # SELL: Reduce position using FIFO cost basis
                current_qty = positions[ticker]["quantity"]
                current_cost = positions[ticker]["total_cost"]
                
                if current_qty <= 0:
                    # No position to sell - this shouldn't happen if validation is correct
                    logger.warning(f"Attempted to sell {tx.quantity} {ticker} but position is {current_qty}")
                    continue
                
                # Calculate average cost per share before the sell
                avg_cost_per_share = current_cost / current_qty if current_qty > 0 else Decimal("0")
                
                # Reduce quantity
                positions[ticker]["quantity"] -= tx.quantity
                
                # Reduce cost basis proportionally (FIFO: sell oldest shares first)
                shares_sold = min(tx.quantity, current_qty)
                cost_reduction = avg_cost_per_share * shares_sold
                positions[ticker]["total_cost"] -= cost_reduction
                
                # Ensure cost basis doesn't go negative
                if positions[ticker]["total_cost"] < 0:
                    positions[ticker]["total_cost"] = Decimal("0")
            
            positions[ticker]["transactions"].append(tx)

        # Filter out zero positions and format
        result = []
        for ticker, pos in positions.items():
            if pos["quantity"] != 0:
                # Calculate average entry price
                avg_entry = pos["total_cost"] / abs(pos["quantity"]) if pos["quantity"] != 0 else Decimal("0")
                result.append({
                    "ticker": ticker,
                    "quantity": pos["quantity"],
                    "avg_entry_price": float(avg_entry),
                    "total_cost": float(pos["total_cost"])
                })

        return result


