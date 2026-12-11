# FastAPI ML Deployment Journey

Un parcours pratique pour apprendre à déployer des modèles de Machine Learning avec FastAPI, du prototype local jusqu'à une API en ligne et authentifiée, exécutée dans Docker sur un serveur auto-hébergé.

**API en ligne :** https://crop-yield-api.souleyman.dev ([documentation Swagger](https://crop-yield-api.souleyman.dev/docs))

## Objectif

Apprendre à intégrer, servir, tester, conteneuriser, sécuriser et déployer des modèles de Machine Learning via des API REST avec FastAPI.

## Objectifs d'apprentissage

- Comprendre comment les modèles de ML entraînés sont stockés et chargés.
- Intégrer un modèle de Machine Learning pré-entraîné dans FastAPI.
- Construire des endpoints de prédiction.
- Valider les données d'entrée avec Pydantic.
- Gérer les erreurs d'API et mettre en place des logs.
- Écrire des tests automatisés pour l'API avec Pytest.
- Conteneuriser des applications avec Docker et Docker Compose.
- Protéger un endpoint avec une clé API.
- Exposer un service auto-hébergé sur Internet de façon sécurisée avec Cloudflare Tunnel.

## Technologies

- Python
- FastAPI
- Scikit-learn
- XGBoost
- Pandas
- NumPy
- Joblib
- Pydantic
- Pytest
- Docker & Docker Compose
- Cloudflare Tunnel
- Debian (serveur auto-hébergé)
- Git & GitHub

## Structure du projet

```text
fastapi-ml-deployment-journey/
├── models/
│   └── crop_yield_model.pkl
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── model.py
│   └── schemas.py
├── tests/
│   └── test_main.py
├── .dockerignore
├── .env.example
├── .gitignore
├── Dockerfile
├── compose.yaml
├── requirements.txt
└── README.md
```

## Fonctionnalités

- API REST construite avec FastAPI.
- Prédiction du rendement agricole avec un modèle XGBoost pré-entraîné.
- Validation des entrées avec Pydantic.
- Gestion des erreurs avec des codes de statut HTTP.
- Logs applicatifs.
- Authentification par clé API sur l'endpoint de prédiction (header `X-API-Key`).
- Application conteneurisée avec redémarrage automatique.
- Accès public en HTTPS via un Cloudflare Tunnel, sans port ouvert sur la box.
- Tests automatisés de l'API avec Pytest.

## Référence de l'API

URL de base : `https://crop-yield-api.souleyman.dev`

| Méthode | Route | Auth | Description |
|---|---|---|---|
| GET | `/` | Non | Statut de l'API |
| POST | `/predict` | Clé API | Prédiction du rendement agricole (hg/ha) |
| GET | `/docs` | Non | Swagger UI |
| GET | `/redoc` | Non | Documentation ReDoc |

### `POST /predict`

Header requis : `X-API-Key: <votre clé>`

Corps de la requête :

| Champ | Exemple |
|---|---|
| `country` | `"India"` |
| `crop` | `"Wheat"` |
| `year` | `2010` |
| `rainfall_mm` | `1083` |
| `avg_temp_c` | `25.5` |
| `pesticides_tonnes` | `5000` |

Exemple :

```bash
curl -X POST https://crop-yield-api.souleyman.dev/predict \
  -H "X-API-Key: <VOTRE_CLE>" \
  -H "Content-Type: application/json" \
  -d '{"country":"India","crop":"Wheat","year":2010,"rainfall_mm":1083,"avg_temp_c":25.5,"pesticides_tonnes":5000}'
```

Réponse :

```json
{ "prediction": 0.0, "unit": "hg/ha" }
```

Codes de statut :

| Code | Signification |
|---|---|
| 200 | Prédiction renvoyée |
| 401 | Clé API absente ou invalide |
| 422 | Champs invalides ou manquants dans le corps de la requête |
| 500 | Échec de la prédiction (détails dans les logs du serveur) |

## Authentification

`/predict` exige une clé API envoyée dans le header `X-API-Key`. La clé est lue depuis la variable d'environnement `API_KEY`. Si la variable n'est pas définie, toutes les requêtes vers `/predict` sont refusées : l'API ne peut donc jamais être ouverte par erreur. La comparaison utilise `secrets.compare_digest`.

