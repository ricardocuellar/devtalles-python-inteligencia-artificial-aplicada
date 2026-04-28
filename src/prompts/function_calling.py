
import json
from src.helpers.ai_client import call_ai

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Obtiene el clima actual de una ciudad. Usar cuando el usuario pregunta por el tiempo o clima",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "El nombre de la ciudad, ej: 'Madrid' o 'Mexico City'"
                    },
                    "unit": {
                        "type": "string",
                        "enum": ["celsius", "fahrenheit"],
                        "description": "Unidad de temperatura"
                    }
                },
                "required": ["city"]  # Campos obligatorios
            }
        }
    }
]


def get_weather(city: str, unit: str = "celsius") -> dict:
    """Obtener clima"""

    simulated_data = {
        "madrid": {"temperature": 18, "wind_speed": 10.2},
        "mexico city": {"temperature": 22, "wind_speed": 1.0},
        "london": {"temperature": 12, "wind_speed": 2.0},
    }

    city_lower = city.lower()
    weather_data = simulated_data.get(
        city_lower,
        {"temperature": 20, "wind_speed": 1.0}
    )

    temp = weather_data["temperature"]
    if unit == "fahrenheit":
        temp = (temp * 9/5) + 32

    return {
        "city": city,
        "temperature": f"{temp}˚{'C' if unit == 'celsius' else 'F'}",
        "wind_speed": f"{weather_data.get('wind_speed', 0)} km/h"
    }
