import requests

# The endpoint URL for predictions
url = "http://127.0.0.1:8000/predict"

# Sample data representing one district in California
housing_data = {
    "MedInc": 8.3252,
    "HouseAge": 41.0,
    "AveRooms": 6.9841,
    "AveBedrms": 1.0238,
    "Population": 322.0,
    "AveOccup": 2.5555,
    "Latitude": 37.88,
    "Longitude": -122.23
}

# Send a POST request to the API
try:
    response = requests.post(url, json=housing_data)
    response.raise_for_status() # Check for HTTP errors
    print("API Response:", response.json())
except requests.exceptions.ConnectionError:
    print("Error: Could not connect to the API. Is your FastAPI server running in another terminal?")
except Exception as e:
    print(f"An error occurred: {e}")