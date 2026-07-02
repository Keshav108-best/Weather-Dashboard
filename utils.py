def get_weather_icon(condition):
    condition = condition.lower()

    if "clear" in condition:
        return "☀️"

    elif "cloud" in condition:
        return "☁️"

    elif "rain" in condition:
        return "🌧️"

    elif "snow" in condition:
        return "❄️"

    elif "thunder" in condition:
        return "⛈️"

    elif "mist" in condition or "fog" in condition:
        return "🌫️"

    else:
        return "🌍"


def format_visibility(visibility):
    return f"{visibility /1000:.1f}km"
