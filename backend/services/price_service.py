"""
Real-Time Price Generation Service
Generates realistic stock prices for demo/presentation purposes
Can be replaced with real market data API integration
"""
import random
import math
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from motor.motor_asyncio import AsyncIOMotorDatabase
import logging

logger = logging.getLogger(__name__)


class PriceService:
    """Service for generating and managing real-time stock prices"""
    
    # Base prices for popular stocks (can be updated from real API)
    BASE_PRICES = {
        "AAPL": 178.0,
        "MSFT": 380.0,
        "GOOGL": 142.0,
        "AMZN": 178.0,
        "TSLA": 250.0,
        "META": 350.0,
        "NVDA": 500.0,
        "NFLX": 450.0,
        "DIS": 95.0,
        "JPM": 150.0,
    }
    
    # Volatility factors (percentage)
    VOLATILITY = {
        "AAPL": 0.5,  # 0.5% volatility
        "MSFT": 0.4,
        "GOOGL": 0.6,
        "AMZN": 0.7,
        "TSLA": 2.0,  # Higher volatility
        "META": 1.0,
        "NVDA": 1.5,
        "NFLX": 1.2,
        "DIS": 0.8,
        "JPM": 0.6,
    }
    
    # Track current prices in memory (for demo)
    _current_prices: Dict[str, float] = {}
    _price_history: Dict[str, List[Dict]] = {}
    
    @classmethod
    def initialize_prices(cls):
        """Initialize prices from base prices"""
        for ticker, base_price in cls.BASE_PRICES.items():
            cls._current_prices[ticker] = base_price
            cls._price_history[ticker] = [{
                "price": base_price,
                "timestamp": datetime.now()
            }]
        logger.info(f"Initialized prices for {len(cls.BASE_PRICES)} stocks")
    
    @classmethod
    def generate_price(cls, ticker: str, base_price: Optional[float] = None) -> float:
        """
        Generate a realistic price using random walk with drift
        
        Uses geometric Brownian motion for realistic price movement
        """
        ticker = ticker.upper()
        
        # Get base price
        if base_price is None:
            if ticker in cls._current_prices:
                base_price = cls._current_prices[ticker]
            elif ticker in cls.BASE_PRICES:
                base_price = cls.BASE_PRICES[ticker]
            else:
                # Default price for unknown stocks
                base_price = 100.0
        
        # Get volatility
        volatility = cls.VOLATILITY.get(ticker, 0.5) / 100.0
        
        # Random walk with slight upward drift
        drift = 0.0001  # Slight positive drift
        random_change = random.gauss(0, volatility)
        change_factor = 1 + drift + random_change
        
        # Calculate new price
        new_price = base_price * change_factor
        
        # Ensure price doesn't go negative or too extreme
        new_price = max(new_price, base_price * 0.5)  # Max 50% drop
        new_price = min(new_price, base_price * 1.5)  # Max 50% gain
        
        # Round to 2 decimal places
        new_price = round(new_price, 2)
        
        # Update current price
        cls._current_prices[ticker] = new_price
        
        # Store in history (keep last 100)
        if ticker not in cls._price_history:
            cls._price_history[ticker] = []
        
        cls._price_history[ticker].append({
            "price": new_price,
            "timestamp": datetime.now()
        })
        
        # Keep only last 100 prices
        if len(cls._price_history[ticker]) > 100:
            cls._price_history[ticker] = cls._price_history[ticker][-100:]
        
        return new_price
    
    @classmethod
    def get_current_price(cls, ticker: str) -> float:
        """Get current price for a ticker"""
        ticker = ticker.upper()
        if ticker in cls._current_prices:
            return cls._current_prices[ticker]
        return cls.generate_price(ticker)
    
    @classmethod
    def get_price_change(cls, ticker: str, current_price: float) -> Dict[str, float]:
        """Calculate price change and percentage"""
        ticker = ticker.upper()
        
        # Get previous price from history
        if ticker in cls._price_history and len(cls._price_history[ticker]) > 1:
            previous_price = cls._price_history[ticker][-2]["price"]
        elif ticker in cls.BASE_PRICES:
            previous_price = cls.BASE_PRICES[ticker]
        else:
            previous_price = current_price
        
        change = current_price - previous_price
        change_percent = (change / previous_price * 100) if previous_price > 0 else 0.0
        
        return {
            "change": round(change, 2),
            "change_percent": round(change_percent, 2),
            "previous_price": previous_price
        }
    
    @classmethod
    async def get_market_prices(
        cls, 
        mongodb: AsyncIOMotorDatabase,
        tickers: Optional[List[str]] = None
    ) -> List[Dict]:
        """
        Get current prices for multiple stocks
        Tries MongoDB first, then generates prices
        """
        if tickers is None:
            tickers = list(cls.BASE_PRICES.keys())
        
        prices = []
        price_collection = mongodb["daily_prices"]
        
        for ticker in tickers:
            ticker = ticker.upper()
            
            # Try to get from MongoDB
            try:
                latest_doc = await price_collection.find_one(
                    {"ticker": ticker},
                    sort=[("date", -1)]
                )
                
                if latest_doc and "close" in latest_doc:
                    current_price = float(latest_doc["close"])
                else:
                    # Generate price if not in MongoDB
                    current_price = cls.generate_price(ticker)
            except Exception as e:
                logger.warning(f"Error fetching price for {ticker}: {e}")
                current_price = cls.generate_price(ticker)
            
            # Calculate change
            change_data = cls.get_price_change(ticker, current_price)
            
            prices.append({
                "ticker": ticker,
                "price": current_price,
                "change": change_data["change"],
                "change_percent": change_data["change_percent"],
                "previous_price": change_data["previous_price"]
            })
        
        return prices
    
    @classmethod
    def get_price_history(cls, ticker: str, minutes: int = 60) -> List[Dict]:
        """Get price history for charting"""
        ticker = ticker.upper()
        
        if ticker not in cls._price_history:
            return []
        
        # Filter by time range
        cutoff_time = datetime.now() - timedelta(minutes=minutes)
        history = [
            entry for entry in cls._price_history[ticker]
            if entry["timestamp"] >= cutoff_time
        ]
        
        return history


# Initialize prices on module load
PriceService.initialize_prices()

