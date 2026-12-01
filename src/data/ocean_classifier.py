
from pathlib import Path

import joblib
import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


BASE_DIR = Path(__file__).resolve().parents[2]
DATA_PATH = BASE_DIR / "data" / "raw" / "housing.csv"
MODEL_PATH = BASE_DIR / "models" / "ocean_classifier.joblib"


def train_ocean_classifier():
    df = pd.read_csv(DATA_PATH)

    X = df[["longitude", "latitude"]]
    y = df["ocean_proximity"]

    model = make_pipeline(
        StandardScaler(),
        KNeighborsClassifier(n_neighbors=5, weights="distance")
    )

    model.fit(X, y)

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    return model


def load_ocean_classifier():
    if not MODEL_PATH.exists():
        return train_ocean_classifier()

    return joblib.load(MODEL_PATH)


def predict_ocean_proximity(longitude, latitude):
    model = load_ocean_classifier()

    coordinates = pd.DataFrame([{
        "longitude": longitude,
        "latitude": latitude
    }])

    category = model.predict(coordinates)[0]

    probabilities = model.predict_proba(coordinates)[0]
    confidence = max(probabilities)

    if confidence < 0.70:
        raise ValueError(
            "La catégorie géographique est incertaine."
        )

    return category
