# 🔧 Fix TensorFlow Installation Issue

## Problem
TensorFlow doesn't have pre-built wheels for **Python 3.14** yet. You're getting:
```
ERROR: Could not find a version that satisfies the requirement tensorflow
```

---

## ✅ Solutions (Choose One)

### **Option 1: Use Python 3.11 or 3.12 (Recommended)**

TensorFlow officially supports Python 3.8-3.12.

**Steps:**
1. Install Python 3.11 or 3.12 from [python.org](https://www.python.org/downloads/)
2. Create a virtual environment:
   ```powershell
   py -3.11 -m venv venv
   venv\Scripts\activate
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

---

### **Option 2: Install TensorFlow CPU Version (May Work on 3.14)**

Try installing the CPU-only version:

```powershell
pip install tensorflow-cpu
```

Or try without version constraint:

```powershell
pip install tensorflow --upgrade
```

---

### **Option 3: Make TensorFlow Optional (For Now)**

If you only need XGBoost and not LSTM right now:

1. **Skip TensorFlow installation:**
   ```powershell
   pip install pandas numpy yfinance xgboost scikit-learn ta lxml beautifulsoup4 requests
   ```

2. **Run XGBoost pipeline only:**
   ```powershell
   py run_lstm_pipeline.py --top_k 20 --skip_lstm
   ```

3. **Run LSTM notebook later** when TensorFlow is available

---

### **Option 4: Use TensorFlow Nightly Build**

Try the nightly build (may have Python 3.14 support):

```powershell
pip install tf-nightly
```

---

## 🔍 Check Your Python Version

```powershell
python --version
# or
py --version
```

If it shows Python 3.14.x, that's why TensorFlow won't install.

---

## 📋 Quick Fix Commands

### **For Python 3.11/3.12:**
```powershell
# Install Python 3.11 or 3.12 first, then:
py -3.11 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### **For Python 3.14 (Try CPU version):**
```powershell
pip install tensorflow-cpu
# Then install rest
pip install pandas numpy yfinance xgboost scikit-learn ta lxml beautifulsoup4 requests
```

### **Skip TensorFlow for now:**
```powershell
# Install everything except TensorFlow
pip install pandas numpy yfinance xgboost scikit-learn ta lxml beautifulsoup4 requests nbconvert ipykernel
```

---

## ✅ Verify Installation

After installing, check:

```powershell
py check_dependencies.py
```

Or test TensorFlow directly:

```powershell
python -c "import tensorflow as tf; print(f'TensorFlow {tf.__version__} installed')"
```

---

## 🎯 Recommended Action

**Best solution**: Install Python 3.11 or 3.12 and use that for this project.

TensorFlow is essential for LSTM, so you'll need it eventually. Python 3.11/3.12 are stable and fully supported.

---

**After fixing, run:**
```powershell
py run_lstm_pipeline.py --top_k 20 --train_end 2024-12-31 --test_end 2025-12-31
```


