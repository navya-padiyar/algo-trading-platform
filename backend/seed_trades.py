"""
Seed Sample Trades
Creates sample transactions in the database for demonstration
"""
import os
import sys
from datetime import datetime, timedelta
from decimal import Decimal
from sqlalchemy.orm import Session
from database import SessionLocal, init_sql_db
from models.sql_models import (
    Stock, TradingAccount, TransactionLog, PredictionModel,
    TradeType, SectorRef
)
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def seed_sample_trades(db: Session):
    """Create sample trades with recent timestamps"""
    logger.info("Seeding sample trades...")
    
    # Get or create account
    account = db.query(TradingAccount).filter(TradingAccount.account_id == 1).first()
    if not account:
        logger.info("Creating default account...")
        account = TradingAccount(
            account_name="Main Account",
            current_balance=100000.00
        )
        db.add(account)
        db.commit()
        db.refresh(account)
    
    # Get or create sector
    sector = db.query(SectorRef).filter(SectorRef.sector_name == "Technology").first()
    if not sector:
        sector = SectorRef(sector_name="Technology")
        db.add(sector)
        db.commit()
        db.refresh(sector)
    
    # Get or create stocks
    tickers = ['AAPL', 'MSFT', 'GOOGL', 'TSLA', 'NVDA', 'AMZN', 'META', 'NFLX']
    stocks_map = {}
    
    for ticker in tickers:
        stock = db.query(Stock).filter(Stock.ticker == ticker).first()
        if not stock:
            stock = Stock(
                ticker=ticker,
                company_name=f"{ticker} Inc.",
                sector_id=sector.sector_id
            )
            db.add(stock)
            db.commit()
            db.refresh(stock)
        stocks_map[ticker] = stock
    
    # Get or create models
    model = db.query(PredictionModel).filter(PredictionModel.model_id == 1).first()
    if not model:
        model = PredictionModel(
            algorithm_name="LSTM",
            version="v2.1",
            status="ACTIVE"
        )
        db.add(model)
        db.commit()
        db.refresh(model)
    
    # Sample trades with recent timestamps (last 7 days)
    sample_trades = [
        # Today's trades
        {'ticker': 'AAPL', 'type': 'BUY', 'quantity': 10, 'price': 175.50, 'hours_ago': 2},
        {'ticker': 'MSFT', 'type': 'BUY', 'quantity': 5, 'price': 380.25, 'hours_ago': 4},
        {'ticker': 'GOOGL', 'type': 'SELL', 'quantity': 8, 'price': 142.80, 'hours_ago': 6},
        
        # Yesterday
        {'ticker': 'TSLA', 'type': 'BUY', 'quantity': 15, 'price': 248.50, 'days_ago': 1, 'hours_ago': 10},
        {'ticker': 'NVDA', 'type': 'SELL', 'quantity': 12, 'price': 485.75, 'days_ago': 1, 'hours_ago': 14},
        
        # 2 days ago
        {'ticker': 'AMZN', 'type': 'BUY', 'quantity': 20, 'price': 152.30, 'days_ago': 2, 'hours_ago': 11},
        {'ticker': 'META', 'type': 'BUY', 'quantity': 7, 'price': 485.20, 'days_ago': 2, 'hours_ago': 15},
        
        # 3 days ago
        {'ticker': 'NFLX', 'type': 'SELL', 'quantity': 10, 'price': 425.60, 'days_ago': 3, 'hours_ago': 9},
        {'ticker': 'AAPL', 'type': 'SELL', 'quantity': 5, 'price': 174.20, 'days_ago': 3, 'hours_ago': 13},
        
        # 4 days ago
        {'ticker': 'MSFT', 'type': 'BUY', 'quantity': 8, 'price': 378.90, 'days_ago': 4, 'hours_ago': 10},
        {'ticker': 'GOOGL', 'type': 'BUY', 'quantity': 12, 'price': 141.50, 'days_ago': 4, 'hours_ago': 14},
        
        # 5 days ago
        {'ticker': 'TSLA', 'type': 'SELL', 'quantity': 10, 'price': 247.80, 'days_ago': 5, 'hours_ago': 11},
        {'ticker': 'NVDA', 'type': 'BUY', 'quantity': 6, 'price': 483.20, 'days_ago': 5, 'hours_ago': 15},
    ]
    
    # Check if trades already exist
    existing_count = db.query(TransactionLog).count()
    if existing_count > 0:
        logger.info(f"Found {existing_count} existing trades. Skipping seed to avoid duplicates.")
        return
    
    # Create trades
    now = datetime.utcnow()
    total_buy_cost = Decimal('0')
    total_sell_value = Decimal('0')
    
    for trade_data in sample_trades:
        ticker = trade_data['ticker']
        stock = stocks_map[ticker]
        
        # Calculate timestamp
        days_ago = trade_data.get('days_ago', 0)
        hours_ago = trade_data.get('hours_ago', 0)
        timestamp = now - timedelta(days=days_ago, hours=hours_ago)
        
        # Calculate values
        price = Decimal(str(trade_data['price']))
        quantity = trade_data['quantity']
        total_value = price * quantity
        commission = total_value * Decimal('0.001')
        
        if trade_data['type'] == 'BUY':
            total_cost = total_value + commission
            total_buy_cost += total_cost
        else:
            total_sell_value += (total_value - commission)
        
        # Create transaction
        transaction = TransactionLog(
            stock_id=stock.stock_id,
            model_id=model.model_id,
            account_id=account.account_id,
            trade_type=TradeType(trade_data['type']),
            price=price,
            quantity=quantity,
            commission=commission,
            total_value=total_value,
            timestamp=timestamp
        )
        db.add(transaction)
        logger.info(f"Created {trade_data['type']} {quantity} {ticker} @ ${price} on {timestamp.strftime('%Y-%m-%d %H:%M')}")
    
    # Update account balance (simulate starting with 100k, then apply trades)
    # For simplicity, set balance to a reasonable amount after all trades
    account.current_balance = Decimal('100000.00') - total_buy_cost + total_sell_value
    account.updated_at = datetime.utcnow()
    
    db.commit()
    logger.info(f"✓ Created {len(sample_trades)} sample trades")
    logger.info(f"✓ Account balance updated to: ${account.current_balance:,.2f}")


def main():
    """Run seed script"""
    logger.info("Starting trade seed script...")
    
    # Initialize database if needed
    try:
        init_sql_db()
        logger.info("Database initialized")
    except Exception as e:
        logger.warning(f"Database initialization: {e}")
    
    # Seed trades
    db = SessionLocal()
    try:
        seed_sample_trades(db)
        logger.info("✓ Trade seeding completed!")
    except Exception as e:
        logger.error(f"Error seeding trades: {e}", exc_info=True)
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    main()

