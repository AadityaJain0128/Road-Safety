import pandas as pd
import numpy as np

try:
    ACCIDENT_DATA = pd.read_csv('backend/data/accidentData.csv', usecols=['latitude', 'longitude', 'Accident_Severity'])
except FileNotFoundError:
    ACCIDENT_DATA = None

def calculate_accident_risk(lat, lon, radius_km=0.5):
    """Calculates an accident risk score based on historical data."""
    if ACCIDENT_DATA is None: return 0, 0
    lat_deg_in_km, lon_deg_in_km = 111, 111 * np.cos(np.radians(lat))
    lat_radius, lon_radius = radius_km / lat_deg_in_km, radius_km / lon_deg_in_km
    nearby = ACCIDENT_DATA[
        (ACCIDENT_DATA['latitude'] > lat - lat_radius) & (ACCIDENT_DATA['latitude'] < lat + lat_radius) & 
        (ACCIDENT_DATA['longitude'] > lon - lon_radius) & (ACCIDENT_DATA['longitude'] < lon + lon_radius)
    ]
    if nearby.empty: return 0, 0
    num_accidents, avg_severity = len(nearby), nearby['Accident_Severity'].mean()
    risk_score = min(num_accidents * avg_severity, 100)
    return risk_score, num_accidents