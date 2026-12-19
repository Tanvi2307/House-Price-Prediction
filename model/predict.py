import joblib
import pandas as pd

# Load the trained model and feature names
model = joblib.load("model/house_price_model.pkl")
feature_names = joblib.load("model/feature_names.pkl")

MODEL_VERSION = "1.0.0"

def predict_output(input_data: dict):
    
    # Check whether all required features are present
    missing_features = [feature for feature in feature_names if feature not in input_data]
    if missing_features:
        raise ValueError(f"Missing features: {missing_features}")

    try:
        features = [input_data[feature] for feature in feature_names]
        df = pd.DataFrame([features], columns = feature_names)
        # Generate prediction
        prediction = model.predict(df)[0]

        return {"predicted_price": prediction}

    except (ValueError, TypeError) as e:
        raise ValueError(f"Invalid input: {str(e)}")