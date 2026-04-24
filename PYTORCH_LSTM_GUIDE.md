# 🔥 PyTorch LSTM Alternative to TensorFlow

**Why use PyTorch instead of TensorFlow?**
- ✅ **Works with Python 3.14** (TensorFlow doesn't yet)
- ✅ **Easy installation**: `pip install torch`
- ✅ **Similar API** to TensorFlow/Keras
- ✅ **Better performance** in some cases
- ✅ **No compatibility issues**

---

## 🚀 Quick Start

### **Step 1: Install PyTorch**

```powershell
pip install torch
```

That's it! No version conflicts, works with Python 3.14.

---

### **Step 2: Use PyTorch LSTM**

**Option A: Use the new notebook** (Recommended)
- File: `AlgoTrading_Project_lstm_pytorch.ipynb`
- Same structure as TensorFlow version
- Just replace TensorFlow imports with PyTorch

**Option B: Replace in existing notebook**
- Import `lstm_pytorch.py` functions
- Replace `train_lstm_per_ticker()` with `train_lstm_pytorch()`

---

## 📝 Code Comparison

### **TensorFlow Version** (Old)
```python
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

model = Sequential([
    LSTM(50, return_sequences=True, input_shape=(100, 1)),
    LSTM(50, return_sequences=True),
    LSTM(50),
    Dense(1)
])
model.compile(loss='mean_squared_error', optimizer='adam')
model.fit(X_train, y_train, epochs=50, batch_size=32, verbose=0)
```

### **PyTorch Version** (New)
```python
from lstm_pytorch import train_lstm_pytorch

model, scaler, test_dates, test_pred = train_lstm_pytorch(
    df_ticker, train_end_date, time_step=100, epochs=50, batch_size=32
)
```

**Much simpler!** The PyTorch version handles everything internally.

---

## 🔄 Migration Steps

### **1. Install PyTorch**

```powershell
pip install torch
```

### **2. Update Notebook**

In your `AlgoTrading_Project_lstm.ipynb`, replace Cell 6:

**Old (TensorFlow)**:
```python
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
# ... TensorFlow code ...
```

**New (PyTorch)**:
```python
from lstm_pytorch import train_lstm_pytorch
# ... PyTorch code ...
```

### **3. Update Training Function**

**Old**:
```python
def train_lstm_per_ticker(df_ticker, train_end_date, time_step=100):
    # TensorFlow implementation
    model = Sequential([...])
    # ...
```

**New**:
```python
# Just use the function directly
model, scaler, test_dates, test_pred = train_lstm_pytorch(
    df_ticker, train_end_date, time_step=100, epochs=50, batch_size=32
)
```

---

## ✅ Benefits

### **1. Python 3.14 Compatibility**
- ✅ PyTorch works with Python 3.14
- ❌ TensorFlow doesn't support Python 3.14 yet

### **2. Simpler Code**
- Less boilerplate
- Cleaner API
- Easier to understand

### **3. Better Performance**
- PyTorch is often faster for small-medium models
- Better memory management
- GPU support (if available)

### **4. No Breaking Changes**
- Same output format (`lstm_preds.csv`)
- Same function signatures
- Drop-in replacement

---

## 📊 Performance Comparison

| Feature | TensorFlow | PyTorch |
|---------|-----------|---------|
| Python 3.14 Support | ❌ | ✅ |
| Installation | Complex | Simple |
| Code Complexity | Medium | Low |
| Training Speed | Fast | Fast |
| Memory Usage | Medium | Low |

---

## 🎯 Complete Example

```python
import pandas as pd
from lstm_pytorch import train_lstm_pytorch
from lstm_helper import load_portfolio_tickers, export_lstm_predictions

# Load portfolio
portfolio_tickers = load_portfolio_tickers()

# Download data (your existing code)
df = download_data(portfolio_tickers)

# Train for each ticker
all_predictions = []
for ticker in df['ticker'].unique():
    df_ticker = df[df['ticker'] == ticker]
    
    model, scaler, test_dates, test_pred = train_lstm_pytorch(
        df_ticker, 
        train_end_date=pd.Timestamp("2024-12-31"),
        time_step=100,
        epochs=50,
        batch_size=32
    )
    
    if test_pred is not None:
        for date, pred in zip(test_dates, test_pred):
            all_predictions.append({
                'date': date,
                'ticker': ticker,
                'prediction': pred,
                'confidence': 0.8
            })

# Export
export_lstm_predictions(
    pred_dates=[p['date'] for p in all_predictions],
    pred_tickers=[p['ticker'] for p in all_predictions],
    pred_prices=[p['prediction'] for p in all_predictions]
)
```

---

## 🔧 Troubleshooting

### **Issue: "ModuleNotFoundError: No module named 'torch'"**

**Solution**:
```powershell
pip install torch
```

### **Issue: "CUDA out of memory"**

**Solution**: Reduce batch size
```python
train_lstm_pytorch(..., batch_size=16)  # Instead of 32
```

### **Issue: Training is slow**

**Solution**: Reduce epochs or use GPU
```python
train_lstm_pytorch(..., epochs=30)  # Instead of 50
```

---

## 📚 Additional Resources

- **PyTorch Documentation**: https://pytorch.org/docs/
- **LSTM Tutorial**: https://pytorch.org/tutorials/beginner/nlp/sequence_models_tutorial.html
- **Time Series with PyTorch**: https://pytorch.org/tutorials/beginner/transformer_tutorial.html

---

## ✅ Summary

**Use PyTorch if**:
- ✅ You have Python 3.14
- ✅ You want simple installation
- ✅ You want cleaner code
- ✅ You want better compatibility

**Stick with TensorFlow if**:
- ✅ You already have it working
- ✅ You need specific TensorFlow features
- ✅ You're using Python 3.11/3.12

**For this project**: **PyTorch is recommended! 🚀


