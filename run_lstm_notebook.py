"""
Execute all cells in AlgoTrading_Project_lstm.ipynb programmatically.

This script runs the entire notebook and saves the output.
"""

import json
import sys
from pathlib import Path

def execute_notebook(notebook_path):
    """
    Execute all cells in a Jupyter notebook.
    
    Requires: pip install nbconvert ipykernel
    """
    print("Checking for required packages...")
    
    # Check nbconvert
    try:
        from nbconvert.preprocessors import ExecutePreprocessor
        import nbformat
        print("[OK] nbconvert is installed")
    except ImportError:
        print("[ERROR] Missing nbconvert. Install with:")
        print("  pip install nbconvert ipykernel")
        return False
    
    # Check TensorFlow (optional but recommended)
    try:
        import tensorflow as tf
        print(f"[OK] TensorFlow {tf.__version__} is installed")
    except ImportError:
        print("[WARNING] TensorFlow not found. LSTM cells may fail.")
        print("  Try: pip install tensorflow-cpu")
        print("  Or use Python 3.11/3.12")
        response = input("Continue anyway? (y/n): ")
        if response.lower() != 'y':
            return False
    
    notebook_path = Path(notebook_path)
    
    if not notebook_path.exists():
        print(f"[ERROR] Notebook not found: {notebook_path}")
        import os
        print(f"Current directory: {os.getcwd()}")
        return False
    
    print(f"[INFO] Loading notebook: {notebook_path}")
    
    # Read notebook
    try:
        with open(notebook_path, 'r', encoding='utf-8') as f:
            nb = nbformat.read(f, as_version=4)
        print(f"[OK] Notebook loaded ({len(nb.cells)} cells)")
    except Exception as e:
        print(f"[ERROR] Failed to read notebook: {e}")
        return False
    
    # Execute all cells
    print("\n[INFO] Executing all cells...")
    print("This may take several minutes. Please wait...")
    print("-" * 70)
    
    ep = ExecutePreprocessor(timeout=3600, kernel_name='python3')  # 1 hour timeout
    
    try:
        ep.preprocess(nb, {'metadata': {'path': notebook_path.parent}})
        print("-" * 70)
        print("[SUCCESS] All cells executed successfully!")
        
        # Check for output file
        import os
        csv_path = notebook_path.parent / "lstm_preds.csv"
        if csv_path.exists():
            try:
                import pandas as pd
                df = pd.read_csv(csv_path)
                print(f"[OK] Found lstm_preds.csv with {len(df)} predictions")
            except:
                print(f"[OK] Found lstm_preds.csv")
        else:
            print("[WARNING] lstm_preds.csv not found. Check notebook for errors.")
        
        # Save executed notebook (optional)
        output_path = notebook_path.parent / f"{notebook_path.stem}_executed.ipynb"
        with open(output_path, 'w', encoding='utf-8') as f:
            nbformat.write(nb, f)
        print(f"[OK] Saved executed notebook: {output_path}")
        
        return True
    except Exception as e:
        print("-" * 70)
        print(f"[ERROR] Error executing notebook: {e}")
        print("\nTroubleshooting:")
        print("  1. Check if TensorFlow is installed: pip install tensorflow-cpu")
        print("  2. Check if portfolio.json exists: py xgboost_portfolio.py --top_k 20")
        print("  3. Run notebook manually in Jupyter to see full error")
        return False


if __name__ == "__main__":
    notebook = "AlgoTrading_Project_lstm.ipynb"
    
    if len(sys.argv) > 1:
        notebook = sys.argv[1]
    
    success = execute_notebook(notebook)
    sys.exit(0 if success else 1)


