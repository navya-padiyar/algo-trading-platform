"""
BCNF-Normalized SQL Models (PostgreSQL/SQLAlchemy)
Strict normalization eliminates update anomalies for financial auditability.

Schema Design:
- Stock: {stock_id (PK), ticker (Unique), company_name, sector_id (FK)}
- Sector_Ref: {sector_id (PK), sector_name}
- Prediction_Model: {model_id (PK), algorithm_name, hyperparameters (JSONB), sharpe_ratio}
- Trading_Account: {account_id (PK), account_name, current_balance}
- Transaction_Log: {transaction_id (PK), stock_id(FK), model_id(FK), account_id(FK), trade_type, price, quantity, timestamp}
"""
from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey, JSON, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base
import enum


class TradeType(str, enum.Enum):
    """Trade type enumeration"""
    BUY = "BUY"
    SELL = "SELL"


class ModelStatus(str, enum.Enum):
    """Model status enumeration"""
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    TRAINING = "TRAINING"


# ============================================================================
# Reference Tables (BCNF Normalization)
# ============================================================================

class SectorRef(Base):
    """Sector reference table (normalized)"""
    __tablename__ = "sector_ref"

    sector_id = Column(Integer, primary_key=True, index=True)
    sector_name = Column(String(100), unique=True, nullable=False, index=True)

    # Relationship
    stocks = relationship("Stock", back_populates="sector")


# ============================================================================
# Core Tables
# ============================================================================

class Stock(Base):
    """Stock master table"""
    __tablename__ = "stock"

    stock_id = Column(Integer, primary_key=True, index=True)
    ticker = Column(String(10), unique=True, nullable=False, index=True)
    company_name = Column(String(200), nullable=False)
    sector_id = Column(Integer, ForeignKey("sector_ref.sector_id"), nullable=False)

    # Relationships
    sector = relationship("SectorRef", back_populates="stocks")
    transactions = relationship("TransactionLog", back_populates="stock")


class PredictionModel(Base):
    """ML prediction model registry"""
    __tablename__ = "prediction_model"

    model_id = Column(Integer, primary_key=True, index=True)
    algorithm_name = Column(String(50), nullable=False, index=True)  # e.g., "LSTM", "XGBoost"
    version = Column(String(20), nullable=False)  # e.g., "v2.1"
    status = Column(SQLEnum(ModelStatus), default=ModelStatus.INACTIVE, nullable=False)
    sharpe_ratio = Column(Numeric(10, 4), nullable=True)
    hyperparameters = Column(JSON, nullable=True)  # JSONB in PostgreSQL
    training_date = Column(DateTime(timezone=True), nullable=True)
    total_trades = Column(Integer, default=0)
    win_rate = Column(Numeric(5, 2), nullable=True)  # Percentage

    # Relationships
    transactions = relationship("TransactionLog", back_populates="model")


class TradingAccount(Base):
    """Trading account with balance tracking"""
    __tablename__ = "trading_account"

    account_id = Column(Integer, primary_key=True, index=True)
    account_name = Column(String(100), unique=True, nullable=False)
    current_balance = Column(Numeric(15, 2), default=0.0, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    transactions = relationship("TransactionLog", back_populates="account")


class TransactionLog(Base):
    """
    Immutable transaction log (audit trail)
    Every trade creates a new record - no updates allowed
    """
    __tablename__ = "transaction_log"

    transaction_id = Column(Integer, primary_key=True, index=True)
    stock_id = Column(Integer, ForeignKey("stock.stock_id"), nullable=False, index=True)
    model_id = Column(Integer, ForeignKey("prediction_model.model_id"), nullable=True, index=True)
    account_id = Column(Integer, ForeignKey("trading_account.account_id"), nullable=False, index=True)
    trade_type = Column(SQLEnum(TradeType), nullable=False)
    price = Column(Numeric(15, 4), nullable=False)
    quantity = Column(Integer, nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, index=True)
    
    # Additional metadata
    commission = Column(Numeric(10, 4), default=0.0)
    total_value = Column(Numeric(15, 2), nullable=False)  # price * quantity + commission

    # Relationships
    stock = relationship("Stock", back_populates="transactions")
    model = relationship("PredictionModel", back_populates="transactions")
    account = relationship("TradingAccount", back_populates="transactions")


