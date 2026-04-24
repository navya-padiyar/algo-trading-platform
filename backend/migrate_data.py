"""
Database Migration Script
Populates PostgreSQL and MongoDB from existing CSV/JSON files
"""
import os
import sys
import pandas as pd
from datetime import datetime
from sqlalchemy.orm import Session
from database import SessionLocal, sync_mongodb, sync_mongo_client
from models.sql_models import Stock, SectorRef, PredictionModel, TradingAccount, TransactionLog, ModelStatus
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def migrate_sectors_and_stocks(db: Session):
    """Migrate sectors and stocks from CSV files"""
    logger.info("Migrating sectors and stocks...")
    
    # Create default sectors
    sectors_map = {}
    default_sectors = [
        "Technology", "Healthcare", "Financial Services", "Consumer Cyclical",
        "Communication Services", "Industrials", "Consumer Defensive",
        "Energy", "Utilities", "Real Estate", "Basic Materials"
    ]
    
    for sector_name in default_sectors:
        existing = db.query(SectorRef).filter(SectorRef.sector_name == sector_name).first()
        if not existing:
            sector = SectorRef(sector_name=sector_name)
            db.add(sector)
            db.commit()
            db.refresh(sector)
            logger.info(f"Created sector: {sector_name} (ID: {sector.sector_id})")
        else:
            sector = existing
        sectors_map[sector_name] = sector.sector_id
    
    # Get default sector ID (Technology)
    default_sector_id = sectors_map.get("Technology", 1)
    
    # Migrate stocks from signals CSV
    if os.path.exists("signals_for_tradingview.csv"):
        df = pd.read_csv("signals_for_tradingview.csv")
        tickers = df["ticker"].unique()
        
        for ticker in tickers:
            existing = db.query(Stock).filter(Stock.ticker == ticker).first()
            if not existing:
                stock = Stock(
                    ticker=ticker,
                    company_name=f"{ticker} Inc.",  # Placeholder
                    sector_id=default_sector_id
                )
                db.add(stock)
                logger.info(f"Created stock: {ticker}")
        
        db.commit()
        logger.info(f"Migrated {len(tickers)} stocks")
    else:
        logger.warning("signals_for_tradingview.csv not found, skipping stock migration")


def migrate_models(db: Session):
    """Migrate prediction models"""
    logger.info("Migrating prediction models...")
    
    models_data = [
        {
            "algorithm_name": "XGBoost",
            "version": "v1.5",
            "status": ModelStatus.ACTIVE,
            "sharpe_ratio": 1.42,
            "hyperparameters": {"max_depth": 6, "learning_rate": 0.1, "n_estimators": 100},
            "training_date": datetime(2024, 1, 5)
        },
        {
            "algorithm_name": "LSTM",
            "version": "v2.1",
            "status": ModelStatus.ACTIVE,
            "sharpe_ratio": 1.85,
            "hyperparameters": {"epochs": 100, "batch_size": 32, "learning_rate": 0.001, "layers": 3},
            "training_date": datetime(2024, 1, 10)
        }
    ]
    
    for model_data in models_data:
        existing = db.query(PredictionModel).filter(
            PredictionModel.algorithm_name == model_data["algorithm_name"],
            PredictionModel.version == model_data["version"]
        ).first()
        
        if not existing:
            model = PredictionModel(**model_data)
            db.add(model)
            logger.info(f"Created model: {model_data['algorithm_name']} {model_data['version']}")
    
    db.commit()
    logger.info("Migrated prediction models")


def migrate_accounts(db: Session):
    """Create default trading account"""
    logger.info("Migrating trading accounts...")
    
    existing = db.query(TradingAccount).filter(TradingAccount.account_name == "Main Account").first()
    if not existing:
        account = TradingAccount(
            account_name="Main Account",
            current_balance=100000.00
        )
        db.add(account)
        db.commit()
        db.refresh(account)
        logger.info(f"Created account: Main Account (ID: {account.account_id})")
    else:
        logger.info(f"Account already exists: Main Account (ID: {existing.account_id})")


