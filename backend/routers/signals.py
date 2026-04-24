"""
Signals Router - ML Pipeline Signals API
Serves XGBoost signals and LSTM predictions as JSON for frontend
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from motor.motor_asyncio import AsyncIOMotorDatabase
from database import get_db, get_mongodb
import pandas as pd
import os
import json
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/signals", tags=["signals"])


@router.get("/")
async def get_all_signals(
    ticker: Optional[str] = Query(None, description="Filter by ticker symbol"),
    date_from: Optional[str] = Query(None, description="Start date (YYYY-MM-DD)"),
    date_to: Optional[str] = Query(None, description="End date (YYYY-MM-DD)"),
    include_lstm: bool = Query(True, description="Include LSTM predictions"),
    include_xgboost: bool = Query(True, description="Include XGBoost signals"),
    mongodb: AsyncIOMotorDatabase = Depends(get_mongodb)
):
    """
    Get all ML signals (XGBoost + LSTM) as JSON
    Combines signals from CSV files or MongoDB
    """
    try:
        signals = []
        
        # Load XGBoost signals
        if include_xgboost:
            xgb_signals = await _load_xgboost_signals(ticker, date_from, date_to, mongodb)
            signals.extend(xgb_signals)
        
        # Load LSTM predictions
        if include_lstm:
            lstm_signals = await _load_lstm_predictions(ticker, date_from, date_to, mongodb)
            signals.extend(lstm_signals)
        
        # Combine and deduplicate by ticker and date
        combined = _combine_signals(signals)
        
        return {
            "success": True,
            "count": len(combined),
            "signals": combined,
            "metadata": {
                "generated_at": datetime.now().isoformat(),
                "sources": {
                    "xgboost": include_xgboost,
                    "lstm": include_lstm
                }
            }
        }
    
    except Exception as e:
        logger.error(f"Error loading signals: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to load signals: {str(e)}")


@router.get("/xgboost")
async def get_xgboost_signals(
    ticker: Optional[str] = Query(None, description="Filter by ticker symbol"),
    date_from: Optional[str] = Query(None, description="Start date (YYYY-MM-DD)"),
    date_to: Optional[str] = Query(None, description="End date (YYYY-MM-DD)"),
    mongodb: AsyncIOMotorDatabase = Depends(get_mongodb)
):
    """
    Get XGBoost signals only
    """
    try:
        signals = await _load_xgboost_signals(ticker, date_from, date_to, mongodb)
        return {
            "success": True,
            "count": len(signals),
            "signals": signals,
            "source": "xgboost"
        }
    except Exception as e:
        logger.error(f"Error loading XGBoost signals: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to load XGBoost signals: {str(e)}")


@router.get("/lstm")
async def get_lstm_signals(
    ticker: Optional[str] = Query(None, description="Filter by ticker symbol"),
    date_from: Optional[str] = Query(None, description="Start date (YYYY-MM-DD)"),
    date_to: Optional[str] = Query(None, description="End date (YYYY-MM-DD)"),
    mongodb: AsyncIOMotorDatabase = Depends(get_mongodb)
):
    """
    Get LSTM predictions only
    """
    try:
        signals = await _load_lstm_predictions(ticker, date_from, date_to, mongodb)
        return {
            "success": True,
            "count": len(signals),
            "signals": signals,
            "source": "lstm"
        }
    except Exception as e:
        logger.error(f"Error loading LSTM signals: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to load LSTM signals: {str(e)}")


@router.get("/latest")
async def get_latest_signals(
    ticker: Optional[str] = Query(None, description="Filter by ticker symbol"),
    mongodb: AsyncIOMotorDatabase = Depends(get_mongodb)
):
    """
    Get latest signals for each ticker (most recent date)
    """
    try:
        # Get all signals
        all_signals = []
        xgb_signals = await _load_xgboost_signals(ticker, None, None, mongodb)
        lstm_signals = await _load_lstm_predictions(ticker, None, None, mongodb)
        all_signals.extend(xgb_signals)
        all_signals.extend(lstm_signals)
        
        # Combine and get latest per ticker
        combined = _combine_signals(all_signals)
        
        # Group by ticker and get latest
        latest_by_ticker = {}
        for signal in combined:
            ticker_key = signal.get("ticker")
            if not ticker_key:
                continue
            
            signal_date = signal.get("date")
            if not signal_date:
                continue
            
            # Parse date if string
            if isinstance(signal_date, str):
                try:
                    signal_date = datetime.fromisoformat(signal_date.replace("Z", "+00:00"))
                except:
                    try:
                        signal_date = datetime.strptime(signal_date, "%Y-%m-%d")
                    except:
                        continue
            
            if ticker_key not in latest_by_ticker:
                latest_by_ticker[ticker_key] = signal
            else:
                existing_date = latest_by_ticker[ticker_key].get("date")
                if isinstance(existing_date, str):
                    try:
                        existing_date = datetime.fromisoformat(existing_date.replace("Z", "+00:00"))
                    except:
                        try:
                            existing_date = datetime.strptime(existing_date, "%Y-%m-%d")
                        except:
                            continue
                
                if signal_date > existing_date:
                    latest_by_ticker[ticker_key] = signal
        
        latest_list = list(latest_by_ticker.values())
        
        return {
            "success": True,
            "count": len(latest_list),
            "signals": latest_list,
            "metadata": {
                "generated_at": datetime.now().isoformat(),
                "type": "latest_per_ticker"
            }
        }
    
    except Exception as e:
        logger.error(f"Error loading latest signals: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to load latest signals: {str(e)}")


# Helper functions

async def _load_xgboost_signals(
    ticker: Optional[str] = None,
    date_from: Optional[str] = None,
    date_to: Optional[str] = None,
    mongodb: Optional[AsyncIOMotorDatabase] = None
) -> List[dict]:
    """Load XGBoost signals from MongoDB or CSV"""
    signals = []
    
    # Try MongoDB first
    if mongodb:
        try:
            collection = mongodb["signals"]
            query = {"type": "xgboost"}
            if ticker:
                query["ticker"] = ticker
            
            cursor = collection.find(query).sort("date", -1)
            async for doc in cursor:
                # Apply date filters
                doc_date = doc.get("date")
                if date_from or date_to:
                    if isinstance(doc_date, str):
                        doc_date = datetime.fromisoformat(doc_date.replace("Z", "+00:00"))
                    if date_from and doc_date < datetime.fromisoformat(date_from):
                        continue
                    if date_to and doc_date > datetime.fromisoformat(date_to):
                        continue
                
                signals.append({
                    "date": doc.get("date"),
                    "ticker": doc.get("ticker"),
                    "close": doc.get("close"),
                    "ml_prob": doc.get("ml_prob"),
                    "rsi_14": doc.get("rsi_14"),
                    "sma_20": doc.get("sma_20"),
                    "sma_50": doc.get("sma_50"),
                    "macd_line": doc.get("macd_line"),
                    "macd_signal": doc.get("macd_signal"),
                    "atr_14": doc.get("atr_14"),
                    "signal_type": "xgboost"
                })
            
            if signals:
                return signals
        except Exception as e:
            logger.warning(f"MongoDB load failed: {e}, trying CSV")
    
    # Fallback to CSV
    csv_path = "signals_for_tradingview.csv"
    if os.path.exists(csv_path):
        try:
            df = pd.read_csv(csv_path, parse_dates=["date"])
            
            # Apply filters
            if ticker:
                df = df[df["ticker"] == ticker]
            if date_from:
                df = df[df["date"] >= pd.to_datetime(date_from)]
            if date_to:
                df = df[df["date"] <= pd.to_datetime(date_to)]
            
            # Convert to dict
            signals = df.to_dict("records")
            
            # Add signal type
            for signal in signals:
                signal["signal_type"] = "xgboost"
                # Convert date to string
                if isinstance(signal.get("date"), pd.Timestamp):
                    signal["date"] = signal["date"].isoformat()
            
            return signals
        except Exception as e:
            logger.error(f"Error reading XGBoost CSV: {e}")
    
    return []


async def _load_lstm_predictions(
    ticker: Optional[str] = None,
    date_from: Optional[str] = None,
    date_to: Optional[str] = None,
    mongodb: Optional[AsyncIOMotorDatabase] = None
) -> List[dict]:
    """Load LSTM predictions from MongoDB or CSV"""
    signals = []
    
    # Try MongoDB first
    if mongodb:
        try:
            collection = mongodb["lstm_predictions"]
            query = {}
            if ticker:
                query["ticker"] = ticker
            
            cursor = collection.find(query).sort("date", -1)
            async for doc in cursor:
                # Apply date filters
                doc_date = doc.get("date")
                if date_from or date_to:
                    if isinstance(doc_date, str):
                        doc_date = datetime.fromisoformat(doc_date.replace("Z", "+00:00"))
                    if date_from and doc_date < datetime.fromisoformat(date_from):
                        continue
                    if date_to and doc_date > datetime.fromisoformat(date_to):
                        continue
                
                signals.append({
                    "date": doc.get("date"),
                    "ticker": doc.get("ticker"),
                    "prediction": doc.get("prediction") or doc.get("predicted_price"),
                    "confidence": doc.get("confidence", 0.8),
                    "signal_type": "lstm"
                })
            
            if signals:
                return signals
        except Exception as e:
            logger.warning(f"MongoDB LSTM load failed: {e}, trying CSV")
    
    # Fallback to CSV
    csv_path = "lstm_preds.csv"
    if os.path.exists(csv_path):
        try:
            df = pd.read_csv(csv_path, parse_dates=["date"])
            
            # Apply filters
            if ticker:
                df = df[df["ticker"] == ticker]
            if date_from:
                df = df[df["date"] >= pd.to_datetime(date_from)]
            if date_to:
                df = df[df["date"] <= pd.to_datetime(date_to)]
            
            # Convert to dict
            signals = df.to_dict("records")
            
            # Add signal type and normalize column names
            for signal in signals:
                signal["signal_type"] = "lstm"
                if "predicted_price" in signal and "prediction" not in signal:
                    signal["prediction"] = signal.pop("predicted_price")
                if "confidence" not in signal:
                    signal["confidence"] = 0.8
                # Convert date to string
                if isinstance(signal.get("date"), pd.Timestamp):
                    signal["date"] = signal["date"].isoformat()
            
            return signals
        except Exception as e:
            logger.error(f"Error reading LSTM CSV: {e}")
    
    return []


def _combine_signals(signals: List[dict]) -> List[dict]:
    """Combine XGBoost and LSTM signals, merging by ticker and date"""
    combined = {}
    
    for signal in signals:
        ticker = signal.get("ticker")
        date = signal.get("date")
        
        if not ticker or not date:
            continue
        
        # Normalize date
        if isinstance(date, str):
            try:
                date_key = date.split("T")[0]  # Just the date part
            except:
                date_key = str(date)
        else:
            date_key = str(date)
        
        key = f"{ticker}_{date_key}"
        
        if key not in combined:
            combined[key] = signal.copy()
        else:
            # Merge signals (XGBoost + LSTM)
            existing = combined[key]
            existing.update(signal)
            # Mark as combined
            existing["signal_type"] = "combined"
    
    return list(combined.values())

