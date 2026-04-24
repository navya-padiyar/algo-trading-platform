"""
Run LSTM pipeline with user-selected parameters.
This script:
1. Runs XGBoost with selected top_k
2. Runs LSTM with selected dates
3. Exports predictions for frontend

Enhanced with detailed logging for debugging.
"""

import argparse
import subprocess
import sys
import os
import pandas as pd
from datetime import datetime
import traceback

def print_section(title):
    """Print a formatted section header."""
    print(f"\n{'='*70}")
    print(f"  {title}")
    print(f"{'='*70}")

def print_step(step_num, description):
    """Print a step indicator."""
    print(f"\n[STEP {step_num}] {description}")
    print("-" * 70)

def print_success(message):
    """Print success message."""
    print(f"✓ {message}")

def print_error(message):
    """Print error message."""
    print(f"✗ ERROR: {message}")

def print_warning(message):
    """Print warning message."""
    print(f"⚠ WARNING: {message}")

def print_info(message):
    """Print info message."""
    print(f"ℹ {message}")

def check_file_exists(filepath, description):
    """Check if file exists and print status."""
    if os.path.exists(filepath):
        size = os.path.getsize(filepath)
        print_success(f"{description} found: {filepath} ({size:,} bytes)")
        return True
    else:
        print_error(f"{description} NOT found: {filepath}")
        return False

def run_xgboost(top_k=20):
    """Run XGBoost portfolio selection."""
    print_step(1, f"Running XGBoost Portfolio Selection (top_k={top_k})")
    
    # Check if script exists
    script_path = "xgboost_portfolio.py"
    if not os.path.exists(script_path):
        print_error(f"XGBoost script not found: {script_path}")
        print_info(f"Current directory: {os.getcwd()}")
        print_info(f"Files in directory: {os.listdir('.')}")
        return False
    
    print_success(f"Found XGBoost script: {script_path}")
    
    # Check Python executable
    python_exe = sys.executable
    print_info(f"Using Python: {python_exe}")
    
    # Build command
    cmd = [python_exe, script_path, "--top_k", str(top_k)]
    print_info(f"Command: {' '.join(cmd)}")
    
    try:
        print_info("Executing XGBoost script...")
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=600,  # 10 minutes timeout
            cwd=os.getcwd()
        )
        
        print_info(f"Return code: {result.returncode}")
        
        if result.stdout:
            print("\n--- XGBoost STDOUT ---")
            print(result.stdout)
            print("--- End STDOUT ---\n")
        
        if result.stderr:
            print("\n--- XGBoost STDERR ---")
            print(result.stderr)
            print("--- End STDERR ---\n")
        
        if result.returncode != 0:
            print_error(f"XGBoost script failed with return code {result.returncode}")
            if result.stderr:
                print_error(f"Error output: {result.stderr}")
            return False
        
        # Check for expected output files
        print_info("Checking for output files...")
        expected_files = [
            ("signals_for_tradingview.csv", "Signals CSV"),
            ("portfolio.csv", "Portfolio CSV (optional)"),
        ]
        
        all_found = True
        for filepath, desc in expected_files:
            if not check_file_exists(filepath, desc):
                all_found = False
        
        if all_found:
            print_success("XGBoost completed successfully!")
            return True
        else:
            print_warning("XGBoost completed but some expected files are missing")
            return True  # Still return True if script ran (files might be optional)
            
    except subprocess.TimeoutExpired:
        print_error("XGBoost script timed out (>10 minutes)")
        return False
    except Exception as e:
        print_error(f"Exception running XGBoost: {e}")
        print_error(f"Traceback: {traceback.format_exc()}")
        return False


