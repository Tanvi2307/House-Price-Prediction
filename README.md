# House Price Prediction API

## Description
This project trains a Linear Regression model using scikit-learn and exposes it via a Flask API.

## How to Run

1. Create virtual environment
2. Install requirements:
   pip install -r requirements.txt

3. Start Flask app:
   python app.py

4. Send POST request to:
   http://127.0.0.1:5000/predict

## Example JSON Input

{
  "MedInc": 8.0,
  "HouseAge": 20,
  "AveRooms": 6.5,
  "AveBedrms": 1.0,
  "Population": 1000,
  "AveOccup": 3.0,
  "Latitude": 34.2,
  "Longitude": -118.3
}

## Output
{
  "predicted_price": 3.68
}
