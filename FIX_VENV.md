# 🔧 Fix Virtual Environment Issue

## 🐛 **Problem Found**

Your `venv` was created with Python 3.14 (which doesn't exist):
```
venv/pyvenv.cfg shows:
home = C:\Python314
version = 3.14.0
executable = C:\Python314\python.exe
```

This causes the error: `did not find executable at 'C:\Python314\python.exe'`

---

## ✅ **Solution: Recreate Virtual Environment**

### **Option 1: Use System Python (Easiest)**

**Deactivate venv and use system Python:**

```powershell
# Exit venv (if active)
# Just close and reopen terminal, or:
# Remove venv activation from your shell

# Use system Python directly
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"
python xgboost_portfolio.py --top_k 20
```

**Install dependencies in system Python:**
```powershell
pip install xgboost pandas numpy yfinance ta scikit-learn torch
```

---

### **Option 2: Recreate venv with Python 3.12.7**

**Step 1: Delete old venv**
```powershell
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"
rmdir /s /q venv
```

**Step 2: Create new venv**
```powershell
python -m venv venv
```

**Step 3: Activate new venv**
```powershell
.\venv\Scripts\activate
```

**Step 4: Install dependencies**
```powershell
pip install -r requirements.txt
# Or manually:
pip install xgboost pandas numpy yfinance ta scikit-learn torch
```

**Step 5: Verify**
```powershell
python --version  # Should show Python 3.12.7
python -c "import xgboost; print('xgboost OK')"
```

---

## 🚀 **Quick Fix (Recommended)**

**Just use system Python without venv:**

```powershell
# Make sure you're NOT in venv
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"

# Install dependencies (if not already installed)
pip install xgboost pandas numpy yfinance ta scikit-learn torch

# Run scripts directly
python xgboost_portfolio.py --top_k 20
python compare_vs_nasdaq.py
python export_jsons.py
python run_lstm_direct.py
python export_jsons.py
```

---

## ✅ **Verification**

After fixing, verify:

```powershell
python --version  # Should show Python 3.12.7
python -c "import xgboost, pandas, torch; print('All OK')"
python xgboost_portfolio.py --top_k 20  # Should work without errors
```

---

**The issue is the venv pointing to non-existent Python 3.14. Use system Python or recreate venv!**


