import os, secrets
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import APIKeyHeader

from fastapi import FastAPI, HTTPException
import logging
from src.schemas import YieldInput
from src.model import make_prediction
import pandas as pd

logging.basicConfig(level=logging.INFO)

app = FastAPI()

API_KEY = os.getenv("API_KEY")
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

def verify_key(key: str = Depends(api_key_header)):
    if not API_KEY or not key or not secrets.compare_digest(key.encode(), API_KEY.encode()):
        raise HTTPException(status_code=401, detail="Invalid API key")

@app.get("/")
def accueil():
    return  {
        'message': 'BIENVENUE',
        'status': 'Connected'
    }

@app.post('/predict', dependencies=[Depends(verify_key)])
def predict(payload: YieldInput):
    try:
        data = payload.model_dump() 
        df = pd.DataFrame([data])
        prediction = make_prediction(df)
        return {"prediction":prediction, "unit": "hg/ha"}
    except Exception:
        logging.exception("Prediction failed")
        raise HTTPException(
            status_code=500,
            detail="Prediction failed"
        )
