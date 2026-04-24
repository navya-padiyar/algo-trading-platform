"""
Analytics Router - Performance Analytics & Dashboards
Matches frontend Analytics page expectations
"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from collections import defaultdict
from database import get_db, get_mongodb
from services.analytics_service import AnalyticsService
from schemas.response_schemas import AnalyticsResponse, EquityPoint, UnsupervisedPoint
from motor.motor_asyncio import AsyncIOMotorDatabase
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/analytics", tags=["analytics"])


@router.get("/equity-curve", response_model=List[EquityPoint])
async def get_equity_curve(
    account_id: int = Query(..., description="Trading account ID"),
    start_date: Optional[datetime] = Query(None),
    end_date: Optional[datetime] = Query(None),
    db: Session = Depends(get_db),
    mongodb: AsyncIOMotorDatabase = Depends(get_mongodb)
):
    """
    Get portfolio equity curve vs QQQ benchmark
    Matches frontend Analytics page portfolio_vs_qqq.json
    """
    equity_curve = await AnalyticsService.get_equity_curve(
        db, mongodb, account_id, start_date, end_date
    )
    return equity_curve


@router.get("/unsupervised-curve", response_model=List[UnsupervisedPoint])
async def get_unsupervised_curve(
    start_date: Optional[datetime] = Query(None),
    end_date: Optional[datetime] = Query(None),
    mongodb: AsyncIOMotorDatabase = Depends(get_mongodb)
):
    """
    Get unsupervised strategy equity curve vs SPY
    Matches frontend Analytics page unsupervised_vs_spy.json
    """
    collection = mongodb["equity_curves"]
    
    query = {"type": "unsupervised_vs_spy"}
    if start_date:
        query["date"] = {"$gte": start_date.isoformat()}
    if end_date:
        if "date" in query and isinstance(query["date"], dict):
            query["date"]["$lte"] = end_date.isoformat()
        else:
            query["date"] = {"$lte": end_date.isoformat()}
    
    cursor = collection.find(query).sort("date", 1)
    curve = []
    
    async for doc in cursor:
        date_str = doc.get("date", "")
        if isinstance(date_str, str) and "T" in date_str:
            date_str = date_str.split("T")[0]
        
        curve.append(UnsupervisedPoint(
            date=date_str,
            strategy_eq=doc.get("strategy_eq", 0.0),
            spy_eq=doc.get("spy_eq", 0.0)
        ))
    
    return curve


@router.get("/dashboard", response_model=AnalyticsResponse)
async def get_analytics_dashboard(
    account_id: int = Query(..., description="Trading account ID"),
    model_id: Optional[int] = Query(None),
    db: Session = Depends(get_db),
    mongodb: AsyncIOMotorDatabase = Depends(get_mongodb)
):
    """
    Get complete analytics dashboard data
    Aggregates SQL (transactions, models) + NoSQL (prices, features)
    """
    from models.sql_models import TransactionLog
    
    # Get equity curve
    equity_curve = await AnalyticsService.get_equity_curve(db, mongodb, account_id)
    
    # Get model performance
    model_performance = AnalyticsService.get_model_performance(db, model_id)
    
    # Calculate metrics
    total_trades = db.query(TransactionLog).filter(
        TransactionLog.account_id == account_id
    ).count()
    
    win_rate = AnalyticsService.calculate_win_rate(db, model_id)
    
    # Get average Sharpe ratio
    avg_sharpe = sum([
        m.get("sharpe_ratio", 0) or 0 
        for m in model_performance
    ]) / len(model_performance) if model_performance else 0.0
    
    # Calculate max drawdown (simplified)
    if equity_curve:
        peak = max([p.portfolio_eq for p in equity_curve])
        trough = min([p.portfolio_eq for p in equity_curve])
        max_drawdown = ((trough - peak) / peak * 100) if peak > 0 else 0.0
    else:
        max_drawdown = 0.0
    
    # Calculate monthly P&L from transactions
    monthly_pnl = []
    try:
        # Get all transactions for the account
        transactions = db.query(TransactionLog).filter(
            TransactionLog.account_id == account_id
        ).order_by(TransactionLog.timestamp).all()
        
        # Aggregate P&L by month
        monthly_pnl_dict = defaultdict(float)
        for tx in transactions:
            month_key = tx.timestamp.strftime("%Y-%m")
            if tx.trade_type.value == "BUY":
                monthly_pnl_dict[month_key] -= float(tx.total_value)
            else:  # SELL
                monthly_pnl_dict[month_key] += float(tx.total_value)
        
        # Format for response
        monthly_pnl = [
            {
                "month": datetime.strptime(month_key, "%Y-%m").strftime("%b"),
                "pnl": round(pnl, 2)
            }
            for month_key, pnl in sorted(monthly_pnl_dict.items())
        ]
        
        # If no transactions, return empty list
        if not monthly_pnl:
            monthly_pnl = []
    except Exception as e:
        logger.warning(f"Error calculating monthly P&L: {str(e)}")
        monthly_pnl = []
    
    return AnalyticsResponse(
        total_trades=total_trades,
        win_rate=win_rate,
        sharpe_ratio=avg_sharpe,
        max_drawdown=max_drawdown,
        equity_curve=equity_curve,
        unsupervised_curve=None,
        monthly_pnl=monthly_pnl,
        strategy_comparison=model_performance
    )


