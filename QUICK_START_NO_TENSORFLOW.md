# 🚀 Quick Start Without TensorFlow (Python 3.14)

Since TensorFlow doesn't support Python 3.14 yet, here's how to run the project **without LSTM** for now.

---

## ✅ Step 1: Install Required Packages (Skip TensorFlow)

```powershell
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"

# Install everything except TensorFlow
pip install pandas numpy yfinance xgboost scikit-learn ta lxml beautifulsoup4 requests nbconvert ipykernel
```

---

## ✅ Step 2: Run XGBoost Pipeline (Without LSTM)

```powershell
# Run pipeline skipping LSTM step
py run_lstm_pipeline.py --top_k 20 --train_end 2024-12-31 --test_end 2025-12-31 --skip_lstm
```

This will:
- ✅ Run XGBoost portfolio selection
- ✅ Compare portfolio vs QQQ
- ✅ Export JSONs for frontend
- ⏭️ Skip LSTM (needs TensorFlow)

---

## ✅ Step 3: Export JSONs

```powershell
py export_jsons.py
```

---

## ✅ Step 4: Start Frontend

```powershell
npm run dev
```

Then open: `http://localhost:3000/dashboard/models`

**You'll see:**
- ✅ XGBoost portfolio table
- ✅ Portfolio vs QQQ graph
- ⏭️ LSTM predictions (will be empty until TensorFlow is installed)

---

## 🔧 Option: Try TensorFlow CPU (May Work)

If you want to try LSTM anyway:

```powershell
# Try TensorFlow CPU version
pip install tensorflow-cpu

# If that fails, try nightly build
pip install tf-nightly

# Then run full pipeline
py run_lstm_pipeline.py --top_k 20 --train_end 2024-12-31 --test_end 2025-12-31
```

---

## 📋 What Works Right Now

✅ **XGBoost Portfolio Selection** - Fully functional  
✅ **Portfolio vs QQQ Comparison** - Fully functional  
✅ **Frontend Display** - Shows XGBoost results  
⏭️ **LSTM Predictions** - Needs TensorFlow (Python 3.11/3.12)

---

## 🎯 Recommended Workflow

**For now:**
1. Run XGBoost pipeline with `--skip_lstm`
2. View results in frontend
3. LSTM can be added later when TensorFlow is available

**Later (when you have Python 3.11/3.12):**
1. Install Python 3.11 or 3.12
2. Create virtual environment
3. Install all dependencies including TensorFlow
4. Run full pipeline with LSTM

---

**You can still demonstrate the project with XGBoost results!** 🎉

