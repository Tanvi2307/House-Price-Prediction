
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
import joblib
from pydantic import BaseModel, Field
from typing import Annotated
import numpy as np

app = FastAPI()

# Load the trained model and feature names
model = joblib.load("house_price_model.pkl")
feature_names = joblib.load("feature_names.pkl")

# Pydantic input validation
class HouseInput(BaseModel):
    
    MedInc: Annotated[float, Field(gt=0, description="Median income in block group")]
    HouseAge: Annotated[float, Field(..., ge=0, description="House age")]
    AveRooms: Annotated[float, Field(..., gt=0, description="Average number of rooms")]
    AveBedrms: Annotated[float, Field(gt=0, description="Average number of bedrooms")]
    Population: Annotated[float, Field(ge=0, description="Population in the block group")]
    AveOccup: Annotated[float, Field(gt=0, description="Average occupancy")]
    Latitude: Annotated[float, Field(ge=-90, le=90)]
    Longitude: Annotated[float, Field(ge=-180, le=180)]

@app.get("/")
def home():
    return {"message": "House Price Prediction API is running"}

@app.post("/predict")
def predict(data: HouseInput):
    # Convert validated input into a dictionary
    input_data = data.model_dump()
    # Check whether all required features are present
    missing_features = [feature for feature in feature_names if feature not in input_data]
    if missing_features:
        raise HTTPException(status_code=400, detail=f"Missing features: {missing_features}")
    
    try:
        features = [input_data[feature] for feature in feature_names]
        features_array = np.array(features).reshape(1, -1) #reshape(1, -1) It converts the 1D array into a 2D array.1 means we want exactly one row (one house).-1 tells NumPy to automatically calculate the number of columns. initial shape: (4,), after reshaping: (1,4)

        # Generate prediction
        prediction = model.predict(features_array) #Scikit-learn models generally expect input in a 2D format

        return JSONResponse(status_code=200, content={"predicted_price": prediction[0]})

    except (ValueError, TypeError) as e:
        raise HTTPException(status_code=400, detail=f"Invalid input: {str(e)}")