Ne commitez jamais une vraie clé. Copiez `.env.example` vers `.env` et renseignez votre propre valeur (`.env` est ignoré par Git et exclu de l'image Docker) :

```bash
echo "API_KEY=$(openssl rand -hex 32)" > .env
chmod 600 .env
```

## Lancer en local

### Option A : Python

```bash
git clone https://github.com/konatesouleymane/fastapi-ml-deployment-journey.git
cd fastapi-ml-deployment-journey

python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

export API_KEY="une-cle-de-test-locale"
uvicorn src.main:app --reload
```

Ouvrez http://127.0.0.1:8000/docs (utilisez le bouton **Authorize** pour saisir la clé).

### Option B : Docker Compose

```bash
cp .env.example .env        # puis modifiez API_KEY
docker compose up -d --build
```

Le conteneur écoute sur le port 8000 et est publié uniquement sur `127.0.0.1:8002` :

```bash
curl http://127.0.0.1:8002/docs
```

## Lancer les tests

```bash
python -m pytest -v
```

## Déploiement sur un serveur auto-hébergé

L'API en ligne tourne sur un serveur maison (Debian, Docker) et est exposée via un Cloudflare Tunnel.

### 1. Préparation du serveur

- Serveur Debian accessible en SSH, avec Docker et Docker Compose installés.
- Docker activé au démarrage : `sudo systemctl enable docker`.
- Projet copié dans `/opt/crop-yield-api` (sans `venv/` ni `.env`).

### 2. Lancer le conteneur

```bash
cd /opt/crop-yield-api
echo "API_KEY=$(openssl rand -hex 32)" > .env && chmod 600 .env
docker compose up -d --build
curl -s http://127.0.0.1:8002/docs | head -n 5
```

`compose.yaml` définit `restart: unless-stopped`, charge `.env` via `env_file` et lie le port à `127.0.0.1` : l'API n'est donc accessible que par le tunnel.

### 3. L'exposer avec Cloudflare Tunnel

Dans le dashboard Cloudflare : Zero Trust → Networks → Tunnels → votre tunnel → Public Hostname → Add :

- Subdomain : `crop-yield-api`
- Domain : votre domaine
- Service : `HTTP` → `localhost:8002`

Vérification depuis Internet :

```bash
curl -I https://crop-yield-api.<votre-domaine>/docs
```

### 4. Résister aux coupures de courant

`docker`, `cloudflared` et le conteneur (`restart: unless-stopped`) redémarrent tous seuls après un reboot. Vérifié avec `sudo reboot`.

## Leçons apprises

- Un environnement virtuel ne se copie jamais sur un serveur : on le recrée, ou mieux, on conteneurise.
- Lier les ports des conteneurs à `127.0.0.1` quand un tunnel est la seule porte d'entrée.
- Modifier `.env` exige de recréer le conteneur : `docker compose up -d --force-recreate`.
- Un `502` juste après un redémarrage est normal : le modèle est encore en cours de chargement.
- Une clé API placée dans un front-end public est visible de tous.
- Ne jamais coller un secret dans un chat ou un commit : le régénérer s'il fuit.
- Avant d'ajouter une ligne à un fichier avec `>>`, vérifier qu'il se termine par un retour à la ligne.
- CORS n'est nécessaire que si un front-end navigateur hébergé sur un autre domaine appelle l'API.

## Progression de l'apprentissage

| Défi | Sujet | Statut |
|---|---|---|
| 01 | Explorer un projet de ML existant | Terminé |
| 02 | Comprendre et charger un modèle de ML | Terminé |
| 03 | Construire une API de prédiction | Terminé |
| 04 | Valider les entrées et gérer les erreurs | Terminé |
| 05 | Tester l'API | Terminé |
| 06 | Nettoyer et organiser les dépendances du projet | Terminé |
| 07 | Préparer le projet pour Docker | Terminé |
| 08 | Conteneuriser l'application | Terminé |
| 09 | Déployer l'API | Terminé |
| 10 | Sécuriser l'API avec une clé API | Terminé |

## Prochaines étapes

- Limitation de débit (rate limiting) côté Cloudflare.
- Déploiement automatisé depuis GitHub.
- Un front-end qui consomme l'API (nécessitera CORS).

## Documentation de l'apprentissage

Tous les concepts, expériences, défis et leçons apprises sont documentés dans ce dépôt.

## Crédits

Modèle d'apprentissage initial : [Kashaf537/crop_yield_prediction](https://github.com/Kashaf537/crop_yield_prediction).

Ce dépôt est un projet d'apprentissage indépendant. Le modèle d'origine et ses auteurs sont crédités.

---

**Apprendre en pratiquant, un défi à la fois.**