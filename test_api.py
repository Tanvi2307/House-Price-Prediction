import requests

url = "http://127.0.0.1:5000/predict"

data = {
    "MedInc": 8.0,
    "HouseAge": 20,
    "AveRooms": 6.5,
    "AveBedrms": 1.0,
    "Population": 1000,
    "AveOccup": 3.0,
    "Latitude": 34.2,
    "Longitude": -118.3
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())
