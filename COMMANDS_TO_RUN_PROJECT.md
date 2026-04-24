# 🚀 Complete Commands to Run This Project

Step-by-step guide to execute the entire Algo Trading project.

---

## 📋 Prerequisites Check

```powershell
# Navigate to project directory
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"

# Check Python version
py --version

# Check Node.js version
node --version
```

---

## 🔧 Step 1: Install Python Dependencies

### **Option A: Install Everything (Recommended)**

```powershell
# Install all packages including PyTorch (works with Python 3.14)
pip install -r requirements.txt
```

### **Option B: Install Without TensorFlow (If you have Python 3.14)**

```powershell
# Install core packages
pip install pandas numpy yfinance xgboost scikit-learn ta lxml beautifulsoup4 requests nbconvert ipykernel torch
```

### **Option C: Install PyTorch Only (Alternative to TensorFlow)**

```powershell
# PyTorch works with Python 3.14!
pip install torch
```

---

## ✅ Step 2: Verify Dependencies

```powershell
# Check what's installed
py check_dependencies.py
```

**Expected output**: All packages should show ✓ (green checkmark)

---

## 🎯 Step 3: Run XGBoost Portfolio Selection

```powershell
# Run XGBoost to select top 20 stocks
py xgboost_portfolio.py --top_k 20

# Or with custom parameters
py xgboost_portfolio.py --top_k 20 --period 2y --interval 1d
```

**What this does**:
- Downloads S&P 500 stock data
- Calculates technical indicators (RSI, MACD, SMA, ATR)
- Trains XGBoost model
- Selects top-K portfolio
- Saves signals to `signals_for_tradingview.csv`

**Output files**:
- `signals_for_tradingview.csv`
- `portfolio.csv` (if generated)

---

## 📊 Step 4: Compare Portfolio vs Benchmark

```powershell
# Compare XGBoost portfolio vs QQQ (NASDAQ)
py compare_vs_nasdaq.py
```

**Output file**: `portfolio_vs_qqq.csv`

---

## 🤖 Step 5: Run LSTM Predictions

### **Option A: Using PyTorch (Recommended for Python 3.14)**

```powershell
# Method 1: Run via pipeline script
py run_lstm_pipeline.py --top_k 20 --train_end 2024-12-31 --test_end 2025-12-31 --skip_xgboost --skip_comparison

# Method 2: Run notebook manually
# Open AlgoTrading_Project_lstm_pytorch.ipynb in Jupyter
# Or execute via command:
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm_pytorch.ipynb --inplace
```

### **Option B: Using TensorFlow (If you have Python 3.11/3.12)**

```powershell
# Run LSTM notebook
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm.ipynb --inplace

# Or use pipeline
py run_lstm_pipeline.py --top_k 20 --train_end 2024-12-31 --test_end 2025-12-31 --auto-execute
```

**Output file**: `lstm_preds.csv`

---

## 📤 Step 6: Export Data for Frontend

```powershell
# Convert all CSV files to JSON for frontend
py export_jsons.py
```

**This creates**:
- `public/portfolio.json`
- `public/signals.json`
- `public/portfolio_vs_qqq.json`
- `public/unsupervised_vs_spy.json` (if available)
- `public/lstm_preds.json` (if available)

---

## 🎨 Step 7: Start Frontend

```powershell
# Install Node.js dependencies (first time only)
npm install

# Start development server
npm run dev
```

**Open browser**: `http://localhost:3000`

---

## 🎯 Complete Command Chain (All-in-One)

```powershell
# 1. Navigate to project
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"

# 2. Check dependencies
py check_dependencies.py

# 3. Install if needed
pip install -r requirements.txt

# 4. Run XGBoost portfolio selection
py xgboost_portfolio.py --top_k 20

# 5. Compare vs benchmark
py compare_vs_nasdaq.py

# 6. Run LSTM (PyTorch version)
# Option A: Use pipeline
py run_lstm_pipeline.py --top_k 20 --train_end 2024-12-31 --test_end 2025-12-31 --skip_xgboost --skip_comparison

# Option B: Or run notebook manually
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm_pytorch.ipynb --inplace

# 7. Export JSONs
py export_jsons.py

# 8. Start frontend
npm run dev
```

