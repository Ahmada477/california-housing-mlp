
import numpy as np
import pandas as pd

from src.data.preprocessing import create_preprocessor


def create_sample_data():
    """Crée un petit jeu de données pour tester le prétraitement."""
    return pd.DataFrame({
        "longitude": [-122.23, -121.80, -118.25, -117.20, -119.50],
        "latitude": [37.88, 37.50, 34.05, 33.80, 36.60],
        "housing_median_age": [41, 21, 52, 36, 18],
        "total_rooms": [880, 7099, 1467, 1274, 3000],
        "total_bedrooms": [129, np.nan, 190, 235, 500],
        "population": [322, 2401, 496, 558, 1200],
        "households": [126, 1138, 177, 219, 450],
        "median_income": [8.3252, 6.9841, 3.5214, 2.6104, 4.2500],
        "ocean_proximity": [
            "NEAR BAY",
            "NEAR BAY",
            "INLAND",
            "<1H OCEAN",
            "NEAR OCEAN"
        ]
    })


def test_preprocessor_can_be_created():
    """Vérifie que la fonction construit un préprocesseur."""
    preprocessor = create_preprocessor()

    assert preprocessor is not None


def test_preprocessor_fits_and_transforms_data():
    """Vérifie que le préprocesseur apprend et transforme les données."""
    data = create_sample_data()
    preprocessor = create_preprocessor()

    transformed_data = preprocessor.fit_transform(data)

    assert transformed_data.shape == (5, 12)


def test_preprocessor_handles_missing_values():
    """Vérifie que les valeurs manquantes sont correctement imputées."""
    data = create_sample_data()
    preprocessor = create_preprocessor()

    transformed_data = preprocessor.fit_transform(data)

    assert not np.isnan(transformed_data).any()


def test_preprocessor_handles_unknown_categories():
    """Vérifie qu'une nouvelle catégorie ne provoque pas d'erreur."""
    training_data = create_sample_data()
    preprocessor = create_preprocessor()

    preprocessor.fit(training_data)

    new_data = training_data.iloc[[0]].copy()
    new_data.loc[:, "ocean_proximity"] = "UNKNOWN_CATEGORY"

    transformed_data = preprocessor.transform(new_data)

    assert transformed_data.shape[0] == 1
    assert not np.isnan(transformed_data).any()
