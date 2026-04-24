"""
Export unsupervised strategy equity curve to CSV for frontend.

Run this AFTER running your unsupervised notebook/script.
This script expects portfolio_cumulative_return DataFrame to be available.

Usage:
1. Run your unsupervised notebook/script (algotrading_project_unsupervised.py)
2. In the same Python session or after saving portfolio_cumulative_return, run:
   python export_unsupervised_data.py

Or modify this script to load your saved portfolio_cumulative_return.
"""

import pandas as pd
import numpy as np

def export_unsupervised_csv():
    """
    Export unsupervised strategy vs SPY equity curve.
    
    This function expects portfolio_cumulative_return DataFrame with columns:
    - 'Strategy Return' (or 'strategy_eq')
    - 'SPY Buy&Hold' (or 'spy_eq')
    - Index should be dates (DatetimeIndex)
    """
    
    # Option 1: Load from pickle if you saved it
    try:
        if pd.io.common.file_exists("portfolio_cumulative_return.pkl"):
            portfolio_cumulative_return = pd.read_pickle("portfolio_cumulative_return.pkl")
            print("✓ Loaded portfolio_cumulative_return from pickle")
        elif pd.io.common.file_exists("portfolio_df.pkl"):
            # Recreate cumulative returns from portfolio_df
            portfolio_df = pd.read_pickle("portfolio_df.pkl")
            portfolio_cumulative_return = np.exp(np.log1p(portfolio_df).cumsum()) - 1
            print("✓ Recreated cumulative returns from portfolio_df")
        else:
            print("⚠ No saved data found. Please run your unsupervised notebook first.")
            print("\nTo export manually from your notebook, add this code at the end:")
            print("""
# After computing portfolio_cumulative_return, add:
out = portfolio_cumulative_return.reset_index()
if 'index' in out.columns:
    out = out.rename(columns={'index': 'date'})

# Rename columns to match frontend expectations
if 'Strategy Return' in out.columns:
    out = out.rename(columns={'Strategy Return': 'strategy_eq', 'SPY Buy&Hold': 'spy_eq'})
elif 'strategy_eq' not in out.columns:
    # Assume first column after date is strategy, second is SPY
    cols = [c for c in out.columns if c != 'date']
    if len(cols) >= 2:
        out = out.rename(columns={cols[0]: 'strategy_eq', cols[1]: 'spy_eq'})

# Ensure date column exists
if 'date' not in out.columns:
    out.insert(0, 'date', out.index)

# Select only needed columns
out = out[['date', 'strategy_eq', 'spy_eq']].copy()
out.to_csv('unsupervised_vs_spy.csv', index=False)
print(f"✓ Exported {len(out)} rows to unsupervised_vs_spy.csv")
            """)
            return
    except Exception as e:
        print(f"⚠ Error loading data: {e}")
        print("Please run your unsupervised notebook and export manually (see instructions above)")
        return
    
    # Convert to export format
    out = portfolio_cumulative_return.reset_index()
    
    # Handle date column
    if 'index' in out.columns:
        out = out.rename(columns={'index': 'date'})
    elif isinstance(portfolio_cumulative_return.index, pd.DatetimeIndex):
        out.insert(0, 'date', portfolio_cumulative_return.index)
    else:
        out.insert(0, 'date', pd.date_range(start='2015-01-01', periods=len(out)))
    
    # Rename columns to match frontend expectations
    if 'Strategy Return' in out.columns:
        out = out.rename(columns={'Strategy Return': 'strategy_eq', 'SPY Buy&Hold': 'spy_eq'})
    elif 'strategy_eq' not in out.columns:
        # Try to infer column names
        cols = [c for c in out.columns if c != 'date']
        if len(cols) >= 2:
            out = out.rename(columns={cols[0]: 'strategy_eq', cols[1]: 'spy_eq'})
        else:
            print(f"⚠ Unexpected columns: {out.columns.tolist()}")
            print("Expected columns: date, strategy_eq (or 'Strategy Return'), spy_eq (or 'SPY Buy&Hold')")
            return
    
    # Select only needed columns
    if 'date' in out.columns and 'strategy_eq' in out.columns and 'spy_eq' in out.columns:
        out = out[['date', 'strategy_eq', 'spy_eq']].copy()
    else:
        print(f"⚠ Missing required columns. Found: {out.columns.tolist()}")
        return
    
    # Save to CSV
    out.to_csv("unsupervised_vs_spy.csv", index=False)
    print(f"\n✓ Saved unsupervised_vs_spy.csv")
    print(f"  Rows: {len(out)}")
    print(f"  Date range: {out['date'].min()} to {out['date'].max()}")
    print(f"  Preview:")
    print(out.tail())


if __name__ == "__main__":
    export_unsupervised_csv()

