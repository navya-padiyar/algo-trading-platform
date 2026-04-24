"""
Quick Script to Add Stocks to Database
Run this if stocks weren't migrated or you need to add new ones
"""
from database import SessionLocal
from models.sql_models import Stock, SectorRef
import sys

def add_stock(ticker: str, company_name: str = None, sector_name: str = "Technology"):
    """Add a stock to the database"""
    db = SessionLocal()
    try:
        # Check if stock already exists
        existing = db.query(Stock).filter(Stock.ticker == ticker).first()
        if existing:
            print(f"✓ Stock {ticker} already exists (ID: {existing.stock_id})")
            return existing.stock_id
        
        # Get or create sector
        sector = db.query(SectorRef).filter(SectorRef.sector_name == sector_name).first()
        if not sector:
            sector = SectorRef(sector_name=sector_name)
            db.add(sector)
            db.commit()
            db.refresh(sector)
            print(f"✓ Created sector: {sector_name} (ID: {sector.sector_id})")
        
        # Create stock
        stock = Stock(
            ticker=ticker,
            company_name=company_name or f"{ticker} Inc.",
            sector_id=sector.sector_id
        )
        db.add(stock)
        db.commit()
        db.refresh(stock)
        print(f"✓ Created stock: {ticker} (ID: {stock.stock_id})")
        return stock.stock_id
    
    except Exception as e:
        db.rollback()
        print(f"✗ Error: {e}")
        return None
    finally:
        db.close()

def add_common_stocks():
    """Add common stocks for testing"""
    stocks = [
        ("AAPL", "Apple Inc.", "Technology"),
        ("MSFT", "Microsoft Corporation", "Technology"),
        ("GOOGL", "Alphabet Inc.", "Technology"),
        ("AMZN", "Amazon.com Inc.", "Consumer Cyclical"),
        ("TSLA", "Tesla Inc.", "Consumer Cyclical"),
        ("META", "Meta Platforms Inc.", "Communication Services"),
        ("NVDA", "NVIDIA Corporation", "Technology"),
        ("JPM", "JPMorgan Chase & Co.", "Financial Services"),
        ("V", "Visa Inc.", "Financial Services"),
        ("JNJ", "Johnson & Johnson", "Healthcare"),
    ]
    
    print("Adding common stocks to database...")
    for ticker, name, sector in stocks:
        add_stock(ticker, name, sector)
    print("\n✓ Done!")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Add specific stock
        ticker = sys.argv[1]
        company_name = sys.argv[2] if len(sys.argv) > 2 else None
        sector = sys.argv[3] if len(sys.argv) > 3 else "Technology"
        add_stock(ticker, company_name, sector)
    else:
        # Add common stocks
        add_common_stocks()








