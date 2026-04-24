"""
Quick script to check if all required dependencies are installed.
Run this before running the pipeline to identify missing packages.
"""

import sys
import io

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

def check_package(module_name, package_name=None):
    """Check if a package is installed."""
    if package_name is None:
        package_name = module_name
    
    try:
        __import__(module_name)
        print(f"[OK] {package_name}")
        return True
    except ImportError:
        print(f"[MISSING] {package_name}")
        return False

def main():
    print("=" * 70)
    print("Checking Python Dependencies")
    print("=" * 70)
    print(f"\nPython version: {sys.version}")
    print(f"Python executable: {sys.executable}\n")
    
    packages = {
        'pandas': 'pandas',
        'numpy': 'numpy',
        'yfinance': 'yfinance',
        'xgboost': 'xgboost',
        'sklearn': 'scikit-learn',
        'tensorflow': 'tensorflow (or tensorflow-cpu)',
        'ta': 'ta',
        'lxml': 'lxml',
        'bs4': 'beautifulsoup4',
        'requests': 'requests',
    }
    
    # Check TensorFlow with fallback
    optional_packages = {
        'tensorflow': 'tensorflow',
    }
    
    print("Required packages:")
    print("-" * 70)
    
    missing = []
    tensorflow_missing = False
    
    for module, package in packages.items():
        if module == 'tensorflow':
            # Special handling for TensorFlow
            try:
                __import__(module)
                print(f"[OK] {package}")
            except ImportError:
                # Try tensorflow-cpu as fallback
                try:
                    import tensorflow_cpu
                    print(f"[OK] {package} (using tensorflow-cpu)")
                except ImportError:
                    print(f"[MISSING] {package} - required for LSTM")
                    missing.append('tensorflow')
                    tensorflow_missing = True
        else:
            if not check_package(module, package):
                missing.append(package)
    
    print("\n" + "=" * 70)
    
    if missing:
        print(f"\n[ERROR] {len(missing)} package(s) missing:")
        for pkg in missing:
            print(f"  - {pkg}")
        
        if tensorflow_missing:
            print("\n[WARNING] TensorFlow Installation Issue:")
            print("  Python 3.14 may not be supported yet.")
            print("  Solutions:")
            print("    1. Use Python 3.11 or 3.12")
            print("    2. Try: pip install tensorflow-cpu")
            print("    3. Try: pip install tf-nightly")
            print("    4. Skip LSTM for now: py run_lstm_pipeline.py --skip_lstm")
        
        print("\nInstall missing packages:")
        if tensorflow_missing:
            print("  pip install " + " ".join([p for p in missing if p != 'tensorflow']))
            print("  pip install tensorflow-cpu  # or use Python 3.11/3.12")
        else:
            print(f"  pip install {' '.join(missing)}")
        print("\nOr install all at once:")
        print("  pip install -r requirements.txt")
        return 1
    else:
        print("\n[SUCCESS] All required packages are installed!")
        return 0

if __name__ == "__main__":
    sys.exit(main())

