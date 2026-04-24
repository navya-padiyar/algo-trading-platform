# 🚀 Commands to Execute LSTM in Backend

Complete command guide to run LSTM predictions.

---

## 📋 Prerequisites Check

First, check what's installed:

```powershell
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"
py check_dependencies.py
```

---

## 🔧 Step 1: Try Installing TensorFlow

### Option A: Try TensorFlow CPU (May Work on Python 3.14)

```powershell
pip install tensorflow-cpu
```

### Option B: Try TensorFlow Nightly (May Have 3.14 Support)

```powershell
pip install tf-nightly
```

### Option C: Try Regular TensorFlow (Unlikely to Work)

```powershell
pip install tensorflow
```

**If all fail**, TensorFlow doesn't support Python 3.14 yet. You'll need Python 3.11 or 3.12.

---

## ✅ Step 2: Verify TensorFlow Installation

```powershell
python -c "import tensorflow as tf; print(f'TensorFlow {tf.__version__} installed successfully!')"
```

If this works, proceed to Step 3. If not, see "Alternative Methods" below.

---

## 🎯 Step 3: Run LSTM Notebook

### Method 1: Execute Notebook via Command Line (Automated)

```powershell
# Using nbconvert (recommended)
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm.ipynb --inplace

# Or using the helper script
py run_lstm_notebook.py
```

### Method 2: Run via Pipeline (Full Automation)

```powershell
# Run complete pipeline including LSTM
py run_lstm_pipeline.py --top_k 20 --train_end 2024-12-31 --test_end 2025-12-31 --auto-execute
```

This will:
1. Run XGBoost portfolio selection
2. Compare vs QQQ
3. Execute LSTM notebook automatically
4. Export all JSONs

### Method 3: Manual Notebook Execution

1. Open `AlgoTrading_Project_lstm.ipynb` in Jupyter/Colab
2. Make sure dates are set in Cell 2:
   ```python
   train_end_date = pd.Timestamp("2024-12-31")
   test_end_date = pd.Timestamp("2025-12-31")
   ```
3. Run all cells: **Cell → Run All** (or `Ctrl + Shift + Enter`)

---

## 📊 Step 4: Verify LSTM Output

After running, check if predictions were created:

```powershell
# Check if CSV was created
dir lstm_preds.csv

# View first few lines
python -c "import pandas as pd; df = pd.read_csv('lstm_preds.csv'); print(df.head()); print(f'\nTotal predictions: {len(df)}')"
```

---

## 📤 Step 5: Export to Frontend

```powershell
# Export LSTM predictions to JSON
py export_jsons.py
```

This creates `public/lstm_preds.json` for the frontend.

---

## 🔄 Complete Command Chain (All-in-One)

```powershell
# 1. Navigate to project
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"

# 2. Try installing TensorFlow
pip install tensorflow-cpu
# OR: pip install tf-nightly

# 3. Verify TensorFlow
python -c "import tensorflow as tf; print(f'TensorFlow {tf.__version__} OK')"

# 4. Run XGBoost first (to get portfolio)
py xgboost_portfolio.py --top_k 20

# 5. Compare vs QQQ
py compare_vs_nasdaq.py

# 6. Export initial JSONs
py export_jsons.py

# 7. Execute LSTM notebook
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm.ipynb --inplace
# OR: py run_lstm_notebook.py

# 8. Export final JSONs (including LSTM)
py export_jsons.py

# 9. Start frontend
npm run dev
```

---

## ⚠️ Alternative: If TensorFlow Won't Install

### Option A: Use Python 3.11/3.12

1. **Download Python 3.11 or 3.12** from [python.org](https://www.python.org/downloads/)
2. **Install it** (check "Add to PATH" during installation)
3. **Create virtual environment:**
   ```powershell
   py -3.11 -m venv venv_lstm
   venv_lstm\Scripts\activate
   ```
4. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```
5. **Run LSTM:**
   ```powershell
   jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm.ipynb --inplace
   ```

### Option B: Use Google Colab

1. Upload `AlgoTrading_Project_lstm.ipynb` to Google Colab
2. Upload `lstm_helper.py` to Colab
3. Run all cells
4. Download `lstm_preds.csv`
5. Place it in your project folder
6. Run `py export_jsons.py`

### Option C: Skip LSTM for Now

```powershell
# Run pipeline without LSTM
py run_lstm_pipeline.py --top_k 20 --skip_lstm
```

---

## 🔍 Troubleshooting

### "ModuleNotFoundError: No module named 'tensorflow'"

**Solution:** TensorFlow not installed or Python 3.14 not supported.
- Try: `pip install tensorflow-cpu`
- Or: Use Python 3.11/3.12

### "No portfolio tickers found"

**Solution:** Run XGBoost first:
```powershell
py xgboost_portfolio.py --top_k 20
py export_jsons.py
```

### "Notebook execution timed out"

**Solution:** LSTM training takes time. Increase timeout:
```powershell
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm.ipynb --inplace --ExecutePreprocessor.timeout=3600
```

### "lstm_preds.csv not found after execution"

**Solution:** Check notebook for errors. Run manually in Jupyter to see full error messages.

---

## 📝 Quick Reference

| Task | Command |
|------|---------|
| Install TensorFlow | `pip install tensorflow-cpu` |
| Verify TensorFlow | `python -c "import tensorflow; print('OK')"` |
| Run notebook | `jupyter nbconvert --execute AlgoTrading_Project_lstm.ipynb --inplace` |
| Run via script | `py run_lstm_notebook.py` |
| Run full pipeline | `py run_lstm_pipeline.py --top_k 20 --auto-execute` |
| Check output | `dir lstm_preds.csv` |
| Export JSONs | `py export_jsons.py` |

---

## ✅ Success Indicators

After successful execution, you should see:
- ✅ `lstm_preds.csv` file created
- ✅ `public/lstm_preds.json` file created
- ✅ Frontend shows LSTM predictions on Trading page

---

**Start with Step 1 and work through each step!** 🚀








