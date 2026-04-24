"""
Pydantic Request Schemas (API Input Validation)
Matches frontend expectations (camelCase where needed)
"""
from pydantic import BaseModel, Field, field_validator
from typing import Optional, List
from datetime import datetime
from decimal import Decimal


# ============================================================================
# Trade Execution
# ============================================================================

class PlaceOrderRequest(BaseModel):
    """
    Order placement request from frontend.
    Validates all required fields and order type constraints.
    """
    ticker: str = Field(..., min_length=1, max_length=10, description="Stock ticker symbol (e.g., AAPL)")
    trade_type: str = Field(..., description="BUY or SELL")
    order_method: str = Field(..., description="MARKET, LIMIT, or STOP")
    quantity: int = Field(..., gt=0, le=1000000, description="Number of shares (1 to 1,000,000)")
    limit_price: Optional[float] = Field(None, gt=0, description="Limit price (required for LIMIT orders, must be > 0)")
    stop_price: Optional[float] = Field(None, gt=0, description="Stop price (required for STOP orders, must be > 0)")
    account_id: int = Field(..., gt=0, description="Trading account ID (must be > 0)")
    model_id: Optional[int] = Field(None, gt=0, description="Model that generated the signal (optional)")

    @field_validator('ticker')
    @classmethod
    def validate_ticker(cls, v: str) -> str:
        """Validate and uppercase ticker symbol"""
        if not v or len(v.strip()) == 0:
            raise ValueError('Ticker cannot be empty')
        return v.upper().strip()

    @field_validator('trade_type')
    @classmethod
    def validate_trade_type(cls, v: str) -> str:
        """Validate trade type"""
        v_upper = v.upper()
        if v_upper not in ['BUY', 'SELL']:
            raise ValueError('trade_type must be BUY or SELL')
        return v_upper

    @field_validator('order_method')
    @classmethod
    def validate_order_method(cls, v: str) -> str:
        """Validate order method"""
        v_upper = v.upper()
        if v_upper not in ['MARKET', 'LIMIT', 'STOP']:
            raise ValueError('order_method must be MARKET, LIMIT, or STOP')
        return v_upper

    @field_validator('limit_price', 'stop_price')
    @classmethod
    def validate_order_prices(cls, v: Optional[float]) -> Optional[float]:
        """Validate order prices"""
        if v is not None and v <= 0:
            raise ValueError('Price must be greater than 0')
        return v

    def model_post_init(self, __context):
        """Additional validation after model initialization"""
        order_method = self.order_method.upper()
        if order_method == 'LIMIT' and not self.limit_price:
            raise ValueError('limit_price is required for LIMIT orders')
        if order_method == 'STOP' and not self.stop_price:
            raise ValueError('stop_price is required for STOP orders')

    class Config:
        protected_namespaces = ()
        json_schema_extra = {
            "example": {
                "ticker": "AAPL",
                "trade_type": "BUY",
                "order_method": "MARKET",
                "quantity": 10,
                "limit_price": None,
                "stop_price": None,
                "account_id": 1,
                "model_id": 1
            }
        }


# ============================================================================
# Model Management
# ============================================================================

class CreateModelRequest(BaseModel):
    """Create new prediction model"""
    algorithm_name: str = Field(..., description="Algorithm name (e.g., LSTM, XGBoost)")
    version: str = Field(..., description="Model version")
    hyperparameters: dict = Field(default_factory=dict, description="Model hyperparameters")
    sharpe_ratio: Optional[float] = Field(None, description="Sharpe ratio")
    training_date: Optional[datetime] = Field(None, description="Training date")


class UpdateModelStatusRequest(BaseModel):
    """Update model status"""
    status: str = Field(..., description="ACTIVE or INACTIVE")


# ============================================================================
# Analytics Queries
# ============================================================================

class AnalyticsQueryRequest(BaseModel):
    """Analytics query parameters"""
    start_date: Optional[datetime] = Field(None, description="Start date for analysis")
    end_date: Optional[datetime] = Field(None, description="End date for analysis")
    model_id: Optional[int] = Field(None, description="Filter by model ID")
    ticker: Optional[str] = Field(None, description="Filter by ticker")

    class Config:
        protected_namespaces = ()


# ============================================================================
# LSTM Pipeline
# ============================================================================

class LSTMPipelineRequest(BaseModel):
    """LSTM pipeline execution request (matches frontend API)"""
    top_k: int = Field(..., gt=0, description="Number of top stocks to select")
    train_end_date: str = Field(..., description="Training end date (YYYY-MM-DD)")
    test_end_date: str = Field(..., description="Test end date (YYYY-MM-DD)")


