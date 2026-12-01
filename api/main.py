
from pathlib import Path

import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException
from api.schemas import HousingInput, PredictionResponse
from src.data.ocean_classifier import predict_ocean_proximity


# =====================================================
# 1. CHEMINS DES FICHIERS
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"

MLP_PATH = MODEL_DIR / "mlp_model.joblib"
PREPROCESSOR_PATH = MODEL_DIR / "preprocessor.joblib"


# =====================================================
# 2. CHARGEMENT DU MODÈLE ET DU PRÉPROCESSEUR
# =====================================================

if not MLP_PATH.exists():
    raise FileNotFoundError(f"Modèle introuvable : {MLP_PATH}")

if not PREPROCESSOR_PATH.exists():
    raise FileNotFoundError(
        f"Préprocesseur introuvable : {PREPROCESSOR_PATH}"
    )

mlp_model = joblib.load(MLP_PATH)
preprocessor = joblib.load(PREPROCESSOR_PATH)


# =====================================================
# 3. CRÉATION DE L'APPLICATION FASTAPI
# =====================================================

app = FastAPI(
    title="California Housing Price API",
    description=(
        "API de prédiction des prix immobiliers "
        "en Californie utilisant un réseau de neurones MLP."
    ),
    version="1.0.0"
)


# =====================================================
# 4. ROUTE D'ACCUEIL
# =====================================================

@app.get("/")
def home():
    return {
        "message": "Bienvenue sur l'API California Housing Price",
        "model": "MLPRegressor",
        "documentation": "/docs"
    }


# =====================================================
# 5. ROUTE DE VÉRIFICATION
# =====================================================

@app.get("/health")
def health():
    return {
        "status": "OK",
        "model_loaded": True,
        "preprocessor_loaded": True
    }


# =====================================================
# 6. ROUTE DE PRÉDICTION
# =====================================================


@app.post(
    "/predict",
    response_model=PredictionResponse
)
def predict_price(housing: HousingInput):

    try:
        # Détermination automatique de ocean_proximity
        ocean_proximity = predict_ocean_proximity(
            housing.longitude,
            housing.latitude
        )

        # Récupération des huit variables numériques
        input_data = pd.DataFrame([
            housing.model_dump()
        ])

        # Ajout de la catégorie géographique
        input_data["ocean_proximity"] = ocean_proximity

        # Prétraitement
        processed_data = preprocessor.transform(input_data)

        # Prédiction MLP
        prediction = mlp_model.predict(processed_data)[0]

        return PredictionResponse(
            predicted_price=round(float(prediction), 2),
            currency="USD",
            message=(
                "Prédiction réalisée avec succès. "
                f"Catégorie géographique : {ocean_proximity}"
            )
        )

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Erreur lors de la prédiction : {str(error)}"
        )
