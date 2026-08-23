from pathlib import Path

import joblib
import pandas as pd

from app.cache.redis_cache import get_cached, set_cached


MODEL_PATH = Path(__file__).resolve().parent.parent / "model.joblib"

model = joblib.load(MODEL_PATH)


def predict(features: dict):
    # Create a unique cache key from input features
    cache_key = str(sorted(features.items()))

    # Check Redis cache
    cached_result = get_cached(cache_key)

    if cached_result is not None:
        return {
            "predicted_price": float(cached_result)
        }, True

    # Convert dictionary to DataFrame
    input_data = pd.DataFrame([features])

    # Make prediction
    value = float(model.predict(input_data)[0])

    # Store result in Redis
    set_cached(cache_key, value)

    return {
        "predicted_price": value
    }, False