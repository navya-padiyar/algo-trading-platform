"""
Pydantic Response Schemas (API Output)
Matches frontend expectations - camelCase for frontend compatibility
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from decimal import Decimal


# ============================================================================
# Stock & Portfolio
# ============================================================================

class StockResponse(BaseModel):
    """Stock information response"""
    stock_id: int
    ticker: str
    company_name: str
    sector_id: int
    sector_name: Optional[str] = None

    class Config:
        from_attributes = True


class PortfolioRow(BaseModel):
    """Portfolio row (matches frontend portfolio.json structure)"""
    ticker: str
    ml_prob: Optional[float] = None
    close: Optional[float] = None


# ============================================================================
# Models
# ============================================================================

class ModelResponse(BaseModel):
    """Prediction model response"""
    model_id: int
    name: str  # algorithm_name + version
    algorithm: str
    version: str
    status: str
    sharpe_ratio: Optional[float] = None
    training_date: Optional[datetime] = None
    total_trades: int = 0
    win_rate: Optional[float] = None
    hyperparameters: Optional[dict] = None

    class Config:
        from_attributes = True
        protected_namespaces = ()


# ============================================================================
# Transactions & Trades
# ============================================================================

class TransactionResponse(BaseModel):
    """Transaction log response"""
    transaction_id: int
    ticker: str
    trade_type: str
    price: Decimal
    quantity: int
    timestamp: datetime
    commission: Decimal
    total_value: Decimal
    model_id: Optional[int] = None
    model_name: Optional[str] = None

    class Config:
        from_attributes = True
        protected_namespaces = ()


# ============================================================================
# Positions
# ============================================================================

class PositionResponse(BaseModel):
    """Open position response"""
    ticker: str
    position_type: str  # LONG or SHORT
    quantity: int
    entry_price: float
    current_price: float
    unrealized_pnl: float
    unrealized_pnl_percent: float
    value: float
    exposure_percent: float
    model_id: Optional[int] = None
    model_name: Optional[str] = None

    class Config:
        protected_namespaces = ()


# ============================================================================
# Analytics
# ============================================================================

class EquityPoint(BaseModel):
    """Equity curve data point"""
    date: str
    portfolio_eq: float
    qqq_eq: Optional[float] = None


class UnsupervisedPoint(BaseModel):
    """Unsupervised strategy equity point"""
    date: str
    strategy_eq: float
    spy_eq: float


class AnalyticsResponse(BaseModel):
    """Analytics dashboard response"""
    total_trades: int
    win_rate: float
    sharpe_ratio: float
    max_drawdown: float
    equity_curve: List[EquityPoint]
    unsupervised_curve: Optional[List[UnsupervisedPoint]] = None
    monthly_pnl: List[dict]
    strategy_comparison: List[dict]


# ============================================================================
# LSTM Predictions
# ============================================================================

class LSTMPredictionResponse(BaseModel):
    """LSTM prediction response"""
    date: str
    ticker: str
    prediction: float
    confidence: Optional[float] = None


# ============================================================================
# Account
# ============================================================================

class AccountResponse(BaseModel):
    """Trading account response"""
    account_id: int
    account_name: str
    current_balance: Decimal
    created_at: datetime

    class Config:
        from_attributes = True


# ============================================================================
# Generic Responses
# ============================================================================

class SuccessResponse(BaseModel):
    """Generic success response"""
    success: bool = True
    message: str


class ErrorResponse(BaseModel):
    """Error response"""
    success: bool = False
    error: str
    details: Optional[str] = None


