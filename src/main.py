from fastapi import FastAPI, HTTPException
import logging
from src.schemas import YieldInput
from src.model import make_prediction
import pandas as pd

logging.basicConfig(level=logging.INFO)

app = FastAPI()

@app.get("/")
def accueil():
    return  {
        'message': 'BIENVENUE',
        'status': 'Connected'
    }

@app.post('/predict')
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