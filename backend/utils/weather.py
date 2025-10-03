import requests
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta
import pytz
import requests


load_dotenv()
WEATHER_API_KEY = os.environ.get('WEATHER_API_KEY')

def get_weather_data(lat, lon):
    """Fetches weather data from OpenWeatherMap API."""
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={WEATHER_API_KEY}&units=metric"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        weather_details = {
            "description": data['weather'][0]['main'].title(),
            "visibility_m": data.get('visibility', 10000),
            "wind_speed_ms": data['wind']['speed']
        }
        return weather_details
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")
        return None

def calculate_weather_risk(weather_data):
    """Calculates a risk score (0-100) based on weather conditions."""
    if not weather_data: return 0
    score, description = 0, weather_data['description'].lower()
    risk_map = {'rain': 50, 'drizzle': 50, 'thunderstorm': 70, 'snow': 80, 'sleet': 80, 'fog': 90, 'mist': 90, 'haze': 90}
    for key, value in risk_map.items():
        if key in description:
            score += value
            break
    if weather_data['visibility_m'] < 1000:
        score += (1000 - weather_data['visibility_m']) / 50
    return min(score, 100)



def get_weather_forecast(lat, lon):
    url = f"https://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={WEATHER_API_KEY}&units=metric"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        ist = pytz.timezone("Asia/Kolkata")
        now_ist = datetime.now(ist)
        target_time = now_ist + timedelta(hours=3)
        
        closest_entry = None
        min_diff = float("inf")
        
        for entry in data['list']:
            forecast_time_utc = datetime.strptime(entry['dt_txt'], "%Y-%m-%d %H:%M:%S")
            forecast_time_utc = pytz.utc.localize(forecast_time_utc)
            forecast_time_ist = forecast_time_utc.astimezone(ist)
            
            diff = abs((forecast_time_ist - target_time).total_seconds())
            if diff < min_diff:
                min_diff = diff
                closest_entry = (entry, forecast_time_ist)
        
        if closest_entry:
            entry, forecast_time_ist = closest_entry
            return {
                "time": forecast_time_ist.strftime("%Y-%m-%d %H:%M:%S"),
                "temp": entry['main']['temp'],
                "description": entry['weather'][0]['description'],
                "wind_speed": entry['wind']['speed'],
                "visibility": entry.get('visibility', 10000)
            }
        else:
            return {"message": "No forecast available."}
        
    except Exception as e:
        print("Forecast error:", e)
        return {"message": "Forecast unavailable."}