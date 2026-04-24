"""
PyTorch-based LSTM implementation as alternative to TensorFlow.
This can replace TensorFlow in AlgoTrading_Project_lstm.ipynb

Installation: pip install torch
Works with Python 3.14!
"""

import pandas as pd
import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader
from sklearn.preprocessing import MinMaxScaler
import warnings
warnings.filterwarnings('ignore')


class StockDataset(Dataset):
    """PyTorch Dataset for stock price sequences"""
    def __init__(self, sequences, targets):
        self.sequences = torch.FloatTensor(sequences)
        self.targets = torch.FloatTensor(targets)
    
    def __len__(self):
        return len(self.sequences)
    
    def __getitem__(self, idx):
        return self.sequences[idx], self.targets[idx]


class LSTMModel(nn.Module):
    """Stacked LSTM model for stock price prediction"""
    def __init__(self, input_size=1, hidden_size=50, num_layers=3, output_size=1):
        super(LSTMModel, self).__init__()
        self.hidden_size = hidden_size
        self.num_layers = num_layers
        
        # Stacked LSTM layers
        self.lstm = nn.LSTM(
            input_size=input_size,
            hidden_size=hidden_size,
            num_layers=num_layers,
            batch_first=True
        )
        
        # Output layer
        self.fc = nn.Linear(hidden_size, output_size)
    
    def forward(self, x):
        # LSTM forward pass
        lstm_out, _ = self.lstm(x)
        
        # Take the last output
        last_output = lstm_out[:, -1, :]
        
        # Final prediction
        prediction = self.fc(last_output)
        return prediction


def create_sequences(data, time_step=100):
    """Create sequences for LSTM training"""
    X, y = [], []
    for i in range(len(data) - time_step - 1):
        X.append(data[i:(i + time_step)])
        y.append(data[i + time_step])
    return np.array(X), np.array(y)


def train_lstm_pytorch(df_ticker, train_end_date, time_step=100, epochs=50, batch_size=32):
    """
    Train PyTorch LSTM for a single ticker.
    
    Args:
        df_ticker: DataFrame with 'date' and 'close' columns for one ticker
        train_end_date: Date to split train/test
        time_step: Sequence length (default 100)
        epochs: Training epochs (default 50)
        batch_size: Batch size (default 32)
    
    Returns:
        model, scaler, test_dates, test_predictions
    """
    ticker = df_ticker['ticker'].iloc[0] if 'ticker' in df_ticker.columns else 'UNKNOWN'
    print(f"\n  Training PyTorch LSTM for {ticker}...")
    
    # Split by date
    df_train_t = df_ticker[df_ticker['date'] <= train_end_date].copy()
    df_test_t = df_ticker[df_ticker['date'] > train_end_date].copy()
    
    if len(df_train_t) < time_step + 10 or len(df_test_t) == 0:
        print(f"    ⚠ Insufficient data for {ticker}, skipping")
        return None, None, None, None
    
    # Prepare data
    train_prices = df_train_t['close'].values.reshape(-1, 1)
    test_prices = df_test_t['close'].values
    
    # Scale
    scaler = MinMaxScaler(feature_range=(0, 1))
    train_scaled = scaler.fit_transform(train_prices)
    test_scaled = scaler.transform(test_prices.reshape(-1, 1))
    
    # Create sequences
    X_train, y_train = create_sequences(train_scaled.flatten(), time_step)
    X_test, y_test = create_sequences(test_scaled.flatten(), time_step)
    
    if len(X_train) == 0 or len(X_test) == 0:
        print(f"    ⚠ Could not create sequences for {ticker}, skipping")
        return None, None, None, None
    
    # Reshape for LSTM: (samples, time_steps, features)
    X_train = X_train.reshape(X_train.shape[0], X_train.shape[1], 1)
    X_test = X_test.reshape(X_test.shape[0], X_test.shape[1], 1)
    
    # Create PyTorch datasets
    train_dataset = StockDataset(X_train, y_train)
    test_dataset = StockDataset(X_test, y_test)
    
    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
    test_loader = DataLoader(test_dataset, batch_size=batch_size, shuffle=False)
    
    # Initialize model
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    model = LSTMModel(input_size=1, hidden_size=50, num_layers=3, output_size=1)
    model.to(device)
    
    # Loss and optimizer
    criterion = nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
    
    # Training loop
    model.train()
    for epoch in range(epochs):
        total_loss = 0
        for batch_X, batch_y in train_loader:
            batch_X = batch_X.to(device)
            batch_y = batch_y.to(device)
            
            # Forward pass
            optimizer.zero_grad()
            outputs = model(batch_X)
            loss = criterion(outputs.squeeze(), batch_y)
            
            # Backward pass
            loss.backward()
            optimizer.step()
            
            total_loss += loss.item()
        
        if (epoch + 1) % 10 == 0:
            avg_loss = total_loss / len(train_loader)
            print(f"    Epoch {epoch+1}/{epochs}, Loss: {avg_loss:.6f}")
    
    # Prediction
    model.eval()
    test_predictions = []
    with torch.no_grad():
        for batch_X, _ in test_loader:
            batch_X = batch_X.to(device)
            outputs = model(batch_X)
            test_predictions.extend(outputs.cpu().numpy().flatten())
    
    # Inverse transform predictions
    test_pred = scaler.inverse_transform(np.array(test_predictions).reshape(-1, 1)).flatten()
    
    # Get dates for predictions
    test_dates = df_test_t['date'].values[time_step + 1:time_step + 1 + len(test_pred)]
    
    print(f"    ✓ {ticker}: {len(test_pred)} predictions")
    return model, scaler, test_dates, test_pred


# Example usage (compatible with existing notebook structure)
if __name__ == "__main__":
    # Example: Load data and train
    print("PyTorch LSTM Implementation")
    print("=" * 60)
    print("Installation: pip install torch")
    print("Works with Python 3.14!")
    print("=" * 60)
    
    # Test with sample data
    dates = pd.date_range('2020-01-01', periods=1000, freq='D')
    prices = 100 + np.cumsum(np.random.randn(1000) * 0.5)
    
    df_sample = pd.DataFrame({
        'date': dates,
        'close': prices,
        'ticker': 'TEST'
    })
    
    train_end = pd.Timestamp('2024-12-31')
    
    model, scaler, test_dates, test_pred = train_lstm_pytorch(
        df_sample, train_end, time_step=100, epochs=20, batch_size=16
    )
    
    if test_pred is not None:
        print(f"\n✓ Successfully generated {len(test_pred)} predictions")
        print(f"  Date range: {test_dates[0]} to {test_dates[-1]}")
        print(f"  Prediction range: ${test_pred.min():.2f} to ${test_pred.max():.2f}")


