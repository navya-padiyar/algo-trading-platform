# ✅ FIXED COMMANDS - All Errors Resolved

## 🔧 **Problems Fixed**

1. ✅ **Python Path Issue**: Scripts were looking for Python 3.14 (doesn't exist)
2. ✅ **Jupyter Kernel Issue**: Jupyter trying to use wrong Python path
3. ✅ **Batch Script Syntax**: Fixed `...` error in batch file
4. ✅ **Direct LSTM Execution**: Created `run_lstm_direct.py` to bypass Jupyter

---

## 📋 **CORRECTED COMMANDS (Use These)**

### **Step 1: XGBoost Portfolio**

```powershell
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"
python xgboost_portfolio.py --top_k 20
```

**Note:** Use `python` instead of `py` if `py` has path issues.

---

### **Step 2: Compare vs QQQ**

```powershell
python compare_vs_nasdaq.py
```

---

### **Step 3: Export JSONs**

```powershell
python export_jsons.py
```

---

### **Step 4: Run LSTM (FIXED - No Jupyter Needed)**

**Option A: Direct Python Script (Recommended)**
```powershell
python run_lstm_direct.py
python export_jsons.py
```

**Option B: Fixed Batch Script**
```powershell
run_lstm_simple.bat
```

**What Changed:**
- ✅ Created `run_lstm_direct.py` - runs LSTM without Jupyter
- ✅ Fixed batch script to use direct Python script
- ✅ No more Python314 path errors

---

### **Step 5: Start Frontend**

```powershell
npm run dev
```

**Open:** http://localhost:3000/dashboard/analytics

---

## 🎯 **All-in-One Fixed Command Chain**

```powershell
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"

# Use 'python' instead of 'py' to avoid path issues
python xgboost_portfolio.py --top_k 20
python compare_vs_nasdaq.py
python export_jsons.py
python run_lstm_direct.py
python export_jsons.py

# Start frontend (separate terminal)
npm run dev
```

---

## 🔍 **What Was Fixed**

### **1. Python Path Issue**
**Problem:** Scripts looking for `C:\Python314\python.exe` (doesn't exist)  
**Solution:** Use `python` command directly (uses system Python 3.12.7)

### **2. Jupyter Kernel Issue**
**Problem:** Jupyter trying to use wrong Python path  
**Solution:** Created `run_lstm_direct.py` - runs LSTM directly without Jupyter

### **3. Batch Script Syntax**
**Problem:** `... was unexpected at this time`  
**Solution:** Fixed Python command syntax in batch file

---

## ✅ **Verification**

After running commands, check:

```powershell
# Check files exist
dir public\*.json
dir lstm_preds.csv
dir portfolio_vs_qqq.csv
```

**Expected Files:**
- ✅ `public/portfolio.json`
- ✅ `public/portfolio_vs_qqq.json`
- ✅ `public/lstm_preds.json`
- ✅ `lstm_preds.csv`
- ✅ `portfolio_vs_qqq.csv`

---

## 🎨 **Frontend Changes You Can View**

### **1. Analytics Page** (http://localhost:3000/dashboard/analytics)
- **Portfolio vs QQQ Graph**: Real equity curve
- **Unsupervised Strategy Graph**: Strategy vs SPY

### **2. Models Page** (http://localhost:3000/dashboard/models)
- **Portfolio Table**: Top K stocks from XGBoost
- **LSTM Controls**: Run pipeline with custom parameters

### **3. Trading Page** (http://localhost:3000/dashboard/trading)
- **LSTM Predictions**: Real price predictions for selected stock

---

**All errors fixed! Use the commands above.** 🚀


