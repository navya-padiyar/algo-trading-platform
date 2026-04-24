# 🚀 Quick Start - Fixed API Connection

## Issue Fixed
- **Problem**: "Backend API not available" error when buying stocks
- **Solution**: Updated API client to handle connection errors gracefully and provide helpful error messages

## Steps to Run

### 1. Start Backend
```powershell
cd backend
uvicorn main:app --reload --port 8000
```

**Verify backend is running:**
- Open: `http://localhost:8000/docs`
- Check health: `http://localhost:8000/health`

### 2. Start Frontend
```powershell
# From project root
npm run dev
```

**Access the app:**
- Main: `http://localhost:3000`
- Trading: `http://localhost:3000/dashboard/trading`
- Positions: `http://localhost:3000/dashboard/positions`
- Holdings: `http://localhost:3000/dashboard/holdings`

### 3. Test Trading
1. Go to Trading page
2. Select a stock (AAPL, MSFT, etc.)
3. Enter quantity
4. Click Buy or Sell
5. Order should execute successfully!

## New Features Added

### ✅ Trading Page (Mobile Design)
- Real-time price display
- Buy/Sell toggle
- Quantity input with quick buttons (1, 5, 10, 25, 50, Max)
- Available balance display
- Estimated cost calculation
- Price chart with timeframes (1M, 5M, 15M, 1H)
- High/Low/Spread display

### ✅ Positions Page (Mobile Design)
- Portfolio holdings summary
- Portfolio distribution donut chart
- Individual stock holdings
- Recent transactions with summary cards
- Session P/L display
- Real-time updates every 5 seconds

### ✅ Holdings Page (Mobile Design)
- Total value, gain/loss, return
- Allocation pie chart
- Search functionality
- Detailed holdings cards
- Click to trade

## Troubleshooting

### Backend Not Connecting
1. Check backend is running: `curl http://localhost:8000/health`
2. Check CORS settings in `backend/main.py`
3. Verify port 8000 is not in use

### Prices Not Showing
- Backend automatically generates prices
- Prices update every 5 seconds
- Check browser console for errors

### Orders Not Executing
1. Ensure backend is running
2. Check account balance (default: $10,000)
3. Verify stock ticker is valid
4. Check backend logs for errors

## API Endpoints

- **Market Prices**: `GET /api/market/overview`
- **Stock Price**: `GET /api/market/price/{ticker}`
- **Place Order**: `POST /api/trades/place-order`
- **Get Positions**: `GET /api/positions/?account_id=1`
- **Account Balance**: `GET /api/account/balance/1`

## Default Account
- **Account ID**: 1
- **Initial Balance**: $10,000
- **Can deposit/withdraw** from account page

---

**All pages now match the mobile TradePulse Pro design!** 🎉

