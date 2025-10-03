import pandas as pd

try:
    ROAD_CONDITION_DATA = pd.read_csv('backend/data/road_conditions.csv', usecols=['latitude', 'longitude', 'RoadQuality', 'SpeedLimit'])
except FileNotFoundError:
    ROAD_CONDITION_DATA = None

def find_nearest_road_segment(lat, lon):
    """Finds the closest road segment from the ROAD_CONDITION_DATA."""
    if ROAD_CONDITION_DATA is None or ROAD_CONDITION_DATA.empty:
        return None
    
    # Proper squared Euclidean distance
    distances = (ROAD_CONDITION_DATA['latitude'] - lat)**2 + (ROAD_CONDITION_DATA['longitude'] - lon)**2
    nearest_index = distances.idxmin()
    return ROAD_CONDITION_DATA.loc[nearest_index].to_dict()

def calculate_road_condition_risk(road_quality):
    """Calculates risk score from numeric RoadQuality (1–10 scale)."""
    if road_quality is None or pd.isna(road_quality):
        return 0, "Road quality data unavailable."
    
    try:
        road_quality = float(road_quality)
    except ValueError:
        return 0, "Invalid road quality value."
    
    # Interpret numeric value
    if road_quality <= 3:
        return 80, f"Road Quality: Poor ({road_quality})"
    elif road_quality <= 6:
        return 40, f"Road Quality: Moderate ({road_quality})"
    elif road_quality <= 8:
        return 20, f"Road Quality: Good ({road_quality})"
    else:  # 9–10
        return 5, f"Road Quality: Excellent ({road_quality})"

def calculate_speed_risk(current_speed_kmh, speed_limit_kmh):
    """Calculates a risk score based on exceeding the road's speed limit."""
    if speed_limit_kmh is None or speed_limit_kmh == 0:
        return 0, "Speed limit data not available for this road."

    overspeed_by = current_speed_kmh - speed_limit_kmh
    message = f"Speed: {round(current_speed_kmh)} km/h (Limit: {speed_limit_kmh} km/h)"

    if overspeed_by > 30:
        return 100, message  # Severely overspeeding
    elif overspeed_by > 15:
        return 75, message  # Significantly overspeeding
    elif overspeed_by > 5:
        return 40, message  # Slightly overspeeding
    else:
        return 0, message  # Within speed limit
