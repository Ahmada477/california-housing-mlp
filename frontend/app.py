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

# ------------------------------------------------------------------
# Style (CSS uniquement, aucune incidence sur la logique)
# ------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

    :root {
        --primary: #4f46e5;
        --primary-2: #7c3aed;
        --accent: #06b6d4;
        --ink: #1e293b;
        --muted: #64748b;
        --card: #ffffff;
        --border: #e2e8f0;
    }

    html, body, [class*="css"], .stApp {
        font-family: 'Poppins', sans-serif;
    }

    /* Fond de l'application */
    .stApp {
        background:
            radial-gradient(circle at 10% 0%, #e0e7ff 0%, transparent 40%),
            radial-gradient(circle at 90% 10%, #cffafe 0%, transparent 35%),
            linear-gradient(180deg, #f8fafc 0%, #eef2ff 100%);
        color: var(--ink);
    }

    /* Masquer les éléments par défaut de Streamlit */
    #MainMenu, footer, header[data-testid="stHeader"] {
        visibility: hidden;
        height: 0;
    }

    .block-container {
        max-width: 1100px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* Bandeau d'en-tête */
    .hero {
        background: linear-gradient(135deg, var(--primary) 0%, var(--primary-2) 55%, var(--accent) 100%);
        border-radius: 24px;
        padding: 2.6rem 2.4rem;
        color: #ffffff;
        box-shadow: 0 20px 45px -15px rgba(79, 70, 229, 0.55);
        position: relative;
        overflow: hidden;
        margin-bottom: 1.6rem;
    }
    .hero::before, .hero::after {
        content: "";
        position: absolute;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.12);
    }
    .hero::before { width: 260px; height: 260px; top: -90px; right: -60px; }
    .hero::after  { width: 160px; height: 160px; bottom: -70px; right: 180px; }
    .hero h1 {
        color: #ffffff !important;
        font-size: 2.3rem;
        font-weight: 800;
        margin: 0 0 0.4rem 0;
        padding: 0;
        letter-spacing: -0.5px;
    }
    .hero p {
        color: rgba(255, 255, 255, 0.92);
        font-size: 1.05rem;
        margin: 0;
        max-width: 640px;
    }
    .hero .badge {
        display: inline-block;
        background: rgba(255, 255, 255, 0.18);
        border: 1px solid rgba(255, 255, 255, 0.35);
        padding: 0.25rem 0.85rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 600;
        margin-bottom: 0.9rem;
        backdrop-filter: blur(6px);
    }

    /* Carte du formulaire */
    [data-testid="stForm"] {
        background: var(--card);
        border: 1px solid var(--border);
        border-radius: 22px;
        padding: 2rem 2rem 1.6rem 2rem;
        box-shadow: 0 12px 35px -18px rgba(30, 41, 59, 0.25);
    }

    /* Sous-titres */
    h2, h3, [data-testid="stHeading"] h3 {
        color: var(--ink) !important;
        font-weight: 700 !important;
    }
    [data-testid="stForm"] h3 {
        font-size: 1.15rem !important;
        padding: 0.4rem 0 0.6rem 0.8rem;
        border-left: 5px solid var(--primary);
        margin-top: 0.6rem;
        margin-bottom: 0.6rem;
    }

    /* Libellés des champs */
    [data-testid="stWidgetLabel"] p {
        color: var(--muted) !important;
        font-weight: 600;
        font-size: 0.85rem;
    }

    /* Champs numériques */
    [data-testid="stNumberInput"] input {
        background: #f8fafc;
        border-radius: 12px;
        color: var(--ink);
        font-weight: 500;
    }
    [data-testid="stNumberInput"] div[data-baseweb="input"] {
        border-radius: 12px;
        border: 1.5px solid var(--border);
        background: #f8fafc;
        transition: all 0.2s ease;
    }
    [data-testid="stNumberInput"] div[data-baseweb="input"]:focus-within {
        border-color: var(--primary);
        box-shadow: 0 0 0 4px rgba(79, 70, 229, 0.15);
        background: #ffffff;
    }
    [data-testid="stNumberInput"] button {
        background: transparent;
        color: var(--primary);
    }

    /* Bouton principal */
    .stFormSubmitButton button,
    [data-testid="stFormSubmitButton"] button {
        background: linear-gradient(135deg, var(--primary), var(--primary-2));
        color: #ffffff;
        border: none;
        border-radius: 14px;
        padding: 0.85rem 1.2rem;
        font-size: 1.05rem;
        font-weight: 700;
        letter-spacing: 0.3px;
        box-shadow: 0 12px 25px -10px rgba(79, 70, 229, 0.7);
        transition: all 0.25s ease;
    }
    .stFormSubmitButton button:hover,
    [data-testid="stFormSubmitButton"] button:hover {
        transform: translateY(-2px);
        box-shadow: 0 18px 30px -10px rgba(124, 58, 237, 0.75);
        color: #ffffff;
        border: none;
    }
    .stFormSubmitButton button:active,
    [data-testid="stFormSubmitButton"] button:active {
        transform: translateY(0);
    }

    /* Carte métrique (résultat) */
    [data-testid="stMetric"] {
        background: linear-gradient(135deg, #ffffff 0%, #eef2ff 100%);
        border: 1px solid #c7d2fe;
        border-radius: 22px;
        padding: 1.6rem 1.8rem;
        box-shadow: 0 16px 35px -18px rgba(79, 70, 229, 0.5);
        text-align: center;
    }
    [data-testid="stMetricLabel"] {
        justify-content: center;
    }
    [data-testid="stMetricLabel"] p {
        color: var(--muted) !important;
        font-weight: 600;
        font-size: 1rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    [data-testid="stMetricValue"] {
        justify-content: center;
    }
    [data-testid="stMetricValue"] div {
        background: linear-gradient(135deg, var(--primary), var(--primary-2), var(--accent));
        -webkit-background-clip: text;
        background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 3rem;
    }

    /* Alertes (info / succès / erreur) */
    [data-testid="stAlert"] {
        border-radius: 16px;
        border: none;
        box-shadow: 0 8px 20px -14px rgba(30, 41, 59, 0.4);
    }

    /* Légendes */
    [data-testid="stCaptionContainer"] {
        color: var(--muted);
        text-align: center;
    }

    /* Séparateur et pied de page */
    hr {
        margin: 2.2rem 0 1rem 0;
        border-color: var(--border);
    }
    .app-footer {
        text-align: center;
        color: var(--muted);
        font-size: 0.85rem;
        padding-bottom: 1rem;
    }
    .app-footer b { color: var(--primary); }
    </style>
    """,
    unsafe_allow_html=True
)

# Titre
st.markdown(
    """
    <div class="hero">
        <span class="badge">✨ Propulsé par un modèle MLP</span>
        <h1>🏠 California Housing Price Predictor</h1>
        <p>Estimez le prix d'un logement en Californie grâce à l'intelligence artificielle.</p>
    </div>
    """,
    unsafe_allow_html=True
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

            st.info(result["message"])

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
st.markdown(
    '<div class="app-footer">Fait avec ❤️ en <b>Streamlit</b> · California Housing Predictor</div>',
    unsafe_allow_html=True
)