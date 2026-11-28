
import streamlit as st
import requests
import os

# Configuration de la page
st.set_page_config(
    page_title="California Housing Predictor",
    page_icon="🏠",
    layout="wide"
)

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000/predict"
)

# Titre
st.title("🏠 California Housing Price Predictor")
st.markdown(
    "### Estimez le prix d'un logement en Californie grâce à l'intelligence artificielle."
)

st.info(
    "Renseignez les caractéristiques du logement pour obtenir une estimation de son prix."
)

# Formulaire
with st.form("housing_form"):

    st.subheader("📍 Localisation")

    col1, col2 = st.columns(2)

    with col1:
        longitude = st.number_input(
            "Longitude",
            value=-122.23,
            format="%.5f"
        )

    with col2:
        latitude = st.number_input(
            "Latitude",
            value=37.88,
            format="%.5f"
        )

    st.subheader("🏘️ Caractéristiques du logement")

    col3, col4, col5 = st.columns(3)

    with col3:
        housing_median_age = st.number_input(
            "Âge médian des logements",
            min_value=0.0,
            value=41.0
        )

        total_rooms = st.number_input(
            "Nombre total de pièces",
            min_value=1.0,
            value=880.0
        )

    with col4:
        total_bedrooms = st.number_input(
            "Nombre total de chambres",
            min_value=1.0,
            value=129.0
        )

        population = st.number_input(
            "Population du secteur",
            min_value=1.0,
            value=322.0
        )

    with col5:
        households = st.number_input(
            "Nombre de ménages",
            min_value=1.0,
            value=126.0
        )

        median_income = st.number_input(
            "Revenu médian",
            min_value=0.01,
            value=8.3252,
            format="%.4f"
        )

    st.subheader("🌊 Proximité de l'océan")

    ocean_proximity = st.selectbox(
        "Sélectionnez la proximité",
        [
            "<1H OCEAN",
            "INLAND",
            "NEAR OCEAN",
            "NEAR BAY",
            "ISLAND"
        ]
    )

    submitted = st.form_submit_button(
        "Estimer le prix du logement",
        use_container_width=True
    )

# Traitement de la prédiction
if submitted:

    data = {
        "longitude": longitude,
        "latitude": latitude,
        "housing_median_age": housing_median_age,
        "total_rooms": total_rooms,
        "total_bedrooms": total_bedrooms,
        "population": population,
        "households": households,
        "median_income": median_income,
        "ocean_proximity": ocean_proximity
    }

    try:
        with st.spinner("Calcul de la prédiction en cours..."):

            response = requests.post(
                API_URL,
                json=data,
                timeout=30
            )

        if response.status_code == 200:

            result = response.json()

            st.success("Prédiction réalisée avec succès !")

            st.subheader("💰 Résultat de l'estimation")

            st.metric(
                label="Prix estimé du logement",
                value=f"${result['predicted_price']:,.2f}"
            )

            st.caption(
                "Devise : USD — Estimation produite par le modèle MLP."
            )

        else:
            st.error(
                f"Erreur API : {response.status_code} - {response.text}"
            )

    except requests.exceptions.ConnectionError:
        st.error(
            "Impossible de contacter l'API. "
            "Vérifiez que le serveur FastAPI est démarré."
        )

    except requests.exceptions.RequestException as error:
        st.error(f"Erreur de communication : {error}")

# Pied de page
st.divider()
st.caption(
    "Projet universitaire - Analyse des données massives | "
    "Modèle de prédiction : Multi-Layer Perceptron (MLP)"
)
