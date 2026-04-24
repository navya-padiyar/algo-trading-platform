"""
Analytics Aggregator Service
Joins SQL (model performance, transactions) with NoSQL (price trends, features)
"""
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from motor.motor_asyncio import AsyncIOMotorDatabase
from datetime import datetime, timedelta
from typing import List, Optional
from collections import defaultdict
from models.sql_models import TransactionLog, PredictionModel, Stock, TradingAccount
from schemas.response_schemas import (
    AnalyticsResponse, EquityPoint, UnsupervisedPoint
)
import logging

logger = logging.getLogger(__name__)


class AnalyticsService:
    """Service for aggregating analytics from SQL + NoSQL"""

    @staticmethod
    async def get_equity_curve(
        db: Session,
        mongodb: AsyncIOMotorDatabase,
        account_id: int,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> List[EquityPoint]:
        """
        Get equity curve from MongoDB (migrated from CSV)
        Falls back to calculating from transactions if not in MongoDB
        """
        collection = mongodb["equity_curves"]
        
        # Try to get from MongoDB first
        query = {"type": "portfolio_vs_qqq"}
        if start_date:
            query["date"] = {"$gte": start_date.isoformat()}
        if end_date:
            if "date" in query and isinstance(query["date"], dict):
                query["date"]["$lte"] = end_date.isoformat()
            else:
                query["date"] = {"$lte": end_date.isoformat()}
        
        cursor = collection.find(query).sort("date", 1)
        equity_curve = []
        
        async for doc in cursor:
            date_str = doc.get("date", "")
            if isinstance(date_str, str) and "T" in date_str:
                date_str = date_str.split("T")[0]
            
            equity_curve.append(EquityPoint(
                date=date_str,
                portfolio_eq=doc.get("portfolio_eq", 0.0),
                qqq_eq=doc.get("qqq_eq", 0.0)
            ))
        
        # If no data in MongoDB, try calculating from transactions
        if not equity_curve:
            logger.warning("No equity curve data in MongoDB, calculating from transactions...")
            # Fallback to transaction-based calculation
            from models.sql_models import TradingAccount
            
            # Get starting balance from account
            account = db.query(TradingAccount).filter(
                TradingAccount.account_id == account_id
            ).first()
            
            if not account:
                logger.warning(f"Account {account_id} not found")
                return []
            
            # Get transactions
            query = db.query(TransactionLog).filter(
                TransactionLog.account_id == account_id
            )
            
            if start_date:
                query = query.filter(TransactionLog.timestamp >= start_date)
            if end_date:
                query = query.filter(TransactionLog.timestamp <= end_date)
            
            transactions = query.order_by(TransactionLog.timestamp).all()
            
            if transactions:
                # Calculate equity curve from transactions
                portfolio_value = float(account.current_balance)
                initial_balance = portfolio_value
                
                # Group transactions by date
                daily_values = defaultdict(float)
                
                for tx in transactions:
                    date_key = tx.timestamp.strftime("%Y-%m-%d")
                    if tx.trade_type.value == "BUY":
                        daily_values[date_key] -= float(tx.total_value)
                    else:  # SELL
                        daily_values[date_key] += float(tx.total_value)
                
                # Build equity curve
                running_value = initial_balance
                for date_key in sorted(daily_values.keys()):
                    running_value += daily_values[date_key]
                    equity_curve.append(EquityPoint(
                        date=date_key,
                        portfolio_eq=running_value,
                        qqq_eq=100.0  # Placeholder - would need QQQ data
                    ))
            else:
                # No transactions, return current balance
                equity_curve.append(EquityPoint(
                    date=datetime.now().strftime("%Y-%m-%d"),
                    portfolio_eq=float(account.current_balance),
                    qqq_eq=100.0
                ))
        
        return equity_curve

    @staticmethod
    def get_model_performance(db: Session, model_id: Optional[int] = None) -> dict:
        """Get model performance metrics from SQL"""
        query = db.query(PredictionModel)
        
        if model_id:
            query = query.filter(PredictionModel.model_id == model_id)
        
        models = query.all()
        
        results = []
        for model in models:
            # Get transaction stats
            tx_count = db.query(func.count(TransactionLog.transaction_id)).filter(
                TransactionLog.model_id == model.model_id
            ).scalar()
            
            results.append({
                "model_id": model.model_id,
                "name": f"{model.algorithm_name}-{model.version}",
                "algorithm": model.algorithm_name,
                "version": model.version,
                "status": model.status.value,
                "sharpe_ratio": float(model.sharpe_ratio) if model.sharpe_ratio else None,
                "total_trades": tx_count,
                "win_rate": float(model.win_rate) if model.win_rate else None,
                "training_date": model.training_date.isoformat() if model.training_date else None,
                "hyperparameters": model.hyperparameters
            })
        
        return results

    @staticmethod
    async def get_technical_features(
        mongodb: AsyncIOMotorDatabase,
        ticker: str,
        days: int = 60
    ) -> List[dict]:
        """Get technical features from MongoDB for AI model input"""
        collection = mongodb["technical_features"]
        
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(days=days)
        
        cursor = collection.find(
            {
                "ticker": ticker,
                "date": {"$gte": start_date, "$lte": end_date}
            },
            sort=[("date", 1)]
        )
        
        features = []
        async for doc in cursor:
            # Convert ObjectId and datetime to strings
            doc.pop("_id", None)
            if "date" in doc:
                doc["date"] = doc["date"].isoformat()
            features.append(doc)
        
        return features

    @staticmethod
    def calculate_win_rate(db: Session, model_id: Optional[int] = None) -> float:
        """Calculate win rate from transactions"""
        # This is simplified - real implementation would track P&L per trade
        # For now, return model's stored win_rate
        if model_id:
            model = db.query(PredictionModel).filter(
                PredictionModel.model_id == model_id
            ).first()
            if model and model.win_rate:
                return float(model.win_rate)
        return 0.0


