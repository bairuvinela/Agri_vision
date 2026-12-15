
import os
import pickle
import requests
import pandas as pd

from dotenv import load_dotenv

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

load_dotenv(os.path.join(BASE_DIR, ".env"))

# Load trained model and scaler
with open(os.path.join(BASE_DIR, "model.pkl"), "rb") as f:
    model = pickle.load(f)

with open(os.path.join(BASE_DIR, "scaler.pkl"), "rb") as f:
    scaler = pickle.load(f)


# Crop suitability rules
CROP_SUITABILITY = {
    "rice": {"temp": (20, 35), "humidity": (60, 90)},
    "wheat": {"temp": (10, 25), "humidity": (40, 70)},
    "maize": {"temp": (18, 30), "humidity": (50, 80)},
    "cotton": {"temp": (21, 35), "humidity": (50, 80)},
    "sugarcane": {"temp": (20, 35), "humidity": (60, 85)},
    "chickpea": {"temp": (10, 30), "humidity": (30, 70)},
    "kidneybeans": {"temp": (15, 30), "humidity": (40, 75)},
    "pigeonpeas": {"temp": (20, 35), "humidity": (50, 80)}
}


def check_suitability(crop, temp, humidity):

    crop = str(crop).strip().lower()

    if crop not in CROP_SUITABILITY:
        return "Suitability data not available"

    tmin, tmax = CROP_SUITABILITY[crop]["temp"]
    hmin, hmax = CROP_SUITABILITY[crop]["humidity"]

    if tmin <= temp <= tmax and hmin <= humidity <= hmax:
        return "Suitable now"

    return "Better season later"


def run_feature1(lat, lon):

    # 1. Fetch weather data
    weather_url = "https://api.openweathermap.org/data/2.5/weather"

    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key:
        raise Exception("OpenWeather API key is missing")

    params = {
        "lat": lat,
        "lon": lon,
        "appid": api_key,
        "units": "metric"
    }

    res = requests.get(
        weather_url,
        params=params,
        timeout=10
    )

    res.raise_for_status()

    weather = res.json()

    temperature = weather["main"]["temp"]
    humidity = weather["main"]["humidity"]

    rainfall = 0

    if "rain" in weather:
        rainfall = weather["rain"].get("1h", 0)

    # 2. Prepare ML input
    input_df = pd.DataFrame(
        [[temperature, humidity, rainfall]],
        columns=["temperature", "humidity", "rainfall"]
    )

    input_scaled = scaler.transform(input_df)

    predicted_crop = model.predict(input_scaled)[0]

    predicted_crop = str(predicted_crop).strip().lower()

    # 3. Check crop suitability
    suitability = check_suitability(
        predicted_crop,
        temperature,
        humidity
    )

    # 4. Identify district
    geo_url = "https://nominatim.openstreetmap.org/reverse"

    geo_params = {
        "lat": lat,
        "lon": lon,
        "format": "json"
    }

    headers = {
        "User-Agent": "KisanMitra/1.0"
    }

    geo_res = requests.get(
        geo_url,
        params=geo_params,
        headers=headers,
        timeout=10
    )

    geo_res.raise_for_status()

    geo_data = geo_res.json()

    address = geo_data.get("address", {})

    district = (
        address.get("state_district")
        or address.get("county")
        or address.get("state")
        or "Unknown"
    )

    # 5. Return prediction
    return {
        "district": district,
        "temperature": round(temperature, 2),
        "humidity": humidity,
        "rainfall": rainfall,
        "predicted_crop": predicted_crop,
        "suitability": suitability
    }
