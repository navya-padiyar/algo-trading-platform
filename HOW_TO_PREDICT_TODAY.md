# How to Predict Today's Stock Prices

This guide explains how to run LSTM and XGBoost models to predict today's stock prices.

## Quick Start

Simply run:
```powershell
python predict_today.py
```

## What the Script Does

1. **Loads Historical Data**: Reads from `ohlcv_multiticker.csv`
2. **LSTM Predictions**: Trains LSTM models on historical data and predicts today's closing price
3. **XGBoost Signals**: Generates buy/sell signals using XGBoost (if dependencies are available)
4. **Combines Results**: Merges LSTM predictions with XGBoost signals
5. **Displays Summary**: Shows predictions sorted by expected price change

## Output

The script will:
- Display predictions for each stock in the console
- Save results to `predictions_today_YYYYMMDD.csv`
- Show top 10 predictions by expected price increase

## Example Output

```
TOP 10 PREDICTIONS (by predicted price increase):
Ticker   |    Predicted |       Actual |   Change % |   XGB Prob
AEP      | $    121.42 |      $114.62 |     +5.93% |        N/A
A        | $    145.94 |      $138.52 |     +5.36% |        N/A
ABT      | $    129.83 |      $125.20 |     +3.70% |        N/A
...
```

## Configuration

### Process All Tickers

By default, the script processes only the first 20 tickers for faster execution. To process all tickers, edit `predict_today.py` and change:

```python
if len(all_tickers) > 20:
```

to:

```python
if len(all_tickers) > 999999:  # Process all tickers
```

### Enable XGBoost Signals

To get XGBoost buy/sell signals, install the required dependency:

```powershell
pip install ta
```

Then run the script again. XGBoost signals will appear in the output.

## Understanding the Results

- **Predicted Price**: LSTM model's prediction for today's closing price
- **Actual Price**: Latest available closing price in your data
- **Change %**: Predicted percentage change from actual price
  - Positive = predicted price increase
  - Negative = predicted price decrease
- **XGB Prob**: XGBoost buy signal probability (0-100%)
  - Higher values = stronger buy signal
  - Requires `ta` module to be installed

## Date Handling

The script automatically:
- Uses the latest date in your CSV as "today"
- Trains on data up to "yesterday"
- Predicts for "today"

If your data is up to date, it will predict for the actual current date. Otherwise, it predicts for the latest date available in your data.

## Troubleshooting

### "No module named 'ta'"
- Install with: `pip install ta`
- Or continue without XGBoost signals (LSTM will still work)

### "Insufficient data"
- Some stocks may not have enough historical data
- The script will skip these and continue with others

### "ohlcv_multiticker.csv not found"
- Run XGBoost first: `python xgboost_portfolio.py --top_k 20`
- This will generate the required CSV file

## Next Steps

After running predictions:
1. Review the CSV output file: `predictions_today_YYYYMMDD.csv`
2. Compare predictions with actual market prices
3. Use XGBoost signals to filter high-probability trades
4. Combine LSTM price predictions with XGBoost buy signals for best results

## Tips

- **Best Predictions**: Stocks with both high LSTM predicted increase AND high XGBoost probability
- **Risk Management**: Always verify predictions with actual market data
- **Regular Updates**: Run daily to get fresh predictions
- **Data Quality**: Ensure your CSV has recent data for better predictions