---

## 🔄 Quick Re-run (After Initial Setup)

If you've already run everything once:

```powershell
# Quick re-run of everything
py run_lstm_pipeline.py --top_k 20 --train_end 2024-12-31 --test_end 2025-12-31
py export_jsons.py
npm run dev
```

---

## 📊 View Results

### **In Frontend**:
1. **Dashboard**: `http://localhost:3000/dashboard`
   - Portfolio overview
   - Performance metrics

2. **Analytics**: `http://localhost:3000/dashboard/analytics`
   - Portfolio vs QQQ graph
   - Unsupervised strategy vs SPY graph

3. **Models**: `http://localhost:3000/dashboard/models`
   - XGBoost portfolio table
   - LSTM predictions
   - Model controls

4. **Trading**: `http://localhost:3000/dashboard/trading`
   - Trading terminal
   - LSTM price predictions per stock

### **In Files**:
- `signals_for_tradingview.csv` - All trading signals
- `portfolio_vs_qqq.csv` - Performance comparison
- `lstm_preds.csv` - LSTM price predictions
- `public/*.json` - Frontend-ready data

---

## 🛠️ Troubleshooting

### **Issue: "ModuleNotFoundError"**

```powershell
# Install missing package
pip install <package_name>

# Or reinstall all
pip install -r requirements.txt
```

### **Issue: "TensorFlow not found" (Python 3.14)**

**Solution**: Use PyTorch instead
```powershell
pip install torch
# Then use AlgoTrading_Project_lstm_pytorch.ipynb
```

### **Issue: "Portfolio not found"**

```powershell
# Run XGBoost first
py xgboost_portfolio.py --top_k 20
py export_jsons.py
```

### **Issue: "Frontend shows empty data"**

```powershell
# Re-export JSONs
py export_jsons.py

# Restart frontend
npm run dev
```

---

## 📝 Custom Parameters

### **XGBoost Portfolio**:
```powershell
py xgboost_portfolio.py --top_k 30 --period 5y --interval 1d
```

### **LSTM Pipeline**:
```powershell
py run_lstm_pipeline.py --top_k 20 --train_end 2023-12-31 --test_end 2024-12-31
```

### **Skip Steps**:
```powershell
# Skip XGBoost (use existing portfolio)
py run_lstm_pipeline.py --skip_xgboost --top_k 20

# Skip LSTM (only run XGBoost)
py run_lstm_pipeline.py --skip_lstm --top_k 20
```

---

## ✅ Verification Checklist

After running, verify:

- [ ] `signals_for_tradingview.csv` exists and has data
- [ ] `portfolio_vs_qqq.csv` exists
- [ ] `lstm_preds.csv` exists (if LSTM ran)
- [ ] `public/portfolio.json` exists
- [ ] `public/portfolio_vs_qqq.json` exists
- [ ] Frontend loads at `http://localhost:3000`
- [ ] Graphs display data in Analytics page
- [ ] Portfolio table shows stocks in Models page

---

## 🎓 For Presentation

**Quick Demo Commands**:
```powershell
# 1. Show XGBoost portfolio
py xgboost_portfolio.py --top_k 20
py export_jsons.py

# 2. Show LSTM predictions (if time permits)
# Use PyTorch version for Python 3.14 compatibility
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm_pytorch.ipynb --inplace
py export_jsons.py

# 3. Start frontend
npm run dev
```

**Then show**:
- Dashboard with portfolio
- Analytics page with graphs
- Models page with predictions
- Trading page with LSTM price forecasts

---

## 📚 Additional Resources

- **DBMS Aspects**: See `DBMS_ASPECTS.md`
- **PyTorch LSTM Guide**: See `PYTORCH_LSTM_GUIDE.md`
- **Frontend Tech Stack**: See `FRONTEND_TECH_STACK.md`

---

**Happy Trading! 📈🚀**


