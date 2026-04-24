"""
Positions Router - Open Positions & P&L
Matches frontend Positions page expectations
"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List
from database import get_db, get_mongodb
from services.trade_service import TradeService
from schemas.response_schemas import PositionResponse
from motor.motor_asyncio import AsyncIOMotorDatabase
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/positions", tags=["positions"])


@router.get("/", response_model=List[PositionResponse])
async def get_positions(
    account_id: int = Query(..., description="Trading account ID"),
    db: Session = Depends(get_db),
    mongodb: AsyncIOMotorDatabase = Depends(get_mongodb)
):
    """
    Get open positions with real-time P&L.
    Matches frontend Positions page.
    
    Calculates:
    - Current market price from MongoDB
    - Unrealized P&L (profit/loss)
    - Position value and exposure percentage
    """
    try:
        # Get positions from SQL
        positions_data = TradeService.get_account_positions(db, account_id)
        
        if not positions_data:
            return []
        
        # Get current prices from MongoDB
        positions = []
        price_collection = mongodb["daily_prices"]
        
        # Calculate total portfolio value for exposure calculation
        total_portfolio_value = 0.0
        position_values = {}
        
        for pos in positions_data:
            ticker = pos["ticker"]
            
            # Get latest price from MongoDB with error handling
            try:
                latest_price_doc = await price_collection.find_one(
                    {"ticker": ticker},
                    sort=[("date", -1)]
                )
                
                if latest_price_doc and "close" in latest_price_doc:
                    current_price = float(latest_price_doc["close"])
                else:
                    # Fallback to entry price if no market data available
                    logger.warning(f"No price data for {ticker}, using entry price")
                    current_price = pos["avg_entry_price"]
            except Exception as e:
                logger.error(f"Error fetching price for {ticker}: {str(e)}")
                current_price = pos["avg_entry_price"]
            
            entry_price = pos["avg_entry_price"]
            quantity = pos["quantity"]
            
            # Calculate P&L
            position_type = "LONG" if quantity > 0 else "SHORT"
            abs_quantity = abs(quantity)
            
            if position_type == "LONG":
                unrealized_pnl = (current_price - entry_price) * abs_quantity
            else:  # SHORT
                unrealized_pnl = (entry_price - current_price) * abs_quantity
            
            # Calculate P&L percentage
            cost_basis = entry_price * abs_quantity
            unrealized_pnl_percent = (unrealized_pnl / cost_basis * 100) if cost_basis > 0 else 0.0
            
            value = current_price * abs_quantity
            position_values[ticker] = value
            total_portfolio_value += value
            
            positions.append(PositionResponse(
                ticker=ticker,
                position_type=position_type,
                quantity=abs_quantity,
                entry_price=entry_price,
                current_price=current_price,
                unrealized_pnl=unrealized_pnl,
                unrealized_pnl_percent=unrealized_pnl_percent,
                value=value,
                exposure_percent=0.0,  # Will calculate below
                model_id=None,  # Could be derived from transactions
                model_name=None
            ))
        
        # Calculate exposure percentages
        if total_portfolio_value > 0:
            for pos_response in positions:
                pos_response.exposure_percent = (position_values[pos_response.ticker] / total_portfolio_value) * 100
        
        return positions
    
    except Exception as e:
        logger.error(f"Error fetching positions: {str(e)}", exc_info=True)
        # Return empty list on error rather than crashing
        return []


