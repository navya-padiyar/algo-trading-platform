"""
Market Data Router - Real-time prices and market overview
Provides market data for frontend display
"""
from fastapi import APIRouter, Depends, Query
from typing import List, Optional
from database import get_mongodb
from services.price_service import PriceService
from motor.motor_asyncio import AsyncIOMotorDatabase
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/market", tags=["market"])


@router.get("/prices")
async def get_market_prices(
    tickers: Optional[str] = Query(None, description="Comma-separated list of tickers"),
    mongodb: AsyncIOMotorDatabase = Depends(get_mongodb)
):
    """
    Get current prices for multiple stocks
    Returns price, change, and change percentage for each ticker
    """
    try:
        ticker_list = None
        if tickers:
            ticker_list = [t.strip().upper() for t in tickers.split(",")]
        
        prices = await PriceService.get_market_prices(mongodb, ticker_list)
        return prices
    except Exception as e:
        logger.error(f"Error fetching market prices: {str(e)}")
        return []


@router.get("/price/{ticker}")
async def get_stock_price(
    ticker: str,
    mongodb: AsyncIOMotorDatabase = Depends(get_mongodb)
):
    """
    Get current price for a single stock
    Includes price, change, and change percentage
    """
    try:
        prices = await PriceService.get_market_prices(mongodb, [ticker.upper()])
        if prices:
            return prices[0]
        else:
            # Generate price if not found
            current_price = PriceService.generate_price(ticker.upper())
            change_data = PriceService.get_price_change(ticker.upper(), current_price)
            return {
                "ticker": ticker.upper(),
                "price": current_price,
                "change": change_data["change"],
                "change_percent": change_data["change_percent"],
                "previous_price": change_data["previous_price"]
            }
    except Exception as e:
        logger.error(f"Error fetching price for {ticker}: {str(e)}")
        return {
            "ticker": ticker.upper(),
            "price": 0.0,
            "change": 0.0,
            "change_percent": 0.0,
            "previous_price": 0.0
        }


@router.get("/overview")
async def get_market_overview(
    limit: int = Query(10, description="Number of stocks to return"),
    mongodb: AsyncIOMotorDatabase = Depends(get_mongodb)
):
    """
    Get market overview with top stocks
    Returns list of stocks with prices and changes
    """
    try:
        # Get popular stocks
        popular_tickers = list(PriceService.BASE_PRICES.keys())[:limit]
        prices = await PriceService.get_market_prices(mongodb, popular_tickers)
        
        # Add company names (simplified - in production, fetch from database)
        company_names = {
            "AAPL": "Apple Inc.",
            "MSFT": "Microsoft Corporation",
            "GOOGL": "Alphabet Inc.",
            "AMZN": "Amazon.com, Inc.",
            "TSLA": "Tesla, Inc.",
            "META": "Meta Platforms, Inc.",
            "NVDA": "NVIDIA Corporation",
            "NFLX": "Netflix, Inc.",
            "DIS": "The Walt Disney Company",
            "JPM": "JPMorgan Chase & Co.",
        }
        
        for price in prices:
            price["company_name"] = company_names.get(price["ticker"], price["ticker"])
        
        return prices
    except Exception as e:
        logger.error(f"Error fetching market overview: {str(e)}")
        return []


@router.get("/price-history/{ticker}")
async def get_price_history(
    ticker: str,
    minutes: int = Query(60, description="Number of minutes of history"),
    mongodb: AsyncIOMotorDatabase = Depends(get_mongodb)
):
    """
    Get price history for charting
    Returns list of price points with timestamps
    """
    try:
        history = PriceService.get_price_history(ticker.upper(), minutes)
        
        # Format for frontend
        formatted_history = [
            {
                "time": entry["timestamp"].isoformat(),
                "price": entry["price"]
            }
            for entry in history
        ]
        
        return formatted_history
    except Exception as e:
        logger.error(f"Error fetching price history for {ticker}: {str(e)}")
        return []

