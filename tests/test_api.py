
from fastapi.testclient import TestClient

from api.main import app


client = TestClient(app)


def test_home_endpoint():
    """Vérifie la route d'accueil."""
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["model"] == "MLPRegressor"


def test_health_endpoint():
    """Vérifie que l'API et les modèles sont disponibles."""
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "OK"
    assert data["model_loaded"] is True
    assert data["preprocessor_loaded"] is True


def test_predict_endpoint():
    """Vérifie qu'une prédiction est correctement retournée."""
    payload = {
        "longitude": -122.23,
        "latitude": 37.88,
        "housing_median_age": 41,
        "total_rooms": 880,
        "total_bedrooms": 129,
        "population": 322,
        "households": 126,
        "median_income": 8.3252,
        "ocean_proximity": "NEAR BAY"
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200

    data = response.json()

    assert "predicted_price" in data
    assert data["currency"] == "USD"
    assert data["predicted_price"] > 0
    assert data["message"] == "Prédiction réalisée avec succès."


def test_predict_rejects_invalid_data():
    """Vérifie que l'API rejette les données invalides."""
    payload = {
        "longitude": -122.23,
        "latitude": 37.88,
        "housing_median_age": 41,
        "total_rooms": -10,
        "total_bedrooms": 129,
        "population": 322,
        "households": 126,
        "median_income": 8.3252,
        "ocean_proximity": "NEAR BAY"
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422
