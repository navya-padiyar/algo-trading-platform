"""
Models Router - ML Model Management
Matches frontend Models page expectations
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from motor.motor_asyncio import AsyncIOMotorDatabase
from database import get_db, get_mongodb
from models.sql_models import PredictionModel, ModelStatus
from schemas.request_schemas import CreateModelRequest, UpdateModelStatusRequest
from schemas.response_schemas import ModelResponse, SuccessResponse
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/models", tags=["models"])


@router.get("/", response_model=List[ModelResponse])
async def get_models(
    status: Optional[str] = Query(None, description="Filter by status"),
    db: Session = Depends(get_db)
):
    """
    Get all prediction models
    Matches frontend Models page
    """
    query = db.query(PredictionModel)
    
    if status:
        try:
            query = query.filter(PredictionModel.status == ModelStatus(status))
        except ValueError:
            raise HTTPException(status_code=400, detail=f"Invalid status: {status}")
    
    models = query.all()
    
    return [
        ModelResponse(
            model_id=model.model_id,
            name=f"{model.algorithm_name}-{model.version}",
            algorithm=model.algorithm_name,
            version=model.version,
            status=model.status.value,
            sharpe_ratio=float(model.sharpe_ratio) if model.sharpe_ratio else None,
            training_date=model.training_date,
            total_trades=model.total_trades,
            win_rate=float(model.win_rate) if model.win_rate else None,
            hyperparameters=model.hyperparameters
        )
        for model in models
    ]


@router.post("/", response_model=ModelResponse)
async def create_model(
    request: CreateModelRequest,
    db: Session = Depends(get_db)
):
    """Create a new prediction model"""
    model = PredictionModel(
        algorithm_name=request.algorithm_name,
        version=request.version,
        hyperparameters=request.hyperparameters,
        sharpe_ratio=request.sharpe_ratio,
        training_date=request.training_date,
        status=ModelStatus.INACTIVE
    )
    
    db.add(model)
    db.commit()
    db.refresh(model)
    
    return ModelResponse(
        model_id=model.model_id,
        name=f"{model.algorithm_name}-{model.version}",
        algorithm=model.algorithm_name,
        version=model.version,
        status=model.status.value,
        sharpe_ratio=float(model.sharpe_ratio) if model.sharpe_ratio else None,
        training_date=model.training_date,
        total_trades=model.total_trades,
        win_rate=float(model.win_rate) if model.win_rate else None,
        hyperparameters=model.hyperparameters
    )


@router.patch("/{model_id}/status", response_model=SuccessResponse)
async def update_model_status(
    model_id: int,
    request: UpdateModelStatusRequest,
    db: Session = Depends(get_db)
):
    """Update model status (ACTIVE/INACTIVE)"""
    model = db.query(PredictionModel).filter(
        PredictionModel.model_id == model_id
    ).first()
    
    if not model:
        raise HTTPException(status_code=404, detail="Model not found")
    
    try:
        model.status = ModelStatus(request.status)
        db.commit()
        
        return SuccessResponse(message=f"Model {model_id} status updated to {request.status}")
    except ValueError:
        raise HTTPException(status_code=400, detail=f"Invalid status: {request.status}")


@router.get("/portfolio", response_model=List[dict])
async def get_portfolio(
    top_k: int = Query(10, description="Number of top stocks"),
    db: Session = Depends(get_db),
    mongodb: AsyncIOMotorDatabase = Depends(get_mongodb)
):
    """
    Get XGBoost portfolio (top K stocks)
    Matches frontend Models page portfolio table
    Reads from MongoDB or falls back to CSV file
    """
    import pandas as pd
    import os
    
    # Try MongoDB first
    collection = mongodb["portfolios"]
    cursor = collection.find({"type": "xgboost"}).sort("date", -1).limit(1)
    
    portfolio_data = []
    async for doc in cursor:
        portfolio_data = doc.get("stocks", [])
        break
    
    # Fallback to CSV/JSON file
    if not portfolio_data:
        # Try reading from public/portfolio.json
        json_path = os.path.join("public", "portfolio.json")
        if os.path.exists(json_path):
            import json
            with open(json_path, "r") as f:
                portfolio_data = json.load(f)
        # Or try signals CSV
        elif os.path.exists("signals_for_tradingview.csv"):
            df = pd.read_csv("signals_for_tradingview.csv", parse_dates=["date"])
            latest = df.sort_values("date").groupby("ticker").tail(1)
            # Prefer top by model probability (if present)
            if "ml_prob" in latest.columns:
                latest = latest.nlargest(top_k, "ml_prob")
            else:
                latest = latest.head(top_k)
            portfolio_data = latest.to_dict("records")
    
    # Limit to top_k
    if not portfolio_data:
        return []
    # Ensure consistent ordering: highest ml_prob first when available
    try:
        portfolio_data = sorted(
            portfolio_data,
            key=lambda r: float(r.get("ml_prob", 0.0)) if r.get("ml_prob") is not None else 0.0,
            reverse=True,
        )
    except Exception:
        pass
    return portfolio_data[:top_k]