def run_lstm_notebook(train_end_date, test_end_date, auto_execute=False):
    """
    Run LSTM predictions using the notebook.
    
    Args:
        train_end_date: Training end date
        test_end_date: Prediction end date
        auto_execute: If True, automatically execute notebook via nbconvert
    """
    print_step(2, f"Running LSTM Predictions")
    print_info(f"Training end date: {train_end_date}")
    print_info(f"Prediction end date: {test_end_date}")
    print_info(f"Auto-execute: {auto_execute}")
    
    notebook_path = "AlgoTrading_Project_lstm.ipynb"
    
    if auto_execute:
        print_info("Attempting to execute notebook automatically...")
        
        # Check if notebook exists
        if not os.path.exists(notebook_path):
            print_error(f"Notebook not found: {notebook_path}")
            print_info(f"Current directory: {os.getcwd()}")
            print_info(f"Looking for .ipynb files: {[f for f in os.listdir('.') if f.endswith('.ipynb')]}")
            return False
        
        print_success(f"Found notebook: {notebook_path}")
        
        # Check if nbconvert is available
        try:
            import nbconvert
            print_success("nbconvert is installed")
        except ImportError:
            print_error("nbconvert not installed")
            print_info("Install with: pip install nbconvert ipykernel")
            print_warning("Falling back to manual execution check...")
            auto_execute = False
        
        if auto_execute:
            try:
                python_exe = sys.executable
                cmd = [
                    python_exe, "-m", "jupyter", "nbconvert",
                    "--to", "notebook",
                    "--execute",
                    notebook_path,
                    "--inplace",
                    "--ExecutePreprocessor.timeout=1200"
                ]
                print_info(f"Command: {' '.join(cmd)}")
                print_info("Executing notebook (this may take several minutes)...")
                
                result = subprocess.run(
                    cmd,
                    capture_output=True,
                    text=True,
                    timeout=1800,  # 30 minutes max
                    cwd=os.getcwd()
                )
                
                print_info(f"Return code: {result.returncode}")
                
                if result.stdout:
                    print("\n--- Notebook Execution STDOUT ---")
                    # Print last 50 lines to avoid overwhelming output
                    lines = result.stdout.split('\n')
                    if len(lines) > 50:
                        print("... (showing last 50 lines) ...")
                        print('\n'.join(lines[-50:]))
                    else:
                        print(result.stdout)
                    print("--- End STDOUT ---\n")
                
                if result.stderr:
                    print("\n--- Notebook Execution STDERR ---")
                    lines = result.stderr.split('\n')
                    if len(lines) > 50:
                        print("... (showing last 50 lines) ...")
                        print('\n'.join(lines[-50:]))
                    else:
                        print(result.stderr)
                    print("--- End STDERR ---\n")
                
                if result.returncode == 0:
                    print_success("Notebook executed successfully!")
                else:
                    print_error(f"Notebook execution failed with return code {result.returncode}")
                    print_warning("You may need to run the notebook manually to see full error details")
                    
            except subprocess.TimeoutExpired:
                print_error("Notebook execution timed out (>30 minutes)")
                print_info("This is normal for large datasets. Run notebook manually or increase timeout.")
                return False
            except Exception as e:
                print_error(f"Exception executing notebook: {e}")
                print_error(f"Traceback: {traceback.format_exc()}")
                print_warning("Falling back to manual execution check...")
    
    # Check if CSV exists (either from auto-execute or manual run)
    print_info("Checking for LSTM predictions output...")
    csv_path = "lstm_preds.csv"
    
    if os.path.exists(csv_path):
        print_success(f"Found LSTM predictions: {csv_path}")
        # Check file size and content
        size = os.path.getsize(csv_path)
        print_info(f"File size: {size:,} bytes")
        
        if size > 0:
            try:
                df = pd.read_csv(csv_path, nrows=5)
                print_info(f"File structure looks good. Preview:")
                print(df.head())
                print_success("LSTM predictions file is valid!")
                return True
            except Exception as e:
                print_error(f"Error reading CSV: {e}")
                return False
        else:
            print_error("CSV file is empty")
            return False
    else:
        print_error(f"LSTM predictions not found: {csv_path}")
        print_info("Please run AlgoTrading_Project_lstm.ipynb with:")
        print_info(f"    train_end_date = pd.Timestamp('{train_end_date}')")
        print_info(f"    test_end_date = pd.Timestamp('{test_end_date}')")
        print_info("\nOr install nbconvert and use --auto-execute flag:")
        print_info("    pip install nbconvert ipykernel")
        print_info("    py run_lstm_pipeline.py --auto-execute")
        return False


def export_jsons():
    """Export all JSONs for frontend."""
    print_step(3, "Exporting JSONs for Frontend")
    
    script_path = "export_jsons.py"
    if not os.path.exists(script_path):
        print_error(f"Export script not found: {script_path}")
        return False
    
    print_success(f"Found export script: {script_path}")
    
    python_exe = sys.executable
    cmd = [python_exe, script_path]
    print_info(f"Command: {' '.join(cmd)}")
    
    try:
        print_info("Executing export script...")
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=60,  # 1 minute timeout
            cwd=os.getcwd()
        )
        
        print_info(f"Return code: {result.returncode}")
        
        if result.stdout:
            print("\n--- Export STDOUT ---")
            print(result.stdout)
            print("--- End STDOUT ---\n")
        
        if result.stderr:
            print("\n--- Export STDERR ---")
            print(result.stderr)
            print("--- End STDERR ---\n")
        
        if result.returncode != 0:
            print_error(f"Export script failed with return code {result.returncode}")
            return False
        
        # Check for exported JSON files
        print_info("Checking for exported JSON files...")
        public_dir = "public"
        if not os.path.exists(public_dir):
            print_warning(f"Public directory not found: {public_dir}")
            print_info("Creating public directory...")
            os.makedirs(public_dir, exist_ok=True)
        
        expected_jsons = [
            ("portfolio.json", "Portfolio JSON"),
            ("signals.json", "Signals JSON"),
            ("portfolio_vs_qqq.json", "Portfolio vs QQQ JSON"),
        ]
        
        optional_jsons = [
            ("lstm_preds.json", "LSTM Predictions JSON (optional)"),
            ("unsupervised_vs_spy.json", "Unsupervised vs SPY JSON (optional)"),
        ]
        
        all_found = True
        for filepath, desc in expected_jsons:
            full_path = os.path.join(public_dir, filepath)
            if not check_file_exists(full_path, desc):
                all_found = False
        
        for filepath, desc in optional_jsons:
            full_path = os.path.join(public_dir, filepath)
            check_file_exists(full_path, desc)
        
        if all_found:
            print_success("Export completed successfully!")
            return True
        else:
            print_error("Export completed but some required JSON files are missing")
            return False
            
    except subprocess.TimeoutExpired:
        print_error("Export script timed out")
        return False
    except Exception as e:
        print_error(f"Exception running export: {e}")
        print_error(f"Traceback: {traceback.format_exc()}")
        return False


