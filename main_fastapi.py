
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
import joblib
from schema.house_input import HouseInput, PredictionResponse
from model.predict import predict_output, MODEL_VERSION, model
import numpy as np

app = FastAPI()

# human readable
@app.get("/")
def home():
    return {"message": "House Price Prediction API is running"}

# machine readable
@app.get('/health')
def health_check():
    return {
        'status': 'OK',
        'version': MODEL_VERSION,
        'model_loaded': model is not None
    }
    
@app.post("/predict", response_model = PredictionResponse)
def predict(data: HouseInput):
    input_data = {
        'MedInc': data.MedInc,
        'HouseAge': data.HouseAge,
        'AveRooms': data.AveRooms,
        'AveBedrms': data.AveBedrms,
        'Population': data.Population,
        'AveOccup': data.AveOccup,
        'Latitude': data.Latitude,
        'Longitude': data.Longitude
    }
    try:
        prediction = predict_output(input_data)
        return prediction
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))