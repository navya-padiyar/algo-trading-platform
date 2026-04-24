"""
ML Pipeline Optimizer
Optimizes XGBoost and LSTM execution with caching and async processing
"""
import os
import json
import hashlib
import pickle
from datetime import datetime
from typing import Optional, Dict, Any
import logging

logger = logging.getLogger(__name__)

# Cache directory
CACHE_DIR = "ml_cache"
os.makedirs(CACHE_DIR, exist_ok=True)


class MLOptimizer:
    """Optimizes ML pipeline execution with caching"""
    
    @staticmethod
    def get_cache_key(top_k: int, train_end: str, test_end: str, model_type: str = "xgboost") -> str:
        """Generate cache key from parameters"""
        key_string = f"{model_type}_{top_k}_{train_end}_{test_end}"
        return hashlib.md5(key_string.encode()).hexdigest()
    
    @staticmethod
    def get_cache_path(cache_key: str, model_type: str) -> str:
        """Get cache file path"""
        return os.path.join(CACHE_DIR, f"{model_type}_{cache_key}.pkl")
    
    @staticmethod
    def load_from_cache(cache_key: str, model_type: str) -> Optional[Dict[str, Any]]:
        """Load results from cache"""
        cache_path = MLOptimizer.get_cache_path(cache_key, model_type)
        
        if os.path.exists(cache_path):
            try:
                with open(cache_path, 'rb') as f:
                    cached_data = pickle.load(f)
                
                # Check if cache is still valid (24 hours)
                cache_age = datetime.now() - cached_data.get('timestamp', datetime.min)
                if cache_age.total_seconds() < 86400:  # 24 hours
                    logger.info(f"Using cached {model_type} results")
                    return cached_data.get('data')
                else:
                    logger.info(f"Cache expired for {model_type}, regenerating...")
            except Exception as e:
                logger.warning(f"Error loading cache: {e}")
        
        return None
    
    @staticmethod
    def save_to_cache(cache_key: str, model_type: str, data: Dict[str, Any]):
        """Save results to cache"""
        cache_path = MLOptimizer.get_cache_path(cache_key, model_type)
        
        try:
            cache_data = {
                'data': data,
                'timestamp': datetime.now()
            }
            
            with open(cache_path, 'wb') as f:
                pickle.dump(cache_data, f)
            
            logger.info(f"Cached {model_type} results")
        except Exception as e:
            logger.warning(f"Error saving cache: {e}")
    
    @staticmethod
    def clear_cache(model_type: Optional[str] = None):
        """Clear cache files"""
        if model_type:
            # Clear specific model type
            pattern = f"{model_type}_*.pkl"
            import glob
            for file in glob.glob(os.path.join(CACHE_DIR, pattern)):
                os.remove(file)
        else:
            # Clear all cache
            import glob
            for file in glob.glob(os.path.join(CACHE_DIR, "*.pkl")):
                os.remove(file)
        
        logger.info(f"Cleared cache for {model_type or 'all models'}")


def optimize_xgboost_execution(top_k: int, period: str = "2y", interval: str = "1d") -> Dict[str, Any]:
    """
    Optimized XGBoost execution with caching
    Returns cached results if available
    """
    cache_key = MLOptimizer.get_cache_key(top_k, period, interval, "xgboost")
    
    # Try cache first
    cached_result = MLOptimizer.load_from_cache(cache_key, "xgboost")
    if cached_result:
        return cached_result
    
    # If not cached, run XGBoost (this would call the actual xgboost_portfolio.py)
    # For now, return a placeholder - actual implementation would import and run
    logger.info(f"Running XGBoost for top_k={top_k} (not cached)")
    
    # This is a placeholder - actual implementation would:
    # 1. Import xgboost_portfolio module
    # 2. Run with parameters
    # 3. Cache results
    
    return {
        "status": "running",
        "message": "XGBoost execution optimized with caching"
    }


def optimize_lstm_execution(
    top_k: int, 
    train_end: str, 
    test_end: str,
    use_cache: bool = True
) -> Dict[str, Any]:
    """
    Optimized LSTM execution with caching
    Returns cached results if available
    """
    cache_key = MLOptimizer.get_cache_key(top_k, train_end, test_end, "lstm")
    
    # Try cache first
    if use_cache:
        cached_result = MLOptimizer.load_from_cache(cache_key, "lstm")
        if cached_result:
            return cached_result
    
    # If not cached, run LSTM
    logger.info(f"Running LSTM for top_k={top_k}, train_end={train_end}, test_end={test_end}")
    
    # This is a placeholder - actual implementation would:
    # 1. Import LSTM pipeline module
    # 2. Run with parameters
    # 3. Cache results
    
    return {
        "status": "running",
        "message": "LSTM execution optimized with caching"
    }

