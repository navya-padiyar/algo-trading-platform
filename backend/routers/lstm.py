"""
LSTM Pipeline Router
Matches frontend Models page LSTM pipeline execution
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from database import get_db, get_mongodb
from schemas.request_schemas import LSTMPipelineRequest
from schemas.response_schemas import SuccessResponse, ErrorResponse
from motor.motor_asyncio import AsyncIOMotorDatabase
import subprocess
import logging
import os

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/lstm", tags=["lstm"])


@router.post("/run", response_model=SuccessResponse)
async def run_lstm_pipeline(
    request: LSTMPipelineRequest,
    db: Session = Depends(get_db),
    mongodb: AsyncIOMotorDatabase = Depends(get_mongodb)
):
    """
    Execute LSTM pipeline
    Matches frontend /api/lstm/run endpoint
    This triggers the Python pipeline (run_lstm_pipeline.py)
    """
    try:
        # Build command
        script_path = os.path.join(os.getcwd(), "run_lstm_pipeline.py")
        
        if not os.path.exists(script_path):
            raise HTTPException(
                status_code=500,
                detail=f"Pipeline script not found: {script_path}"
            )
        
        command = [
            "py",
            "run_lstm_pipeline.py",
            "--top_k", str(request.top_k),
            "--train_end", request.train_end_date,
            "--test_end", request.test_end_date
        ]
        
        # Execute pipeline
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=1800  # 30 minutes
        )
        
        if result.returncode != 0:
            logger.error(f"Pipeline failed: {result.stderr}")
            raise HTTPException(
                status_code=500,
                detail=f"Pipeline execution failed: {result.stderr}"
            )
        
        logger.info(f"Pipeline executed successfully: {result.stdout}")
        
        return SuccessResponse(
            message="LSTM pipeline executed successfully",
            details=result.stdout
        )
    
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=504, detail="Pipeline execution timeout")
    except Exception as e:
        logger.error(f"Pipeline error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/predictions")
async def get_lstm_predictions(
    ticker: Optional[str] = None,
    mongodb: AsyncIOMotorDatabase = Depends(get_mongodb)
):
    """
    Get LSTM predictions from MongoDB
    Matches frontend Trading page LSTM predictions
    Falls back to CSV file if MongoDB is empty
    """
    import pandas as pd
    import os
    
    collection = mongodb["lstm_predictions"]
    
    query = {}
    if ticker:
        query["ticker"] = ticker
    
    cursor = collection.find(query).sort("date", -1).limit(100)
    
    predictions = []
    async for doc in cursor:
        doc.pop("_id", None)
        if "date" in doc:
            # Handle both datetime objects and strings
            if isinstance(doc["date"], str):
                doc["date"] = doc["date"]
            else:
                doc["date"] = doc["date"].isoformat()
        predictions.append(doc)
    
    # Fallback to CSV if MongoDB is empty
    if not predictions and os.path.exists("lstm_preds.csv"):
        df = pd.read_csv("lstm_preds.csv", parse_dates=["date"])
        if ticker:
            df = df[df["ticker"] == ticker]
        predictions = df.tail(100).to_dict("records")
        # Convert dates to ISO format strings
        for pred in predictions:
            if "date" in pred and pd.notna(pred["date"]):
                pred["date"] = pred["date"].isoformat()
    
    return predictions


