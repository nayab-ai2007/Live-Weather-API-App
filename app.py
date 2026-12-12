import streamlit as st
import requests

st.set_page_config(page_title="Live Weather App", page_icon="🌦️")

st.title("🌦️ Live Weather API App")
st.write("Duniya ke kisi bhi shehar ka real-time mausam (temperature aur weather condition) jaanein!")

def get_weather(city):
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url)
    if response.status_code == 200:
        return response.text
    return "Weather data nahi mil paya!"

city_name = st.text_input("Shehar ka naam likhein (jaise: Nirmal, Hyderabad, Delhi, London):", "Hyderabad")

if st.button("Mausam Check Karein 🌤️"):
    if city_name:
        weather_info = get_weather(city_name)
        st.success(f"**Live Update:** {weather_info}")
    else:
        st.warning("Kripya pehle kisi shehar ka naam likhein!")
        
    
  
