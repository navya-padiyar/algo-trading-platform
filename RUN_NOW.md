# 🚀 Run Project Now (Without TensorFlow)

**Quick guide to run the project with Python 3.14 (skipping LSTM for now)**

---

## ✅ Step 1: Check What's Installed

```powershell
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"
py check_dependencies.py
```

---

## ✅ Step 2: Install Missing Packages (Skip TensorFlow)

```powershell
# Install everything except TensorFlow
pip install pandas numpy yfinance xgboost scikit-learn ta lxml beautifulsoup4 requests nbconvert ipykernel
```

---

## ✅ Step 3: Run XGBoost Pipeline

```powershell
# Run without LSTM (since TensorFlow isn't available)
py run_lstm_pipeline.py --top_k 20 --train_end 2024-12-31 --test_end 2025-12-31 --skip_lstm
```

**What this does:**
- ✅ Runs XGBoost portfolio selection (20 stocks)
- ✅ Compares portfolio vs QQQ
- ✅ Exports JSONs for frontend
- ⏭️ Skips LSTM (needs TensorFlow)

---

## ✅ Step 4: Start Frontend

```powershell
npm run dev
```

Open: `http://localhost:3000/dashboard/models`

**You'll see:**
- ✅ XGBoost portfolio table
- ✅ Portfolio vs QQQ comparison graph
- ⏭️ LSTM section (empty until TensorFlow is installed)

---

## 📊 What Works

✅ **XGBoost Portfolio Selection** - Fully working  
✅ **Portfolio vs QQQ Graph** - Fully working  
✅ **Frontend Display** - Shows all XGBoost results  
⏭️ **LSTM Predictions** - Needs TensorFlow (can add later)

---

## 🎯 Complete Command Chain

```powershell
# 1. Navigate to project
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"

# 2. Check dependencies
py check_dependencies.py

# 3. Install packages (if needed)
pip install pandas numpy yfinance xgboost scikit-learn ta lxml beautifulsoup4 requests nbconvert ipykernel

# 4. Run XGBoost pipeline (skip LSTM)
py run_lstm_pipeline.py --top_k 20 --skip_lstm

# 5. Export JSONs
py export_jsons.py

# 6. Start frontend
npm run dev
```

---

## 💡 Later: Add TensorFlow

When you want LSTM predictions:

1. **Option A**: Install Python 3.11/3.12 and use that
2. **Option B**: Try `pip install tensorflow-cpu` (may work)
3. **Option C**: Try `pip install tf-nightly` (may work)

Then run full pipeline:
```powershell
py run_lstm_pipeline.py --top_k 20 --train_end 2024-12-31 --test_end 2025-12-31
```

---

**You can demonstrate the project with XGBoost results right now!** 🎉

