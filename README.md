# FastAPI ML Deployment Journey

A hands-on learning journey into deploying Machine Learning models using FastAPI.

## Objective

Learn how to integrate, serve, test, and deploy Machine Learning models through REST APIs using FastAPI.

## Learning Goals

- Understand how trained ML models are stored and loaded.
- Integrate a pre-trained Machine Learning model into FastAPI.
- Build prediction endpoints.
- Validate input data using Pydantic.
- Handle API errors and implement logging.
- Write automated API tests using Pytest.
- Containerize applications using Docker.
- Understand the fundamentals of ML model deployment.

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
- Git & GitHub
- Docker (planned)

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
├── requirements.txt
└── README.md
```

## Current Features

- REST API built with FastAPI.
- Crop yield prediction using a pre-trained XGBoost model.
- Input validation with Pydantic.
- Error handling with HTTP status codes.
- Application logging.
- Automated API tests with Pytest.

## Learning Progress

| Challenge | Topic | Status |
|---|---|---|
| 01 | Explore an existing ML project | Completed |
| 02 | Understand and load an ML model | Completed |
| 03 | Build a prediction API | Completed |
| 04 | Validate inputs and handle errors | Completed |
| 05 | Test the API | Completed |
| 06 | Clean and organize project dependencies | Completed |
| 07 | Prepare the project for Docker | In Progress |
| 08 | Dockerize the application | Pending |
| 09 | Deploy the API | Pending |

## Running Locally

### 1. Clone the repository

```bash
git clone https://github.com/konatesouleymane/fastapi-ml-deployment-journey.git
cd fastapi-ml-deployment-journey
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the API

```bash
uvicorn src.main:app --reload
```

### 5. Explore the API documentation

Open:

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/redoc

## Running Tests

```bash
python -m pytest -v
```

## Learning Documentation

All concepts, experiments, challenges, and lessons learned are documented throughout this repository.

## Credits

Initial learning model: [Kashaf537/crop_yield_prediction](https://github.com/Kashaf537/crop_yield_prediction).

This repository is an independent learning project. The original model and its authors are credited.

---

**Learning by doing, one challenge at a time.**