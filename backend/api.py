from flask import Blueprint, request, jsonify
from backend.utils.weather import get_weather_data, calculate_weather_risk, get_weather_forecast
from backend.utils.accidents import calculate_accident_risk
from backend.utils.road_conditions import find_nearest_road_segment, calculate_road_condition_risk, calculate_speed_risk


api = Blueprint('api', __name__)


@api.route('/risk', methods=['GET'])
def get_risk_score():
    try:
        lat = float(request.args.get('lat'))
        lon = float(request.args.get('lon'))
        speed = float(request.args.get('speed', 0))
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid or missing lat, lon, or speed parameters"}), 400

    # Get data for the current location
    accident_score, accident_count = calculate_accident_risk(lat, lon)
    weather_data = get_weather_data(lat, lon)
    weather_score = calculate_weather_risk(weather_data)
    
    # Find the nearest road segment to get its quality and speed limit
    nearest_road = find_nearest_road_segment(lat, lon)
    road_quality = nearest_road.get('RoadQuality') if nearest_road else None
    speed_limit = nearest_road.get('SpeedLimit') if nearest_road else None
    
    # Calculate individual risks using dynamic data
    road_condition_score, road_condition_message = calculate_road_condition_risk(road_quality)
    speed_score, speed_message = calculate_speed_risk(speed, speed_limit)

    # Weighted overall score
    weights = {"accident": .15, "weather": .1, "road_condition": .25, "speed": .5}
    overall_risk_score = (weights["accident"] * accident_score) + \
                         (weights["weather"] * weather_score) + \
                         (weights["road_condition"] * road_condition_score) + \
                         (weights["speed"] * speed_score)
    
    response = {
        "overall_risk_score": round(overall_risk_score),
        "factors": {
            "accident_hotspot": {
                "score": round(accident_score),
                "message": f"{accident_count} accidents reported." if accident_count > 0 else "No historical accidents nearby."
            },
            "weather": {
                "score": round(weather_score),
                "description": weather_data['description'] if weather_data else "Not available",
            },
            "road_condition": {
                "score": round(road_condition_score),
                "message": road_condition_message
            },
            "current_speed": {
                "score": round(speed_score),
                "message": speed_message
            }
        }
    }

    return jsonify(response)


@api.route("/weather-forecast")
def weather_forecast():
    try:
        lat = float(request.args.get('lat'))
        lon = float(request.args.get('lon'))
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid or missing lat, lon, or speed parameters"}), 400

    return jsonify(get_weather_forecast(lat, lon))
