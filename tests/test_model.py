
import numpy as np
import joblib
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "mlp_model.joblib"
PREPROCESSOR_PATH = BASE_DIR / "models" / "preprocessor.joblib"


def test_model_file_exists():
    assert MODEL_PATH.exists()


def test_preprocessor_file_exists():
    assert PREPROCESSOR_PATH.exists()


def test_model_can_be_loaded():
    model = joblib.load(MODEL_PATH)
    assert model is not None


def test_model_produces_valid_prediction():
    model = joblib.load(MODEL_PATH)
    preprocessor = joblib.load(PREPROCESSOR_PATH)

    import pandas as pd

    sample = pd.DataFrame([{
        "longitude": -122.23,
        "latitude": 37.88,
        "housing_median_age": 41,
        "total_rooms": 880,
        "total_bedrooms": 129,
        "population": 322,
        "households": 126,
        "median_income": 8.3252,
        "ocean_proximity": "NEAR BAY"
    }])

    processed_data = preprocessor.transform(sample)
    prediction = model.predict(processed_data)

    assert len(prediction) == 1
    assert np.isfinite(prediction[0])
    assert prediction[0] > 0
