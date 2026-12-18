import streamlit as st
import requests
from urllib.parse import quote

st.set_page_config(page_title="Live Weather App", page_icon="🌦️")

st.title("🌦️ Live Weather API App")
st.write("Check real-time temperature, humidity, wind speed, and rain details for any city!")

def get_weather(city):
    encoded_city = quote(city.strip())
    url = f"https://wttr.in/{encoded_city}?format=j1"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.json()
    except requests.RequestException:
        return None
    return None

city_name = st.text_input("Enter a city name (e.g., Nirmal, Hyderabad, Delhi, London):", "Hyderabad")

if st.button("Check Weather 🌤️"):
    if city_name.strip():
        with st.spinner("Fetching live weather..."):
            data = get_weather(city_name)

        if data and "current_condition" in data:
            current = data["current_condition"][0]
            temp = current["temp_C"]
            feels_like = current["FeelsLikeC"]
            condition = current["weatherDesc"][0]["value"]
            humidity = current["humidity"]
            wind = current["windspeedKmph"]
            rain = current["precipMM"]

            st.success(f"**Live Weather in {city_name.strip().title()}:** {condition}")

            col1, col2, col3 = st.columns(3)
            col1.metric("🌡️ Temperature", f"{temp} °C", f"Feels like {feels_like} °C")
            col2.metric("💧 Humidity", f"{humidity}%")
            col3.metric("💨 Wind Speed", f"{wind} km/h")

            st.info(f"🌧️ **Precipitation / Rain:** {rain} mm")
        else:
            st.error("Could not fetch weather data! Please check the city name or your internet connection.")
    else:
        st.warning("Please enter a city name first!")

        
    
  
