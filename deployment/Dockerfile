
FROM python:3.13-slim

# Répertoire de travail dans le conteneur
WORKDIR /app

# Copier les dépendances
COPY requirements.txt .

# Installer les dépendances Python
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code et les fichiers du projet
COPY . .

# Ports utilisés par FastAPI et Streamlit
EXPOSE 8000 8501

# Commande par défaut : démarrer l'API FastAPI
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
