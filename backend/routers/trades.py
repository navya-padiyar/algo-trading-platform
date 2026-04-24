"""
Trades Router - Order Execution & Trade History
Matches frontend expectations from Trading page
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from database import get_db, get_mongodb
from services.trade_service import TradeService
from schemas.request_schemas import PlaceOrderRequest
from schemas.response_schemas import TransactionResponse, SuccessResponse, ErrorResponse
from motor.motor_asyncio import AsyncIOMotorDatabase
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/trades", tags=["trades"])


async def get_current_price(ticker: str, mongodb: AsyncIOMotorDatabase, limit_price: Optional[float] = None, stop_price: Optional[float] = None, order_method: str = "MARKET") -> float:
    """
    Get current market price - FAST VERSION
    Skips slow MongoDB queries, uses price service directly
    """
    # For LIMIT and STOP orders, use the provided price (instant)
    if order_method == "LIMIT" and limit_price:
        return float(limit_price)
    if order_method == "STOP" and stop_price:
        return float(stop_price)
    
    # Use price service directly (fast, no database needed)
    try:
        from services.price_service import PriceService
        price = PriceService.get_current_price(ticker)
        if price and price > 0:
            return float(price)
    except Exception as e:
        logger.debug(f"Price service error: {e}, using generate_price")
    
    # Generate price (always works, no database)
    try:
        from services.price_service import PriceService
        return PriceService.generate_price(ticker)
    except Exception as e:
        logger.warning(f"Price generation failed: {e}, using default")
        # Last resort: return a default price
        return 100.0  # Safe default


@router.post("/place-order", response_model=TransactionResponse)
async def place_order(
    request: PlaceOrderRequest,
    db: Session = Depends(get_db),
    mongodb: AsyncIOMotorDatabase = Depends(get_mongodb)
):
    """
    Place a trade order (BUY/SELL)
    Matches frontend Trading page order placement
    
    Validates:
    - Account exists and has sufficient balance (for BUY)
    - Stock exists (auto-creates if needed)
    - For SELL orders: validates position exists
    - For LIMIT/STOP orders: validates price parameters
    
    Optimized for speed to avoid timeouts.
    """
    import asyncio
    
    try:
        # Validate order parameters (fast, synchronous checks)
        if request.order_method == "LIMIT" and not request.limit_price:
            raise HTTPException(status_code=400, detail="Limit price is required for LIMIT orders")
        if request.order_method == "STOP" and not request.stop_price:
            raise HTTPException(status_code=400, detail="Stop price is required for STOP orders")
        
        # Get current market price (fast, no timeout needed - uses price service)
        current_price = await get_current_price(
            request.ticker, 
            mongodb, 
            request.limit_price, 
            request.stop_price, 
            request.order_method
        )
        
        # Validate SELL orders: check if position exists (with timeout protection)
        if request.trade_type == "SELL":
            try:
                # Run position check in thread pool to avoid blocking
                positions = await asyncio.wait_for(
                    asyncio.to_thread(TradeService.get_account_positions, db, request.account_id),
                    timeout=3.0  # 3 second max for position check
                )
                position = next((p for p in positions if p["ticker"] == request.ticker), None)
                if not position or position["quantity"] < request.quantity:
                    raise HTTPException(
                        status_code=400, 
                        detail=f"Insufficient position. You have {position['quantity'] if position else 0} shares of {request.ticker}, but trying to sell {request.quantity}"
                    )
            except asyncio.TimeoutError:
                logger.warning("Position check timed out, allowing order (will fail in execute_trade if invalid)")
                # Continue - execute_trade will validate
        
        # Execute trade (run in thread pool to avoid blocking event loop)
        try:
            transaction = await asyncio.wait_for(
                asyncio.to_thread(TradeService.execute_trade, db, request, current_price),
                timeout=10.0  # 10 second max for trade execution
            )
            return transaction
        except asyncio.TimeoutError:
            logger.error(f"Trade execution timed out for {request.ticker}")
            raise HTTPException(
                status_code=504,
                detail="Trade execution timed out. Database may be slow. Please try again."
            )
    
    except HTTPException:
        raise
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        error_msg = str(e)
        logger.error(f"Order placement failed: {error_msg}", exc_info=True)
        
        # Provide user-friendly error messages
        if "connection to server" in error_msg.lower() or "postgresql" in error_msg.lower() or "database" in error_msg.lower():
            raise HTTPException(
                status_code=503,
                detail="Database connection error. Please ensure PostgreSQL is running. Use: docker run -d --name postgres-algotrading -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=algotrading -p 5432:5432 postgres:15"
            )
        elif "timeout" in error_msg.lower():
            raise HTTPException(
                status_code=504,
                detail="Request timed out. Please try again."
            )
        else:
            # Generic error - don't expose internal details
            raise HTTPException(
                status_code=500,
                detail="Order placement failed. Please check your inputs and try again."
            )


@router.get("/history", response_model=List[TransactionResponse])
async def get_trade_history(
    account_id: Optional[int] = Query(None),
    ticker: Optional[str] = Query(None),
    start_date: Optional[datetime] = Query(None),
    end_date: Optional[datetime] = Query(None),
    db: Session = Depends(get_db)
):
    """
    Get trade history with filtering options.
    Matches frontend Trades page.
    
    Filters:
    - account_id: Filter by trading account
    - ticker: Filter by stock ticker
    - start_date: Filter transactions from this date
    - end_date: Filter transactions until this date
    """
    from models.sql_models import TransactionLog, Stock
    
    # Start with base query, joining Stock for ticker filtering
    query = db.query(TransactionLog).join(Stock, TransactionLog.stock_id == Stock.stock_id)
    
    # Apply filters
    if account_id:
        query = query.filter(TransactionLog.account_id == account_id)
    if ticker:
        query = query.filter(Stock.ticker == ticker.upper())  # Case-insensitive matching
    if start_date:
        query = query.filter(TransactionLog.timestamp >= start_date)
    if end_date:
        query = query.filter(TransactionLog.timestamp <= end_date)
    
    # Order by most recent first, limit to 100
    transactions = query.order_by(TransactionLog.timestamp.desc()).limit(100).all()
    
    # Build response
    return [
        TransactionResponse(
            transaction_id=tx.transaction_id,
            ticker=tx.stock.ticker,
            trade_type=tx.trade_type.value,
            price=tx.price,
            quantity=tx.quantity,
            timestamp=tx.timestamp,
            commission=tx.commission,
            total_value=tx.total_value,
            model_id=tx.model_id,
            model_name=f"{tx.model.algorithm_name}-{tx.model.version}" if tx.model else None
        )
        for tx in transactions
    ]


