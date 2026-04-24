"""
MongoDB Collections for High-Velocity Time-Series Data
Optimized for fast writes and time-range queries
"""
from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, Field


# ============================================================================
# Daily Price Collection (OHLCV)
# ============================================================================

class DailyPrice(BaseModel):
    """Daily OHLCV price data"""
    ticker: str = Field(..., description="Stock ticker symbol")
    date: datetime = Field(..., description="Trading date")
    open: float = Field(..., description="Opening price")
    high: float = Field(..., description="High price")
    low: float = Field(..., description="Low price")
    close: float = Field(..., description="Closing price")
    adj_close: Optional[float] = Field(None, description="Adjusted closing price")
    volume: int = Field(..., description="Trading volume")

    class Config:
        json_schema_extra = {
            "example": {
                "ticker": "AAPL",
                "date": "2024-01-15T00:00:00Z",
                "open": 175.50,
                "high": 178.25,
                "low": 174.80,
                "close": 177.90,
                "adj_close": 177.85,
                "volume": 50000000
            }
        }


# ============================================================================
# Technical Features Collection (Pre-calculated Indicators)
# ============================================================================

class TechnicalFeatures(BaseModel):
    """Pre-calculated technical indicators used as AI model inputs"""
    ticker: str = Field(..., description="Stock ticker symbol")
    date: datetime = Field(..., description="Feature calculation date")
    
    # Technical Indicators
    rsi: Optional[float] = Field(None, description="Relative Strength Index (14-period)")
    macd: Optional[float] = Field(None, description="MACD line")
    macd_signal: Optional[float] = Field(None, description="MACD signal line")
    macd_histogram: Optional[float] = Field(None, description="MACD histogram")
    
    # Moving Averages
    sma_20: Optional[float] = Field(None, description="20-day Simple Moving Average")
    sma_50: Optional[float] = Field(None, description="50-day Simple Moving Average")
    sma_200: Optional[float] = Field(None, description="200-day Simple Moving Average")
    
    # Bollinger Bands
    bb_upper: Optional[float] = Field(None, description="Bollinger Band Upper")
    bb_middle: Optional[float] = Field(None, description="Bollinger Band Middle")
    bb_lower: Optional[float] = Field(None, description="Bollinger Band Lower")
    
    # Volatility
    atr: Optional[float] = Field(None, description="Average True Range (14-period)")
    garman_klass_vol: Optional[float] = Field(None, description="Garman-Klass volatility")
    
    # Volume Indicators
    dollar_volume: Optional[float] = Field(None, description="Dollar volume (price * volume)")
    
    # Factor Model Betas (Fama-French)
    beta_mkt_rf: Optional[float] = Field(None, description="Market risk factor beta")
    beta_smb: Optional[float] = Field(None, description="Small-minus-Big beta")
    beta_hml: Optional[float] = Field(None, description="High-minus-Low beta")
    beta_rmw: Optional[float] = Field(None, description="Robust-minus-Weak beta")
    beta_cma: Optional[float] = Field(None, description="Conservative-minus-Aggressive beta")

    class Config:
        json_schema_extra = {
            "example": {
                "ticker": "AAPL",
                "date": "2024-01-15T00:00:00Z",
                "rsi": 65.5,
                "macd": 0.85,
                "macd_signal": 0.72,
                "macd_histogram": 0.13,
                "sma_20": 175.20,
                "sma_50": 172.80,
                "sma_200": 168.50,
                "bb_upper": 180.50,
                "bb_middle": 175.20,
                "bb_lower": 169.90,
                "atr": 2.85,
                "garman_klass_vol": 0.0012,
                "dollar_volume": 8895000000.0,
                "beta_mkt_rf": 1.15,
                "beta_smb": -0.05,
                "beta_hml": 0.12,
                "beta_rmw": 0.08,
                "beta_cma": -0.03
            }
        }


# ============================================================================
# LSTM Predictions Collection (Model Outputs)
# ============================================================================

class LSTMPrediction(BaseModel):
    """LSTM model price predictions"""
    ticker: str = Field(..., description="Stock ticker symbol")
    date: datetime = Field(..., description="Prediction date")
    prediction: float = Field(..., description="Predicted price")
    confidence: Optional[float] = Field(None, description="Model confidence score (0-1)")
    actual_price: Optional[float] = Field(None, description="Actual price (if available)")
    model_version: Optional[str] = Field(None, description="Model version identifier")

    class Config:
        json_schema_extra = {
            "example": {
                "ticker": "AAPL",
                "date": "2024-01-16T00:00:00Z",
                "prediction": 178.50,
                "confidence": 0.78,
                "actual_price": 177.90,
                "model_version": "LSTM-v2.1"
            }
        }


