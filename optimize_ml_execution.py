"""
Optimized ML Execution Script
Runs XGBoost and LSTM with caching to speed up execution
"""
import argparse
import sys
import os
from datetime import datetime

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from backend.services.ml_optimizer import MLOptimizer, optimize_xgboost_execution, optimize_lstm_execution


def main():
    parser = argparse.ArgumentParser(description='Optimized ML Pipeline Execution')
    parser.add_argument('--top_k', type=int, default=20, help='Number of top stocks')
    parser.add_argument('--train_end', type=str, default='2024-12-31', help='Training end date (YYYY-MM-DD)')
    parser.add_argument('--test_end', type=str, default='2025-12-31', help='Test end date (YYYY-MM-DD)')
    parser.add_argument('--skip_xgboost', action='store_true', help='Skip XGBoost execution')
    parser.add_argument('--skip_lstm', action='store_true', help='Skip LSTM execution')
    parser.add_argument('--clear_cache', action='store_true', help='Clear cache before running')
    parser.add_argument('--use_cache', action='store_true', default=True, help='Use cache if available')
    
    args = parser.parse_args()
    
    print("=" * 70)
    print("  Optimized ML Pipeline Execution")
    print("=" * 70)
    print(f"Top K: {args.top_k}")
    print(f"Train End: {args.train_end}")
    print(f"Test End: {args.test_end}")
    print(f"Use Cache: {args.use_cache}")
    print()
    
    # Clear cache if requested
    if args.clear_cache:
        print("Clearing cache...")
        MLOptimizer.clear_cache()
        print("Cache cleared.\n")
    
    results = {}
    
    # Run XGBoost
    if not args.skip_xgboost:
        print("[STEP 1] Running XGBoost Portfolio Selection...")
        print("-" * 70)
        try:
            xgboost_result = optimize_xgboost_execution(args.top_k)
            results['xgboost'] = xgboost_result
            print("✓ XGBoost completed\n")
        except Exception as e:
            print(f"✗ XGBoost failed: {e}\n")
            results['xgboost'] = {'error': str(e)}
    else:
        print("[STEP 1] Skipping XGBoost (--skip_xgboost)\n")
    
    # Run LSTM
    if not args.skip_lstm:
        print("[STEP 2] Running LSTM Predictions...")
        print("-" * 70)
        try:
            lstm_result = optimize_lstm_execution(
                args.top_k,
                args.train_end,
                args.test_end,
                args.use_cache
            )
            results['lstm'] = lstm_result
            print("✓ LSTM completed\n")
        except Exception as e:
            print(f"✗ LSTM failed: {e}\n")
            results['lstm'] = {'error': str(e)}
    else:
        print("[STEP 2] Skipping LSTM (--skip_lstm)\n")
    
    print("=" * 70)
    print("  Execution Complete")
    print("=" * 70)
    print(f"Results: {results}")
    
    return results


if __name__ == "__main__":
    main()

