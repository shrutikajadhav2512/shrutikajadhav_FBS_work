import streamlit as st
import pickle

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

st.title("🏠 House Price Prediction")
st.write("R2 Score:  0.962 (96%) Accurate Model")

area = st.number_input("Area in Sq Ft", 500, 3000, 1500)
bedrooms = st.selectbox("Bedrooms", [1,2,3,4,5])
bathrooms = st.selectbox("Bathrooms", [1,2,3,4])
age = st.number_input("Age of House (Years)", 0, 30, 10)
location = st.selectbox("Location", ["Dharampeth", "Civil Lines", "Manish Nagar", "Hingna", "Wardha Road"])
parking = st.selectbox("Has Parking?", ["Yes", "No"])

if st.button("Predict Price"):
    parking_val = 1 if parking == "Yes" else 0
    
    # Location la 0/1 madhe convert - jase training madhe kele
    loc_civil = 1 if location == "Civil Lines" else 0
    loc_dharampeth = 1 if location == "Dharampeth" else 0
    loc_hingna = 1 if location == "Hingna" else 0
    loc_manish = 1 if location == "Manish Nagar" else 0
    loc_wardha = 1 if location == "Wardha Road" else 0

    # Order lakshat thev: Area, Bedrooms, Bathrooms, Age, Parking, mag 5 Locations
    input_data = [[area, bedrooms, bathrooms, age, parking_val, loc_civil, loc_dharampeth, loc_hingna, loc_manish, loc_wardha]]
    
    prediction = model.predict(input_data)
    st.success(f"Predicted Price: ₹ {prediction[0]:.2f} Lakhs")
    st.balloons()