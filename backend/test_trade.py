"""
Test Script: Add a Trade and Verify Integration
This script demonstrates the full data flow from backend to frontend
"""
import requests
import json
from datetime import datetime

API_BASE = "http://localhost:8000"

def print_section(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")

def test_health():
    """Test backend health"""
    print_section("1. Testing Backend Health")
    try:
        response = requests.get(f"{API_BASE}/health")
        print(f"✓ Backend is running: {response.json()}")
        return True
    except Exception as e:
        print(f"✗ Backend not running: {e}")
        return False

def get_account_id():
    """Get or create a trading account"""
    print_section("2. Getting Trading Account")
    try:
        # Try to get accounts (if endpoint exists)
        # For now, we'll use account_id = 1 (created by migration)
        account_id = 1
        print(f"✓ Using Account ID: {account_id}")
        return account_id
    except Exception as e:
        print(f"✗ Error: {e}")
        return None

def get_stock_id(ticker="AAPL"):
    """Get stock ID for a ticker"""
    print_section(f"3. Getting Stock ID for {ticker}")
    try:
        # Check if stock exists in database
        # For now, we'll assume it exists (created by migration)
        print(f"✓ Stock {ticker} should exist (from migration)")
        return ticker
    except Exception as e:
        print(f"✗ Error: {e}")
        return None

def place_test_trade(account_id, ticker="AAPL", quantity=10):
    """Place a test trade"""
    print_section(f"4. Placing Test Trade: BUY {quantity} shares of {ticker}")
    
    trade_data = {
        "ticker": ticker,
        "trade_type": "BUY",
        "order_method": "MARKET",
        "quantity": quantity,
        "account_id": account_id,
        "model_id": 1  # XGBoost model
    }
    
    try:
        response = requests.post(
            f"{API_BASE}/api/trades/place-order",
            json=trade_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"✓ Trade placed successfully!")
            print(f"  Transaction ID: {result.get('transaction_id', 'N/A')}")
            print(f"  Price: ${result.get('price', 'N/A')}")
            print(f"  Total Value: ${result.get('total_value', 'N/A')}")
            return result
        else:
            print(f"✗ Trade failed: {response.status_code}")
            print(f"  Error: {response.text}")
            return None
    except Exception as e:
        print(f"✗ Error placing trade: {e}")
        return None

def get_trade_history(account_id):
    """Get trade history"""
    print_section("5. Getting Trade History")
    try:
        response = requests.get(
            f"{API_BASE}/api/trades/history?account_id={account_id}"
        )
        
        if response.status_code == 200:
            trades = response.json()
            print(f"✓ Found {len(trades)} trades")
            for i, trade in enumerate(trades[:5], 1):  # Show first 5
                print(f"  {i}. {trade.get('trade_type')} {trade.get('quantity')} {trade.get('ticker')} @ ${trade.get('price')}")
            return trades
        else:
            print(f"✗ Failed to get history: {response.status_code}")
            return []
    except Exception as e:
        print(f"✗ Error: {e}")
        return []

def get_portfolio():
    """Get portfolio from API"""
    print_section("6. Getting Portfolio from API")
    try:
        response = requests.get(f"{API_BASE}/api/models/portfolio?top_k=20")
        
        if response.status_code == 200:
            portfolio = response.json()
            print(f"✓ Portfolio loaded: {len(portfolio)} stocks")
            for i, stock in enumerate(portfolio[:5], 1):  # Show first 5
                ticker = stock.get('ticker', 'N/A')
                prob = stock.get('ml_prob', 0)
                print(f"  {i}. {ticker} (ML Prob: {prob:.3f})")
            return portfolio
        else:
            print(f"✗ Failed: {response.status_code}")
            return []
    except Exception as e:
        print(f"✗ Error: {e}")
        return []

def get_positions(account_id):
    """Get open positions"""
    print_section("7. Getting Open Positions")
    try:
        response = requests.get(
            f"{API_BASE}/api/positions/?account_id={account_id}"
        )
        
        if response.status_code == 200:
            positions = response.json()
            print(f"✓ Found {len(positions)} open positions")
            for pos in positions:
                print(f"  - {pos.get('ticker')}: {pos.get('quantity')} shares @ ${pos.get('entry_price')}")
            return positions
        else:
            print(f"✗ Failed: {response.status_code}")
            return []
    except Exception as e:
        print(f"✗ Error: {e}")
        return []

def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("  TESTING TRADE INTEGRATION")
    print("="*60)
    
    # Test 1: Health check
    if not test_health():
        print("\n❌ Backend is not running. Start it with:")
        print("   cd backend")
        print("   uvicorn main:app --reload --port 8000")
        return
    
    # Test 2: Get account
    account_id = get_account_id()
    if not account_id:
        return
    
    # Test 3: Get stock
    ticker = get_stock_id("AAPL")
    
    # Test 4: Place trade
    trade_result = place_test_trade(account_id, ticker="AAPL", quantity=10)
    
    # Test 5: Get trade history
    trades = get_trade_history(account_id)
    
    # Test 6: Get portfolio
    portfolio = get_portfolio()
    
    # Test 7: Get positions
    positions = get_positions(account_id)
    
    # Summary
    print_section("TEST SUMMARY")
    print(f"✓ Backend: Running")
    print(f"✓ Account: {account_id}")
    print(f"✓ Trade Placed: {'Yes' if trade_result else 'No'}")
    print(f"✓ Trade History: {len(trades)} trades")
    print(f"✓ Portfolio: {len(portfolio)} stocks")
    print(f"✓ Positions: {len(positions)} open")
    
    print("\n" + "="*60)
    print("  NEXT STEPS:")
    print("="*60)
    print("1. Open frontend: http://localhost:3000")
    print("2. Go to Trading page: http://localhost:3000/dashboard/trading")
    print("3. Check Orders page: http://localhost:3000/dashboard/orders")
    print("4. Check Positions page: http://localhost:3000/dashboard/positions")
    print("5. Check Analytics page: http://localhost:3000/dashboard/analytics")
    print("\nThe trade should appear in:")
    print("  - Trade history")
    print("  - Open positions")
    print("  - Analytics (if equity curve is calculated)")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()