def check_dependencies():
    """Check if required Python packages are installed."""
    print_info("Checking Python dependencies...")
    
    required_    packages = {
        'pandas': 'pandas',
        'numpy': 'numpy',
        'yfinance': 'yfinance',
        'xgboost': 'xgboost',
        'sklearn': 'scikit-learn',
        'tensorflow': 'tensorflow',
        'ta': 'ta',
    }
    
    missing = []
    tensorflow_issue = False
    
    for module_name, package_name in packages.items():
        if module_name == 'tensorflow':
            # Special handling for TensorFlow (may not work on Python 3.14)
            try:
                __import__(module_name)
                print_success(f"{package_name} is installed")
            except ImportError:
                # Try tensorflow-cpu
                try:
                    import tensorflow_cpu
                    print_success(f"{package_name} is installed (using tensorflow-cpu)")
                except ImportError:
                    print_error(f"{package_name} is NOT installed")
                    print_warning("TensorFlow may not support Python 3.14 yet")
                    print_info("Solutions:")
                    print_info("  1. Use Python 3.11 or 3.12")
                    print_info("  2. Try: pip install tensorflow-cpu")
                    print_info("  3. Skip LSTM: use --skip_lstm flag")
                    missing.append(package_name)
                    tensorflow_issue = True
        else:
            try:
                __import__(module_name)
                print_success(f"{package_name} is installed")
            except ImportError:
                print_error(f"{package_name} is NOT installed")
                missing.append(package_name)
    
    if missing:
        print_error(f"Missing packages: {', '.join(missing)}")
        
        if tensorflow_issue:
            print_warning("\nTensorFlow installation issue detected!")
            print_info("You can still run XGBoost pipeline without LSTM:")
            print_info("  py run_lstm_pipeline.py --top_k 20 --skip_lstm")
            print_info("\nTo fix TensorFlow:")
            print_info("  1. Use Python 3.11 or 3.12 (recommended)")
            print_info("  2. Or try: pip install tensorflow-cpu")
            print_info("  3. Or try: pip install tf-nightly")
        
        if not tensorflow_issue or len(missing) > 1:
            print_info("\nInstall missing packages:")
            print_info("  pip install " + " ".join(missing))
            print_info("Or install all: pip install -r requirements.txt")
        
        # Don't fail if only TensorFlow is missing (can skip LSTM)
        if tensorflow_issue and len(missing) == 1:
            print_warning("\nContinuing without TensorFlow (LSTM will be skipped)")
            return True  # Allow pipeline to continue
        
        return False
    
    print_success("All required packages are installed!")
    return True


