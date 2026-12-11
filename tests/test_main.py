import os
from fastapi.testclient import TestClient
from src.main import app
from unittest.mock import patch

test = TestClient(app, headers={"X-API-Key": os.environ["API_KEY"]})
anonymous = TestClient(app)


def test_main():
    response = test.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "BIENVENUE"
    assert data["status"] == "Connected"



def test_prediction():
    payload = {
        "country": "Côte d'Ivoire",
        "crop": "Maize",
        "year": 2020,
        "rainfall_mm": 1500,
        "avg_temp_c": 25,
        "pesticides_tonnes": 100
    }
    response = test.post('/predict',json= payload)
    assert response.status_code == 200
    response_data = response.json()
    assert "prediction" in response_data
    assert isinstance(response_data["prediction"], (int, float))
    assert response_data["unit"] == "hg/ha"




def test_prediction_invalid_payload():
    payload = {
        "country":"Côte d'Ivoire",
        "crop": "Maize",
        "year": 2020,
        "rainfall_mm": -1500,
        "avg_temp_c": 25,
        "pesticides_tonnes": 100
    }
    response = test.post('/predict',json=payload)
    assert response.status_code==422




def test_prediction_invalid_payload_year():
    payload = {
        "country":"Côte d'Ivoire",
        "crop": "Maize",
        "year": 1980,
        "rainfall_mm": 1500,
        "avg_temp_c": 25,
        "pesticides_tonnes": 100
    }
    response = test.post('/predict',json=payload)
    assert response.status_code==422




def test_prediction_invalid_payload_country():
    payload = {
        "country":"",
        "crop": "Maize",
        "year": 2020,
        "rainfall_mm": 1500,
        "avg_temp_c": 25,
        "pesticides_tonnes": 100
    }
    response = test.post('/predict',json=payload)
    assert response.status_code==422




def test_prediction_invalid_payload_missing():
    payload = {
        "crop": "Maize",
        "year": 2020,
        "rainfall_mm": 1500,
        "avg_temp_c": 25,
        "pesticides_tonnes": 100
    }
    response = test.post('/predict',json=payload)
    assert response.status_code==422





def test_prediction_invalid_payload_added():
    payload = {
        "country":"Côte d'Ivoire",
        "crop": "Maize",
        "year": 2020,
        "rainfall_mm": 1500,
        "avg_temp_c": 25,
        "pesticides_tonnes": 100,
        "altitude": '45°'
    }
    response = test.post('/predict',json=payload)
    assert response.status_code==422


def test_prediction_internal_error(caplog):
    payload = {
        "country": "Côte d'Ivoire",
        "crop": "Maize",
        "year": 2020,
        "rainfall_mm": 1500,
        "avg_temp_c": 25,
        "pesticides_tonnes": 100
    }

    with patch("src.main.make_prediction") as mock_prediction:
        mock_prediction.side_effect = Exception("Model prediction failed")

        response = test.post("/predict", json=payload)

    assert response.status_code == 500
    assert response.json()["detail"] == "Prediction failed"
    assert "Prediction failed" in caplog.text



VALID_PAYLOAD = {
    "country": "Côte d'Ivoire",
    "crop": "Maize",
    "year": 2020,
    "rainfall_mm": 1500,
    "avg_temp_c": 25,
    "pesticides_tonnes": 100
}


def test_prediction_without_api_key():
    response = anonymous.post("/predict", json=VALID_PAYLOAD)
    assert response.status_code == 401


def test_prediction_wrong_api_key():
    response = anonymous.post(
        "/predict", json=VALID_PAYLOAD, headers={"X-API-Key": "wrong-key"}
    )
    assert response.status_code == 401