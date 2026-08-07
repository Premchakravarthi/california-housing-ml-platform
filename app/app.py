from pathlib import Path
import pickle
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

# 1. Initialize FastAPI app
app = FastAPI(
    title="California Housing Price Prediction API",
    description="An API to predict median house values in California using a trained Linear Regression model.",
    version="1.0.0",
)

# 2. Define Pydantic Schema for Input Data (FIXED)
class HousingInput(BaseModel):
    MedInc: float = Field(..., json_schema_extra={"example": 8.3252}, description="Median income in block group ($10,000s)")
    HouseAge: float = Field(..., json_schema_extra={"example": 41.0}, description="Median house age in block group")
    AveRooms: float = Field(..., json_schema_extra={"example": 6.9841}, description="Average number of rooms per household")
    AveBedrms: float = Field(..., json_schema_extra={"example": 1.0238}, description="Average number of bedrooms per household")
    Population: float = Field(..., json_schema_extra={"example": 322.0}, description="Block group population")
    AveOccup: float = Field(..., json_schema_extra={"example": 2.5555}, description="Average number of household members")
    Latitude: float = Field(..., json_schema_extra={"example": 37.88}, description="Block group latitude")
    Longitude: float = Field(..., json_schema_extra={"example": -122.23}, description="Block group longitude")

# 3. Load Model
MODEL_PATH = Path(__file__).resolve().parent.parent / "model" / "california_model.pkl"

try:
    with open(MODEL_PATH, "rb") as file:
        model = pickle.load(file)
except Exception as e:
    raise RuntimeError(f"Error loading model from {MODEL_PATH}: {e}")

# 4. Root Endpoint
@app.get("/")
def home():
    return {
        "status": "success",
        "message": "Welcome to the California Housing Price Prediction API"
    }

# 5. Prediction Endpoint
@app.post("/predict")
def predict_price(data: HousingInput):
    try:
        # Convert the input data into a dictionary, then to a Pandas DataFrame
        # This ensures Scikit-Learn receives the exact feature names it was trained on
        input_data = {
            "MedInc": [data.MedInc],
            "HouseAge": [data.HouseAge],
            "AveRooms": [data.AveRooms],
            "AveBedrms": [data.AveBedrms],
            "Population": [data.Population],
            "AveOccup": [data.AveOccup],
            "Latitude": [data.Latitude],
            "Longitude": [data.Longitude]
        }
        
        input_df = pd.DataFrame(input_data)

        # Make prediction
        prediction = model.predict(input_df)[0]

        # Target variable (MedHouseVal) is in $100,000 units
        estimated_price_usd = round(float(prediction) * 100000, 2)

        return {
            "status": "success",
            "predicted_med_house_val": round(float(prediction), 4),
            "estimated_price_usd": f"${estimated_price_usd:,.2f}"
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

import uvicorn

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)