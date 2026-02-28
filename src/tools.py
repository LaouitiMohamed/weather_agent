"""Weather tools for the LangChain agent."""

import requests
from typing import Optional


def get_weather_tunisia(city: Optional[str] = "Tunis") -> str:
    """
    Get current weather information for a city in Tunisia.
    
    Args:
        city: City name in Tunisia (default: Tunis)
    
    Returns:
        Weather information as a string
    """
    try:
        # Using Open-Meteo API (free, no API key required)
        # Tunisia coordinates approximation
        cities_coords = {
            "tunis": (36.8, 10.2),
            "sfax": (34.74, 10.76),
            "sousse": (35.83, 10.63),
            "gabes": (33.88, 10.11),
            "djerba": (33.91, 10.25),
        }
        
        city_lower = city.lower()
        if city_lower not in cities_coords:
            return f"Sorry, I don't have data for {city}. Available cities: Tunis, Sfax, Sousse, Gabes, Djerba"
        
        lat, lon = cities_coords[city_lower]
        
        # Open-Meteo free weather API
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": lat,
            "longitude": lon,
            "current": "temperature_2m,weather_code,wind_speed_10m,relative_humidity_2m",
            "timezone": "Africa/Tunis"
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        current = data.get("current", {})
        
        # Format weather response
        weather_info = f"""
🇹🇳 Weather in {city.title()}, Tunisia:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Temperature: {current.get('temperature_2m', 'N/A')}°C
Weather: {_get_weather_description(current.get('weather_code', 0))}
Wind Speed: {current.get('wind_speed_10m', 'N/A')} km/h
Humidity: {current.get('relative_humidity_2m', 'N/A')}%
Timezone: {data.get('timezone', 'Africa/Tunis')}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        return weather_info
        
    except requests.exceptions.RequestException as e:
        return f"Error fetching weather data: {str(e)}"
    except Exception as e:
        return f"Unexpected error: {str(e)}"


def _get_weather_description(code: int) -> str:
    """Convert WMO weather code to description."""
    weather_codes = {
        0: "Clear Sky ☀️",
        1: "Mainly Clear 🌤️",
        2: "Partly Cloudy 🌥️",
        3: "Overcast ☁️",
        45: "Foggy 🌫️",
        48: "Deposit Fog",
        51: "Light Drizzle 🌧️",
        53: "Moderate Drizzle 🌧️",
        55: "Heavy Drizzle 🌧️",
        61: "Slight Rain 🌧️",
        63: "Moderate Rain 🌧️",
        65: "Heavy Rain ⛈️",
        71: "Slight Snow ❄️",
        73: "Moderate Snow ❄️",
        75: "Heavy Snow ❄️",
        77: "Snow Grains ❄️",
        80: "Slight Rain Showers 🌧️",
        81: "Moderate Rain Showers 🌧️",
        82: "Violent Rain Showers ⛈️",
        85: "Slight Snow Showers ❄️",
        86: "Heavy Snow Showers ❄️",
        95: "Thunderstorm ⛈️",
        96: "Thunderstorm with Hail ⛈️",
        99: "Thunderstorm with Hail ⛈️"
    }
    return weather_codes.get(code, f"Code {code}")


def get_weather_overview_tunisia() -> str:
    """
    Get a general weather overview for Tunisia.
    
    Returns:
        Overview of weather across Tunisia
    """
    return get_weather_tunisia("Tunis")
