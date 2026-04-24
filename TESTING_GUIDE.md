# 🧪 Testing Guide - Verify Integration Works

## 🎯 **Quick Test: Add a Trade and See It in Frontend**

### **Step 1: Run Test Script**

```powershell
cd backend
python test_trade.py
```

This will:
- ✅ Check backend is running
- ✅ Place a test trade (BUY 10 AAPL shares)
- ✅ Show trade history
- ✅ Show portfolio
- ✅ Show open positions

---

## 🔍 **Manual Testing Steps**

### **Test 1: Place a Trade via API**

**Using PowerShell:**
```powershell
$body = @{
    ticker = "AAPL"
    trade_type = "BUY"
    order_method = "MARKET"
    quantity = 10
    account_id = 1
    model_id = 1
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/trades/place-order" `
    -Method POST `
    -Body $body `
    -ContentType "application/json"
```

**Using Browser (Swagger UI):**
1. Go to: http://localhost:8000/docs
2. Find `POST /api/trades/place-order`
3. Click "Try it out"
4. Fill in the form:
   ```json
   {
     "ticker": "AAPL",
     "trade_type": "BUY",
     "order_method": "MARKET",
     "quantity": 10,
     "account_id": 1,
     "model_id": 1
   }
   ```
5. Click "Execute"

**Using curl:**
```powershell
curl -X POST "http://localhost:8000/api/trades/place-order" `
  -H "Content-Type: application/json" `
  -d '{"ticker":"AAPL","trade_type":"BUY","order_method":"MARKET","quantity":10,"account_id":1,"model_id":1}'
```

---

### **Test 2: Verify Trade in Frontend**

1. **Open Frontend:** http://localhost:3000
2. **Go to Trading Page:** http://localhost:3000/dashboard/trading
3. **Check for:**
   - Trade appears in order history
   - Position shows up in positions panel
   - Balance updates

---

### **Test 3: Check Trade History API**

```powershell
# Get all trades
Invoke-RestMethod -Uri "http://localhost:8000/api/trades/history?account_id=1"

# Get trades for specific ticker
Invoke-RestMethod -Uri "http://localhost:8000/api/trades/history?account_id=1&ticker=AAPL"
```

**In Browser:**
- Go to: http://localhost:8000/api/trades/history?account_id=1

---

### **Test 4: Check Open Positions**

```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/positions/?account_id=1"
```

**In Browser:**
- Go to: http://localhost:8000/api/positions/?account_id=1

---

### **Test 5: Check Portfolio**

```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/models/portfolio?top_k=20"
```

**In Browser:**
- Go to: http://localhost:8000/api/models/portfolio?top_k=20

---

## 📊 **What to Verify**

### **Backend → Database:**
1. Trade saved in PostgreSQL `transaction_log` table
2. Account balance updated in `trading_account` table
3. Position created (if new) or updated

### **Backend → Frontend:**
1. Trade appears in trade history
2. Position shows in positions panel
3. Portfolio updates
4. Analytics reflect the trade

---

## 🔄 **Complete Test Flow**

### **1. Place Multiple Trades:**
```powershell
# Buy AAPL
Invoke-RestMethod -Uri "http://localhost:8000/api/trades/place-order" `
  -Method POST -Body (@{ticker="AAPL";trade_type="BUY";order_method="MARKET";quantity=10;account_id=1;model_id=1} | ConvertTo-Json) `
  -ContentType "application/json"

# Buy MSFT
Invoke-RestMethod -Uri "http://localhost:8000/api/trades/place-order" `
  -Method POST -Body (@{ticker="MSFT";trade_type="BUY";order_method="MARKET";quantity=5;account_id=1;model_id=1} | ConvertTo-Json) `
  -ContentType "application/json"

# Sell AAPL (partial)
Invoke-RestMethod -Uri "http://localhost:8000/api/trades/place-order" `
  -Method POST -Body (@{ticker="AAPL";trade_type="SELL";order_method="MARKET";quantity=5;account_id=1;model_id=1} | ConvertTo-Json) `
  -ContentType "application/json"
```

### **2. Verify in Frontend:**
- **Trading Page:** Should show 3 trades
- **Positions Page:** Should show:
  - AAPL: 5 shares (10 bought - 5 sold)
  - MSFT: 5 shares
- **Analytics Page:** Equity curve should update

---

## 🐛 **Troubleshooting**

### **Trade Not Appearing?**

1. **Check Backend Logs:**
   - Look at the terminal where `uvicorn` is running
   - Check for errors

2. **Check Database:**
   ```powershell
   # If using PostgreSQL
   psql -U postgres -d algotrading
   SELECT * FROM transaction_log ORDER BY timestamp DESC LIMIT 5;
   ```

3. **Check API Response:**
   - Use Swagger UI: http://localhost:8000/docs
   - Try the endpoint manually
   - Check response status code

4. **Check Frontend Console:**
   - Open browser DevTools (F12)
   - Check Console tab for errors
   - Check Network tab for API calls

---

## ✅ **Success Indicators**

You'll know it's working when:

1. ✅ **API Returns Success:**
   ```json
   {
     "transaction_id": 1,
     "ticker": "AAPL",
     "trade_type": "BUY",
     "price": 178.25,
     "quantity": 10,
     "total_value": 1782.50
   }
   ```

2. ✅ **Frontend Shows Trade:**
   - Trade appears in history table
   - Position updates
   - Balance changes

3. ✅ **Database Has Record:**
   - `transaction_log` table has new row
   - `trading_account` balance updated

---

## 🎯 **Quick Test Checklist**

- [ ] Backend running on port 8000
- [ ] Frontend running on port 3000
- [ ] Test script runs successfully
- [ ] Trade placed via API
- [ ] Trade appears in frontend
- [ ] Position shows correctly
- [ ] Analytics updates

---

## 📝 **Example Test Session**

```powershell
# 1. Start Backend (Terminal 1)
cd backend
uvicorn main:app --reload --port 8000

# 2. Start Frontend (Terminal 2)
npm run dev

# 3. Run Test Script (Terminal 3)
cd backend
python test_trade.py

# 4. Open Browser
# http://localhost:3000/dashboard/trading
# http://localhost:3000/dashboard/positions
# http://localhost:3000/dashboard/analytics
```

---

**🎉 Once you see the trade in the frontend, you know everything is working!**

