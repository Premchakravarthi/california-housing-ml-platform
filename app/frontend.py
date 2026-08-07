import streamlit as st
import requests

# Set up the page layout
st.set_page_config(page_title="California Housing Predictor", page_icon="🏡", layout="centered")

st.title("🏡 California Housing Price Predictor")
st.write("Enter the details of a California district to estimate the median house value.")

# Create two columns for a cleaner layout
col1, col2 = st.columns(2)

# Column 1 inputs
with col1:
    med_inc = st.number_input("Median Income (in $10,000s)", value=8.3252, step=0.5)
    house_age = st.number_input("Median House Age (Years)", value=41.0, step=1.0)
    ave_rooms = st.number_input("Average Rooms per Household", value=6.9841, step=0.5)
    ave_bedrms = st.number_input("Average Bedrooms per Household", value=1.0238, step=0.1)

# Column 2 inputs
with col2:
    population = st.number_input("Block Group Population", value=322.0, step=10.0)
    ave_occup = st.number_input("Average Occupancy (Members)", value=2.5555, step=0.5)
    latitude = st.number_input("Latitude", value=37.88, step=0.1)
    longitude = st.number_input("Longitude", value=-122.23, step=0.1)

# Add a Predict button
st.markdown("---")
if st.button("Predict Price", type="primary", use_container_width=True):
    
    # URL of your running FastAPI server
    api_url = "http://127.0.0.1:8000/predict"
    
    # Prepare the payload to match your FastAPI schema
    housing_data = {
        "MedInc": med_inc,
        "HouseAge": house_age,
        "AveRooms": ave_rooms,
        "AveBedrms": ave_bedrms,
        "Population": population,
        "AveOccup": ave_occup,
        "Latitude": latitude,
        "Longitude": longitude
    }
    
    # Add a loading spinner while waiting for the API
    with st.spinner('Calculating...'):
        try:
            # Send the request to FastAPI
            response = requests.post(api_url, json=housing_data)
            response.raise_for_status()  # Check for errors
            
            # Extract and display the result
            result = response.json()
            estimated_price = result["estimated_price_usd"]
            
            st.success("Prediction successful!")
            st.metric(label="Estimated Median House Value", value=estimated_price)
            
        except requests.exceptions.ConnectionError:
            st.error("🚨 Error: Could not connect to the backend API. Is your FastAPI server running?")
        except Exception as e:
            st.error(f"🚨 An error occurred: {e}")