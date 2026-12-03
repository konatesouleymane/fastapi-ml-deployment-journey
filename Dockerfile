# 1. Image de base : Python 3.12 dans une version allégée
FROM python:3.12-slim


# 2. Définir le répertoire de travail dans le conteneur
WORKDIR /app


# 3. Copier le fichier des dépendances dans /app
COPY requirements.txt .


# 4. Installer les dépendances Python
# --no-cache-dir évite de conserver le cache des installations
RUN pip install --no-cache-dir -r requirements.txt


# 5. Copier le reste du projet dans /app
# (code source, modèle ML, tests, etc.)
COPY . .


# 6. Commande exécutée au démarrage du conteneur
# Uvicorn lance l'application FastAPI sur le port 8000
# 0.0.0.0 permet les connexions depuis l'extérieur du conteneur
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
