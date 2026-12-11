# FastAPI ML Deployment Journey

A hands-on learning journey into deploying Machine Learning models using FastAPI, from a local prototype to a live, authenticated API running in Docker on a self-hosted server.

**Live API:** https://crop-yield-api.souleyman.dev ([Swagger docs](https://crop-yield-api.souleyman.dev/docs))

## Objective

Learn how to integrate, serve, test, containerize, secure, and deploy Machine Learning models through REST APIs using FastAPI.

## Learning Goals

- Understand how trained ML models are stored and loaded.
- Integrate a pre-trained Machine Learning model into FastAPI.
- Build prediction endpoints.
- Validate input data using Pydantic.
- Handle API errors and implement logging.
- Write automated API tests using Pytest.
- Containerize applications using Docker and Docker Compose.
- Protect an endpoint with an API key.
- Expose a self-hosted service to the Internet securely with Cloudflare Tunnel.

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
- Debian (self-hosted server)
- Git & GitHub

## Project Structure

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

## Features

- REST API built with FastAPI.
- Crop yield prediction using a pre-trained XGBoost model.
- Input validation with Pydantic.
- Error handling with HTTP status codes.
- Application logging.
- API key authentication on the prediction endpoint (`X-API-Key` header).
- Dockerized application with automatic restart.
- Public HTTPS access through a Cloudflare Tunnel, with no open port on the router.
- Automated API tests with Pytest.

## API Reference

Base URL: `https://crop-yield-api.souleyman.dev`

| Method | Route | Auth | Description |
|---|---|---|---|
| GET | `/` | No | API status |
| POST | `/predict` | API key | Predict crop yield (hg/ha) |
| GET | `/docs` | No | Swagger UI |
| GET | `/redoc` | No | ReDoc documentation |

### `POST /predict`

Required header: `X-API-Key: <your key>`

Request body:

| Field | Example |
|---|---|
| `country` | `"India"` |
| `crop` | `"Wheat"` |
| `year` | `2010` |
| `rainfall_mm` | `1083` |
| `avg_temp_c` | `25.5` |
| `pesticides_tonnes` | `5000` |

Example:

```bash
curl -X POST https://crop-yield-api.souleyman.dev/predict \
  -H "X-API-Key: <YOUR_KEY>" \
  -H "Content-Type: application/json" \
  -d '{"country":"India","crop":"Wheat","year":2010,"rainfall_mm":1083,"avg_temp_c":25.5,"pesticides_tonnes":5000}'
```

Response:

```json
{ "prediction": 0.0, "unit": "hg/ha" }
```

Status codes:

| Code | Meaning |
|---|---|
| 200 | Prediction returned |
| 401 | Missing or invalid API key |
| 422 | Invalid or missing fields in the request body |
| 500 | Prediction failed (details in the server logs) |

## Authentication

`/predict` requires an API key sent in the `X-API-Key` header. The key is read from the `API_KEY` environment variable. If the variable is not set, every request to `/predict` is rejected, so the API can never be opened by mistake. The comparison uses `secrets.compare_digest`.

Never commit a real key. Copy `.env.example` to `.env` and set your own value (`.env` is git-ignored and excluded from the Docker image):

```bash
echo "API_KEY=$(openssl rand -hex 32)" > .env
chmod 600 .env
```

## Running Locally

### Option A: Python

```bash
git clone https://github.com/konatesouleymane/fastapi-ml-deployment-journey.git
cd fastapi-ml-deployment-journey

python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

export API_KEY="a-local-test-key"
uvicorn src.main:app --reload
```

Open http://127.0.0.1:8000/docs (use the **Authorize** button to enter the key).

### Option B: Docker Compose

```bash
cp .env.example .env        # then edit API_KEY
docker compose up -d --build
```

The container listens on port 8000 and is published on `127.0.0.1:8002` only:

```bash
curl http://127.0.0.1:8002/docs
```

## Running Tests

```bash
python -m pytest -v
```

## Deployment on a Self-Hosted Server

The live API runs on a home server (Debian, Docker) and is exposed through a Cloudflare Tunnel.

### 1. Server setup

- Debian server reachable over SSH, with Docker and Docker Compose installed.
- Docker enabled at boot: `sudo systemctl enable docker`.
- Project copied to `/opt/crop-yield-api` (without `venv/` or `.env`).

### 2. Run the container

```bash
cd /opt/crop-yield-api
echo "API_KEY=$(openssl rand -hex 32)" > .env && chmod 600 .env
docker compose up -d --build
curl -s http://127.0.0.1:8002/docs | head -n 5
```

`compose.yaml` sets `restart: unless-stopped`, loads `.env` through `env_file`, and binds the port to `127.0.0.1`, so the API is reachable only through the tunnel.

### 3. Expose it with Cloudflare Tunnel

In the Cloudflare dashboard: Zero Trust → Networks → Tunnels → your tunnel → Public Hostname → Add:

- Subdomain: `crop-yield-api`
- Domain: your domain
- Service: `HTTP` → `localhost:8002`

Check from the Internet:

```bash
curl -I https://crop-yield-api.<your-domain>/docs
```

### 4. Survive power cuts

`docker`, `cloudflared`, and the container (`restart: unless-stopped`) all start by themselves after a reboot. Verified with `sudo reboot`.

## Lessons Learned

- A virtual environment is never copied to a server: rebuild it, or better, containerize.
- Bind container ports to `127.0.0.1` when a tunnel is the only entry point.
- Changing `.env` requires recreating the container: `docker compose up -d --force-recreate`.
- A `502` right after a restart is normal: the model is still loading.
- An API key placed in a public browser front end is visible to everyone.
- Never paste a secret in a chat or a commit: regenerate it if it leaks.
- When appending to a file with `>>`, make sure it ends with a newline first.
- CORS is only needed when a browser front end on another domain calls the API.

## Learning Progress

| Challenge | Topic | Status |
|---|---|---|
| 01 | Explore an existing ML project | Completed |
| 02 | Understand and load an ML model | Completed |
| 03 | Build a prediction API | Completed |
| 04 | Validate inputs and handle errors | Completed |
| 05 | Test the API | Completed |
| 06 | Clean and organize project dependencies | Completed |
| 07 | Prepare the project for Docker | Completed |
| 08 | Dockerize the application | Completed |
| 09 | Deploy the API | Completed |
| 10 | Secure the API with an API key | Completed |

## Next Steps

- Rate limiting on the Cloudflare side.
- Automated deployment from GitHub.
- A front end consuming the API (this will require CORS).

## Learning Documentation

All concepts, experiments, challenges, and lessons learned are documented throughout this repository.

## Credits

Initial learning model: [Kashaf537/crop_yield_prediction](https://github.com/Kashaf537/crop_yield_prediction).

This repository is an independent learning project. The original model and its authors are credited.

---

**Learning by doing, one challenge at a time.**