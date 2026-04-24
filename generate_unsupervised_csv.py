"""
Generate unsupervised_vs_spy.csv from the unsupervised notebook output.

This script expects that you have run algotrading_project_unsupervised.py
and have the portfolio_cumulative_return DataFrame available.

If you're running this from a notebook, you can copy-paste the relevant parts
or run this script after executing the unsupervised notebook.
"""

import pandas as pd
import numpy as np
import yfinance as yf
import datetime as dt
import warnings
warnings.filterwarnings('ignore')

# If you already have portfolio_cumulative_return from the notebook, skip to the export part
# Otherwise, we'll recreate it here (simplified version)

print("Generating unsupervised_vs_spy.csv...")
print("Note: This requires running the full unsupervised pipeline first.")
print("If you have portfolio_cumulative_return from the notebook, modify this script to use it directly.\n")

# For now, let's create a minimal example that shows the structure
# In practice, you should run the unsupervised notebook and export portfolio_cumulative_return

# Example: Create a simple CSV structure if the full pipeline hasn't been run
# Replace this with actual data from your notebook

try:
    # Try to load if portfolio_df was saved
    if pd.io.common.file_exists("portfolio_df.pkl"):
        portfolio_df = pd.read_pickle("portfolio_df.pkl")
        print("Loaded portfolio_df from pickle file")
    else:
        print("portfolio_df.pkl not found. Creating example data structure...")
        print("To generate real data, run algotrading_project_unsupervised.py first.")
        print("Or manually create portfolio_df with columns: 'Strategy Return' and 'SPY Buy&Hold'")
        
        # Create example data for demonstration
        dates = pd.date_range(start='2015-01-01', end='2021-01-29', freq='D')
        dates = dates[dates.weekday < 5]  # Business days only
        
        # Example equity curves (replace with real data)
        portfolio_df = pd.DataFrame({
            'Strategy Return': np.random.randn(len(dates)).cumsum() * 0.001,
            'SPY Buy&Hold': np.random.randn(len(dates)).cumsum() * 0.0008
        }, index=dates)
        
        print("Created example data. Replace with real data from your notebook!")

    # Convert returns to cumulative equity (if not already cumulative)
    if portfolio_df['Strategy Return'].min() < -0.5:  # Likely returns, not equity
        portfolio_cumulative_return = np.exp(np.log1p(portfolio_df).cumsum()) - 1
    else:
        portfolio_cumulative_return = portfolio_df.copy()

    # Ensure we have the right column names
    if 'Strategy Return' in portfolio_cumulative_return.columns:
        portfolio_cumulative_return = portfolio_cumulative_return.rename(columns={
            'Strategy Return': 'strategy_eq',
            'SPY Buy&Hold': 'spy_eq'
        })
    elif 'strategy_eq' not in portfolio_cumulative_return.columns:
        # Try to infer columns
        cols = portfolio_cumulative_return.columns.tolist()
        if len(cols) >= 2:
            portfolio_cumulative_return.columns = ['strategy_eq', 'spy_eq']
        else:
            raise ValueError(f"Expected 2 columns, got: {cols}")

    # Reset index to have 'date' as a column
    out = portfolio_cumulative_return.reset_index()
    if 'index' in out.columns:
        out = out.rename(columns={'index': 'date'})
    elif out.index.name == 'date':
        out = out.reset_index()

    # Ensure date column exists
    if 'date' not in out.columns:
        out['date'] = out.index if isinstance(out.index, pd.DatetimeIndex) else pd.date_range(start='2015-01-01', periods=len(out))

    # Select only the columns we need
    out = out[['date', 'strategy_eq', 'spy_eq']].copy()

    # Save to CSV
    out.to_csv("unsupervised_vs_spy.csv", index=False)
    print(f"\n✓ Saved unsupervised_vs_spy.csv with {len(out)} rows")
    print(f"  Date range: {out['date'].min()} to {out['date'].max()}")
    print(f"  Columns: {out.columns.tolist()}")
    print(f"\n  Preview:")
    print(out.tail())

except Exception as e:
    print(f"\n✗ Error: {e}")
    print("\nTo fix this:")
    print("1. Run algotrading_project_unsupervised.py in a notebook/script")
    print("2. After computing portfolio_cumulative_return, add this code:")
    print("""
    # Export to CSV
    out = portfolio_cumulative_return.reset_index()
    out.columns = ['date', 'strategy_eq', 'spy_eq']
    out.to_csv('unsupervised_vs_spy.csv', index=False)
    """)
    print("\nOr modify this script to load your actual portfolio_cumulative_return DataFrame.")

