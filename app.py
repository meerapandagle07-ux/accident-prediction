import streamlit as st
import pickle

# Load model
model = pickle.load(open('model.pkl', 'rb'))

# Title
st.title("🚗 Traffic Accident Prediction")

# Inputs
weather = st.selectbox("Weather", ['Clear', 'Rain', 'Fog'])
time = st.selectbox("Time", ['Day', 'Night'])
location = st.selectbox("Location", ['Urban', 'Highway'])

# Encoding
weather_map = {'Clear':0, 'Fog':1, 'Rain':2}
time_map = {'Day':0, 'Night':1}
location_map = {'Urban':0, 'Highway':1}

# Prediction button
if st.button("Predict"):
    w = weather_map[weather]
    t = time_map[time]
    l = location_map[location]

    result = model.predict([[w, t, l]])

    if result[0] == 1:
        st.error("⚠️ High Accident Risk")
    else:
        st.success("✅ Low Accident Risk")
