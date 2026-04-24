# 📓 How to Run All Cells in Jupyter Notebook

Multiple ways to execute all cells in `AlgoTrading_Project_lstm.ipynb`.

---

## 🎯 Method 1: Jupyter Notebook UI (Easiest)

### **In Jupyter Notebook:**
1. Open `AlgoTrading_Project_lstm.ipynb` in Jupyter
2. Click **"Cell"** menu → **"Run All"**
3. Or press **`Ctrl + Shift + Enter`** (Windows) / **`Cmd + Shift + Enter`** (Mac)

### **In JupyterLab:**
1. Open notebook in JupyterLab
2. Click **"Run"** menu → **"Run All Cells"**

### **In Google Colab:**
1. Open notebook in Colab
2. Click **"Runtime"** menu → **"Run all"**
3. Or press **`Ctrl + F9`**

---

## 🚀 Method 2: Command Line (Automated)

### **Option A: Using nbconvert (Recommended)**

```powershell
# Install required package (one-time)
pip install nbconvert ipykernel

# Execute all cells
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm.ipynb --inplace

# Or save to new file
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm.ipynb --output AlgoTrading_Project_lstm_executed.ipynb
```

**What it does:**
- Runs all cells in order
- Saves output back to notebook
- `--inplace` updates the original file
- Without `--inplace`, creates a new file

---

### **Option B: Using Python Script**

```powershell
# Install required packages (one-time)
pip install nbconvert ipykernel

# Run the helper script
py run_lstm_notebook.py
```

**Or specify a notebook:**
```powershell
py run_lstm_notebook.py AlgoTrading_Project_lstm.ipynb
```

---

### **Option C: Using papermill (Best for Parameterized Notebooks)**

```powershell
# Install papermill
pip install papermill

# Execute notebook
papermill AlgoTrading_Project_lstm.ipynb AlgoTrading_Project_lstm_output.ipynb
```

**Benefits:**
- Can pass parameters to notebook
- Better error handling
- Progress tracking

---

## 🔧 Method 3: Integrated into Pipeline

Add to your workflow:

```powershell
# Complete pipeline with notebook execution
cd "C:\Users\navya\OneDrive\Desktop\AlgoTrading_Project"

# 1. Run XGBoost
py xgboost_portfolio.py --top_k 20

# 2. Compare vs QQQ
py compare_vs_nasdaq.py

# 3. Export initial JSONs
py export_jsons.py

# 4. Execute LSTM notebook (NEW!)
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm.ipynb --inplace

# 5. Export final JSONs (including LSTM)
py export_jsons.py

# 6. Start frontend
npm run dev
```

---

## 📝 Method 4: Create a Batch Script (Windows)

Create `run_lstm.bat`:

```batch
@echo off
echo Running LSTM notebook...
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm.ipynb --inplace
if %errorlevel% == 0 (
    echo ✓ Notebook executed successfully!
    py export_jsons.py
) else (
    echo ✗ Notebook execution failed!
    pause
)
```

**Then just double-click** `run_lstm.bat` to run everything!

---

## 🐍 Method 5: Python Script with Error Handling

Use the provided `run_lstm_notebook.py`:

```powershell
# First time: Install dependencies
pip install nbconvert ipykernel

# Run notebook
py run_lstm_notebook.py
```

**Features:**
- ✅ Error handling
- ✅ Progress messages
- ✅ Saves executed notebook
- ✅ Returns exit code for automation

---

## ⚙️ Method 6: VS Code (If Using VS Code)

1. Install **"Jupyter"** extension in VS Code
2. Open `AlgoTrading_Project_lstm.ipynb`
3. Click **"Run All"** button at the top
4. Or press **`Ctrl + Shift + P`** → Type "Run All Cells"

---

## 🎯 Recommended Workflow

### **For Development (Interactive):**
Use **Method 1** (Jupyter UI) - See outputs, debug easily

### **For Automation (Command Line):**
Use **Method 2A** (nbconvert) - Fast, reliable, scriptable

### **For Production Pipeline:**
Add to your command chain:
```powershell
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm.ipynb --inplace
```

---

## 🔍 Troubleshooting

### **"jupyter: command not found"**
```powershell
pip install jupyter nbconvert ipykernel
```

### **"Kernel not found"**
```powershell
python -m ipykernel install --user --name=python3
```

### **"Timeout error"**
Increase timeout:
```powershell
jupyter nbconvert --to notebook --execute AlgoTrading_Project_lstm.ipynb --ExecutePreprocessor.timeout=1200 --inplace
```

### **"Module not found"**
Make sure all Python dependencies are installed:
```powershell
pip install pandas numpy yfinance tensorflow scikit-learn xgboost ta
```

---

## 📋 Quick Reference

| Method | Command | Best For |
|--------|---------|----------|
| Jupyter UI | Cell → Run All | Interactive development |
| nbconvert | `jupyter nbconvert --execute` | Automation |
| Python script | `py run_lstm_notebook.py` | Custom workflows |
| Papermill | `papermill notebook.ipynb` | Parameterized notebooks |

---

**Easiest for you**: Use **Method 2A** (nbconvert) - one command, runs everything! 🚀


