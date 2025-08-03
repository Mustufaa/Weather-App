import streamlit as st
import requests
from streamlit_lottie import st_lottie

# -----------------------------------------------
# 🌤️ API Setup
API_KEY = '391e56098884f1f3b65e4d31f411a0c2'
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# -----------------------------------------------
# 📦 Load Lottie Animation from URL
import json

def load_lottie_file(filepath: str):
    with open(filepath, "r") as f:
        return json.load(f)


weather_animation = load_lottie_file("Weather.json")



# -----------------------------------------------
# 🌡️ Get Weather Data from API
def get_weather(city):
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        data = response.json()
        return {
            "city": data["name"],
            "temperature": data["main"]["temp"],
            "weather": data["weather"][0]["description"],
            "humidity": data["main"]["humidity"],
            "wind_speed": data["wind"]["speed"]
        }
    return None

# -----------------------------------------------
# 🌈 Choose Emoji Based on Weather
def get_weather_emoji(description):
    desc = description.lower()
    if "cloud" in desc:
        return "☁️"
    elif "rain" in desc:
        return "🌧️"
    elif "clear" in desc:
        return "☀️"
    elif "storm" in desc:
        return "🌩️"
    elif "snow" in desc:
        return "❄️"
    elif "mist" in desc or "fog" in desc:
        return "🌫️"
    return "🌤️"

# -----------------------------------------------
# 🖼️ Page Settings
st.set_page_config(page_title="Weather App", page_icon="🌦️", layout="centered")

# -----------------------------------------------
# 💅 Custom CSS for Styling
st.markdown(
    """
    <style>
    Hide Streamlit default header 
    header {visibility: hidden;}
    html, body {
        height: 100%;
        margin: 0;
        background: linear-gradient(to right, #2c5364, #203a43, #0f2027);
        color: white;
        font-family: 'Segoe UI', sans-serif;
    }
    .main {
        max-width: 700px;
        margin: 3% auto;
        background: rgba(255, 255, 255, 0.05);
        border-radius: 16px;
        padding: 2rem;
        box-shadow: 0 8px 30px rgba(0,0,0,0.3);
    }
    .stTextInput input {
        background: #e0f7fa;
        color: #000;
        border-radius: 10px;
        padding: 0.6rem;
        border: 1px solid #66a6ff;
        font-weight: bold;
    }
    .stMetric {
        background: #181818 !important;
        color: #fff !important;
        border-radius: 12px;
        padding: 1.2rem;
        box-shadow: 0 2px 10px rgba(102, 166, 255, 0.15);
        margin-bottom: 10px;
    }
    .stError {
        background: #ffdde1 !important;
        color: #d7263d !important;
        border-radius: 10px;
        padding: 1rem;
        font-weight: 600;
    }
    /* Added hover effect for input */
    .stTextInput input:hover {
        border-color: #203a43;
        box-shadow: 0 0 8px #66a6ff;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -----------------------------------------------
# 🚀 App UI
st.markdown("<div class='main'>", unsafe_allow_html=True)

if weather_animation:
    st_lottie(weather_animation, height=200, speed=1)
else:
    st.warning("⚠️ Could not load weather animation.")

st.title("🌦️ Weather App")
st.markdown("##### Get real-time weather updates for any city 🌍")

city_name = st.text_input("Enter city name:", placeholder="e.g. Tokyo, Mumbai, Paris")

if city_name:
    weather_data = get_weather(city_name)
    if weather_data:
        st.subheader(f"📍 Weather in {weather_data['city']}")
        emoji = get_weather_emoji(weather_data['weather'])

        col1, col2 = st.columns(2)
        with col1:
            st.metric(label="🌡️ Temperature", value=f"{weather_data['temperature']}°C")
            st.metric(label="💧 Humidity", value=f"{weather_data['humidity']}%")
        with col2:
            st.metric(label="🌬️ Wind Speed", value=f"{weather_data['wind_speed']} m/s")
            st.metric(label="🌤️ Condition", value=f"{emoji} {weather_data['weather'].capitalize()}")
    else:
        st.error("❌ City not found or API issue. Please try again.")

st.markdown("</div>", unsafe_allow_html=True)