def migrate_daily_prices():
    """Migrate daily prices to MongoDB"""
    logger.info("Migrating daily prices to MongoDB...")
    
    db = sync_mongodb
    collection = db["daily_prices"]
    
    if os.path.exists("ohlcv_multiticker.csv"):
        df = pd.read_csv("ohlcv_multiticker.csv", parse_dates=["date"])
        
        # Clear existing data (optional - comment out if you want to keep existing)
        # await collection.delete_many({})
        
        # Convert to documents
        documents = []
        for _, row in df.iterrows():
            doc = {
                "ticker": str(row.get("ticker", "")),
                "date": row["date"].isoformat() if pd.notna(row.get("date")) else None,
                "open": float(row.get("open", 0)) if pd.notna(row.get("open")) else None,
                "high": float(row.get("high", 0)) if pd.notna(row.get("high")) else None,
                "low": float(row.get("low", 0)) if pd.notna(row.get("low")) else None,
                "close": float(row.get("close", 0)) if pd.notna(row.get("close")) else None,
                "adj_close": float(row.get("adj_close", row.get("close", 0))) if pd.notna(row.get("adj_close", row.get("close"))) else None,
                "volume": int(row.get("volume", 0)) if pd.notna(row.get("volume")) else None,
            }
            documents.append(doc)
            
            # Insert in batches
            if len(documents) >= 1000:
                collection.insert_many(documents)
                documents = []
        
        if documents:
            collection.insert_many(documents)
        
        logger.info(f"Migrated {len(df)} daily price records to MongoDB")
    else:
        logger.warning("ohlcv_multiticker.csv not found, skipping daily prices migration")


def migrate_lstm_predictions():
    """Migrate LSTM predictions to MongoDB"""
    logger.info("Migrating LSTM predictions to MongoDB...")
    
    db = sync_mongodb
    collection = db["lstm_predictions"]
    
    if os.path.exists("lstm_preds.csv"):
        df = pd.read_csv("lstm_preds.csv", parse_dates=["date"])
        
        # Clear existing data (optional)
        # await collection.delete_many({})
        
        documents = []
        for _, row in df.iterrows():
            doc = {
                "ticker": str(row.get("ticker", "")),
                "date": row["date"].isoformat() if pd.notna(row.get("date")) else None,
                "prediction": float(row.get("prediction", 0)) if pd.notna(row.get("prediction")) else None,
                "confidence": float(row.get("confidence", 0.8)) if pd.notna(row.get("confidence")) else 0.8,
                "model_version": "v2.1"
            }
            documents.append(doc)
            
            if len(documents) >= 1000:
                collection.insert_many(documents)
                documents = []
        
        if documents:
            collection.insert_many(documents)
        
        logger.info(f"Migrated {len(df)} LSTM predictions to MongoDB")
    else:
        logger.warning("lstm_preds.csv not found, skipping LSTM predictions migration")


def migrate_equity_curves():
    """Migrate equity curve data to MongoDB for analytics"""
    logger.info("Migrating equity curves to MongoDB...")
    
    db = sync_mongodb
    
    # Portfolio vs QQQ
    if os.path.exists("portfolio_vs_qqq.csv"):
        collection = db["equity_curves"]
        df = pd.read_csv("portfolio_vs_qqq.csv", parse_dates=["date"])
        
        documents = []
        for _, row in df.iterrows():
            doc = {
                "type": "portfolio_vs_qqq",
                "date": row["date"].isoformat() if pd.notna(row.get("date")) else None,
                "portfolio_eq": float(row.get("portfolio_eq", 0)) if pd.notna(row.get("portfolio_eq")) else None,
                "qqq_eq": float(row.get("qqq_eq", 0)) if pd.notna(row.get("qqq_eq")) else None,
            }
            documents.append(doc)
        
        if documents:
            collection.insert_many(documents)
        logger.info(f"Migrated {len(df)} portfolio vs QQQ records")
    
    # Unsupervised vs SPY
    if os.path.exists("unsupervised_vs_spy.csv"):
        collection = db["equity_curves"]
        df = pd.read_csv("unsupervised_vs_spy.csv", parse_dates=["date"])
        
        documents = []
        for _, row in df.iterrows():
            doc = {
                "type": "unsupervised_vs_spy",
                "date": row["date"].isoformat() if pd.notna(row.get("date")) else None,
                "strategy_eq": float(row.get("strategy_eq", 0)) if pd.notna(row.get("strategy_eq")) else None,
                "spy_eq": float(row.get("spy_eq", 0)) if pd.notna(row.get("spy_eq")) else None,
            }
            documents.append(doc)
        
        if documents:
            collection.insert_many(documents)
        logger.info(f"Migrated {len(df)} unsupervised vs SPY records")


def main():
    """Run all migrations"""
    logger.info("Starting database migration...")
    
    # PostgreSQL migrations
    db = SessionLocal()
    try:
        migrate_sectors_and_stocks(db)
        migrate_models(db)
        migrate_accounts(db)
        logger.info("PostgreSQL migrations completed")
    except Exception as e:
        logger.error(f"PostgreSQL migration error: {e}", exc_info=True)
        db.rollback()
    finally:
        db.close()
    
    # MongoDB migrations
    try:
        migrate_daily_prices()
        migrate_lstm_predictions()
        migrate_equity_curves()
        logger.info("MongoDB migrations completed")
    except Exception as e:
        logger.error(f"MongoDB migration error: {e}", exc_info=True)
    
    logger.info("Migration completed!")


if __name__ == "__main__":
    main()

