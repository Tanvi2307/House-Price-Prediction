'''
Flask → creates the web server
request → lets us read incoming data
jsonify → sends JSON back
joblib → loads saved ML model
numpy → formats input for prediction
'''

from flask import Flask, request, jsonify
import joblib
import numpy as np

app = Flask(__name__) #this just means create a web server , start a small local website
model = joblib.load("house_price_model.pkl")
feature_names = joblib.load("feature_names.pkl")
@app.route("/")
def home():
    return "Server is working"

@app.route("/predict", methods=["POST"])  #POST means:“I am sending data to you.
def predict():
    data = request.json #Get Incoming Data
    try:
        features = [data[feature] for feature in feature_names]
    except KeyError as e:
        return jsonify({"error": f"Missing feature: {str(e)}"}),400
    except Exception:
        return jsonify({"error": "Invalid input format"}),400
    features_array = np.array(features).reshape(1, -1) #Model expects 2D input.      .reshape(1, -1) Means:1 row (1 sample).-1 → automatically figure out number of columns
    prediction = model.predict(features_array)
    return jsonify({
        "predicted_price": float(prediction[0])
    })

if __name__ == "__main__": #this is where the execution will start
    app.run(debug=True) #Starts the server.