def main():
    print_section("LSTM Pipeline Runner - Starting")
    print_info(f"Python version: {sys.version}")
    print_info(f"Working directory: {os.getcwd()}")
    print_info(f"Python executable: {sys.executable}")
    
    # Check dependencies first
    if not check_dependencies():
        print_error("Missing required dependencies. Please install them first.")
        return 1
    
    parser = argparse.ArgumentParser(description="Run LSTM pipeline with selected parameters")
    parser.add_argument("--top_k", type=int, default=20, help="Number of stocks in portfolio")
    parser.add_argument("--train_end", type=str, default="2024-12-31", help="Training end date (YYYY-MM-DD)")
    parser.add_argument("--test_end", type=str, default="2025-12-31", help="Prediction end date (YYYY-MM-DD)")
    parser.add_argument("--skip_xgboost", action="store_true", help="Skip XGBoost step")
    parser.add_argument("--skip_lstm", action="store_true", help="Skip LSTM step (assumes lstm_preds.csv exists)")
    parser.add_argument("--auto-execute", action="store_true", help="Automatically execute LSTM notebook (requires nbconvert)")
    
    args = parser.parse_args()
    
    print_info("Pipeline Configuration:")
    print_info(f"  top_k: {args.top_k}")
    print_info(f"  train_end: {args.train_end}")
    print_info(f"  test_end: {args.test_end}")
    print_info(f"  skip_xgboost: {args.skip_xgboost}")
    print_info(f"  skip_lstm: {args.skip_lstm}")
    print_info(f"  auto-execute: {args.auto_execute}")
    
    # Validate dates
    print_info("Validating date parameters...")
    try:
        train_end = pd.Timestamp(args.train_end)
        test_end = pd.Timestamp(args.test_end)
        print_success(f"Train end date parsed: {train_end}")
        print_success(f"Test end date parsed: {test_end}")
        
        if train_end >= test_end:
            print_error("train_end_date must be before test_end_date")
            print_error(f"  train_end: {train_end}")
            print_error(f"  test_end: {test_end}")
            return 1
        print_success("Date validation passed")
    except Exception as e:
        print_error(f"Invalid date format: {e}")
        print_error(f"  train_end: {args.train_end}")
        print_error(f"  test_end: {args.test_end}")
        print_error(f"Traceback: {traceback.format_exc()}")
        return 1
    
    # Check required files exist
    print_info("Checking required files...")
    required_files = [
        ("xgboost_portfolio.py", "XGBoost script"),
        ("compare_vs_nasdaq.py", "Comparison script"),
        ("export_jsons.py", "Export script"),
    ]
    
    all_files_exist = True
    for filepath, desc in required_files:
        if not check_file_exists(filepath, desc):
            all_files_exist = False
    
    if not all_files_exist:
        print_error("Some required files are missing. Cannot proceed.")
        return 1
    
    success = True
    step_failures = []
    
    # Step 1: XGBoost
    if not args.skip_xgboost:
        success = run_xgboost(args.top_k)
        if not success:
            step_failures.append("XGBoost")
            print_error("Pipeline failed at XGBoost step")
            return 1
    else:
        print_info("Skipping XGBoost step (--skip_xgboost flag)")
    
    # Step 2: Compare vs QQQ
    print_step(2, "Comparing Portfolio vs QQQ")
    script_path = "compare_vs_nasdaq.py"
    if os.path.exists(script_path):
        print_success(f"Found comparison script: {script_path}")
        python_exe = sys.executable
        cmd = [python_exe, script_path]
        print_info(f"Command: {' '.join(cmd)}")
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300, cwd=os.getcwd())
            print_info(f"Return code: {result.returncode}")
            
            if result.stdout:
                print("\n--- Comparison STDOUT ---")
                print(result.stdout)
                print("--- End STDOUT ---\n")
            
            if result.stderr:
                print("\n--- Comparison STDERR ---")
                print(result.stderr)
                print("--- End STDERR ---\n")
            
            if result.returncode == 0:
                check_file_exists("portfolio_vs_qqq.csv", "Portfolio vs QQQ CSV")
                print_success("Comparison completed")
            else:
                print_warning(f"Comparison script returned code {result.returncode}")
        except Exception as e:
            print_warning(f"Error running comparison: {e}")
    else:
        print_warning(f"Comparison script not found: {script_path}")
    
    # Step 3: Export initial JSONs
    success = export_jsons()
    if not success:
        step_failures.append("Initial Export")
        print_error("Pipeline failed at initial export step")
        return 1
    
    # Step 4: LSTM (user runs notebook separately or auto-execute)
    if not args.skip_lstm:
        success = run_lstm_notebook(args.train_end, args.test_end, auto_execute=args.auto_execute)
        if not success:
            step_failures.append("LSTM")
            if not args.auto_execute:
                print_warning("LSTM step failed. Run notebook manually or use --auto-execute flag.")
            else:
                print_error("LSTM step failed even with auto-execute")
                return 1
    else:
        print_info("Skipping LSTM step (--skip_lstm flag)")
    
    # Step 5: Final export
    print_step(4, "Final Export (Including LSTM)")
    success = export_jsons()
    if not success:
        step_failures.append("Final Export")
        print_error("Pipeline failed at final export step")
        return 1
    
    # Summary
    print_section("Pipeline Summary")
    
    if len(step_failures) == 0:
        print_success("Pipeline completed successfully!")
        print("\nNext steps:")
        print("  1. Start frontend: npm run dev")
        print("  2. View results at: http://localhost:3000/dashboard/trading")
        print("  3. Check Models page for LSTM controls")
        return 0
    else:
        print_error(f"Pipeline completed with {len(step_failures)} failure(s):")
        for step in step_failures:
            print_error(f"  - {step}")
        print("\nTroubleshooting:")
        print("  - Check error messages above for details")
        print("  - Verify all required files exist")
        print("  - Check Python dependencies are installed")
        print("  - Review script outputs for specific errors")
        return 1


if __name__ == "__main__":
    sys.exit(main())

