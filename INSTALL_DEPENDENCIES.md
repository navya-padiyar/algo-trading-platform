# 📦 Install All Dependencies

Quick guide to install all required Python packages for the Algo Trading Project.

---

## 🚀 Quick Install (All at Once)

```powershell
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"
pip install -r requirements.txt
```

---

## 📋 Manual Install (Step by Step)

If the requirements file doesn't work, install packages individually:

### **Core Dependencies:**
```powershell
pip install pandas numpy
```

### **Machine Learning:**
```powershell
pip install xgboost scikit-learn tensorflow
```

### **Data & Analysis:**
```powershell
pip install yfinance ta lxml beautifulsoup4 requests
```

### **Portfolio Optimization:**
```powershell
pip install PyPortfolioOpt statsmodels
```

### **Notebook Execution (Optional):**
```powershell
pip install nbconvert ipykernel
```

---

## 🔍 Verify Installation

Check if packages are installed:

```powershell
python -c "import pandas, numpy, xgboost, yfinance, tensorflow; print('✓ All core packages installed')"
```

---

## ⚠️ Common Issues

### **"ModuleNotFoundError: No module named 'pandas_datareader'"**
- **Solution**: This package is **not needed** anymore. We use `yfinance` instead.
- The notebook has been updated to remove this import.

### **"ModuleNotFoundError: No module named 'tensorflow'"**
```powershell
pip install tensorflow
```

### **"ModuleNotFoundError: No module named 'xgboost'"**
```powershell
pip install xgboost
```

### **"ModuleNotFoundError: No module named 'yfinance'"**
```powershell
pip install yfinance
```

---

## 📝 Current Error Fix

Based on your error, you're missing `pandas_datareader`, but **you don't need it**!

**The notebook has been updated** to remove the `pandas_datareader` import.

**To fix:**
1. The notebook cell has been updated (no action needed if you re-run)
2. Or manually remove this line from the notebook:
   ```python
   import pandas_datareader as pdr  # ← Remove this line
   ```

---

## ✅ After Installation

Run the pipeline again:
```powershell
py run_lstm_pipeline.py --top_k 20 --train_end 2024-12-31 --test_end 2025-12-31
```

---

**Note**: `pandas_datareader` is **not** in requirements.txt because we don't use it anymore. We use `yfinance` for all data fetching.


