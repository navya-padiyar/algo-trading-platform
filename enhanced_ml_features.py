"""
Enhanced ML Features for AlgoTrading Project
Adds advanced ML capabilities:
1. Model performance metrics
2. Feature importance analysis
3. Prediction confidence scores
4. Ensemble predictions
5. Real-time model evaluation
"""

import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

def calculate_model_metrics(y_true, y_pred):
    """Calculate comprehensive model performance metrics"""
    from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
    
    mse = mean_squared_error(y_true, y_pred)
    rmse = np.sqrt(mse)
    mae = mean_absolute_error(y_true, y_pred)
    r2 = r2_score(y_true, y_pred)
    
    # Mean Absolute Percentage Error
    mape = np.mean(np.abs((y_true - y_pred) / y_true)) * 100
    
    # Directional accuracy (how often prediction direction matches actual)
    direction_accuracy = np.mean(np.sign(y_true[1:] - y_true[:-1]) == np.sign(y_pred[1:] - y_pred[:-1])) * 100
    
    return {
        'mse': mse,
        'rmse': rmse,
        'mae': mae,
        'r2': r2,
        'mape': mape,
        'direction_accuracy': direction_accuracy
    }

def calculate_prediction_confidence(predictions, historical_errors):
    """Calculate confidence scores based on historical prediction errors"""
    if len(historical_errors) == 0:
        return np.ones(len(predictions)) * 0.5  # Default medium confidence
    
    # Use inverse of normalized error as confidence
    mean_error = np.mean(np.abs(historical_errors))
    std_error = np.std(historical_errors)
    
    # Higher confidence when prediction is within historical error range
    confidences = []
    for pred in predictions:
        # Simplified: confidence based on how close prediction is to recent average
        # In practice, use more sophisticated methods
        confidence = max(0.1, min(0.95, 1 - (std_error / mean_error) if mean_error > 0 else 0.5))
        confidences.append(confidence)
    
    return np.array(confidences)

def get_feature_importance_xgboost(model, feature_names):
    """Extract feature importance from XGBoost model"""
    try:
        importances = model.feature_importances_
        feature_imp = pd.DataFrame({
            'feature': feature_names,
            'importance': importances
        }).sort_values('importance', ascending=False)
        return feature_imp
    except:
        return pd.DataFrame()

def ensemble_predictions(lstm_pred, xgb_prob, weights=(0.6, 0.4)):
    """Combine LSTM price predictions with XGBoost buy signals"""
    # Normalize XGBoost probability to price adjustment
    # Higher probability = positive price adjustment
    xgb_adjustment = (xgb_prob - 0.5) * 0.02  # Max 1% adjustment
    
    # Weighted ensemble
    ensemble_pred = lstm_pred * (1 + xgb_adjustment * weights[1])
    
    return ensemble_pred

def calculate_sharpe_ratio(returns, risk_free_rate=0.02):
    """Calculate Sharpe ratio from returns"""
    if len(returns) == 0 or np.std(returns) == 0:
        return 0
    
    excess_returns = returns - (risk_free_rate / 252)  # Daily risk-free rate
    sharpe = np.sqrt(252) * np.mean(excess_returns) / np.std(returns)
    return sharpe

def calculate_max_drawdown(equity_curve):
    """Calculate maximum drawdown from equity curve"""
    if len(equity_curve) == 0:
        return 0
    
    peak = equity_curve.expanding().max()
    drawdown = (equity_curve - peak) / peak
    max_dd = drawdown.min()
    return max_dd * 100  # Return as percentage

def generate_ml_report(predictions_df, actual_prices_df=None):
    """Generate comprehensive ML performance report"""
    report = {
        'timestamp': datetime.now().isoformat(),
        'total_predictions': len(predictions_df),
        'unique_tickers': predictions_df['ticker'].nunique() if 'ticker' in predictions_df.columns else 0,
    }
    
    if actual_prices_df is not None and len(actual_prices_df) > 0:
        # Merge predictions with actuals
        merged = pd.merge(
            predictions_df,
            actual_prices_df,
            on=['date', 'ticker'],
            how='inner',
            suffixes=('_pred', '_actual')
        )
        
        if len(merged) > 0:
            pred_col = 'prediction' if 'prediction' in merged.columns else 'predicted_price'
            actual_col = 'close' if 'close' in merged.columns else 'actual_price'
            
            if pred_col in merged.columns and actual_col in merged.columns:
                metrics = calculate_model_metrics(
                    merged[actual_col].values,
                    merged[pred_col].values
                )
                report['metrics'] = metrics
    
    return report

if __name__ == "__main__":
    print("Enhanced ML Features Module")
    print("=" * 60)
    print("This module provides:")
    print("  - Model performance metrics")
    print("  - Feature importance analysis")
    print("  - Prediction confidence scores")
    print("  - Ensemble predictions")
    print("  - Real-time model evaluation")
    print("=" * 60)

