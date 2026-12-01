
import os
import requests
from dotenv import load_dotenv
from collections import defaultdict

# Load API key from .env file
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_KEY")

# OpenWeather API URLs
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"


# Fetch current weather
def get_weather(city):
    if not API_KEY:
        print("API key not found. Check your .env file.")
        return None

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            WEATHER_URL,
            params=params,
            timeout=10
        )

        if response.status_code == 404:
            print("City not found. Please try another city.")
            return None

        if response.status_code == 401:
            print("Invalid API key or key not activated yet.")
            return None

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException:
        print("Network problem. Check your internet connection.")
        return None


# Display current weather
def display_weather(data):
    if not data:
        return

    city = data.get("name", "Unknown")
    country = data.get("sys", {}).get("country", "Unknown")

    main = data.get("main", {})
    weather = data.get("weather", [{}])[0]
    wind = data.get("wind", {})

    temperature = main.get("temp", "N/A")
    humidity = main.get("humidity", "N/A")
    description = weather.get("description", "N/A")
    wind_speed = wind.get("speed", "N/A")

    print("\n========== WEATHER REPORT ==========")
    print(f"City: {city}, {country}")
    print(f"Temperature: {temperature} °C")
    print(f"Humidity: {humidity}%")
    print(f"Weather: {description}")
    print(f"Wind Speed: {wind_speed} m/s")
    print("====================================")


# Fetch five-day forecast
def get_forecast(city):
    if not API_KEY:
        print("API key not found. Check your .env file.")
        return None

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            FORECAST_URL,
            params=params,
            timeout=10
        )

        if response.status_code == 404:
            print("Forecast city not found.")
            return None

        if response.status_code == 401:
            print("Invalid API key.")
            return None

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException:
        print("Could not fetch forecast. Check your connection.")
        return None


# Display five-day forecast
def display_forecast(data):
    if not data:
        return

    daily_forecasts = defaultdict(list)

    for item in data.get("list", []):
        date = item.get("dt_txt", "").split(" ")[0]

        if date:
            daily_forecasts[date].append(item)

    print("\n========== FIVE-DAY FORECAST ==========")
    print(f"{'Date':<15}{'Temp':<12}{'Description'}")
    print("-" * 48)

    for date, entries in list(daily_forecasts.items())[:5]:

        # Select forecast closest to 12:00 noon
        selected = min(
            entries,
            key=lambda item: abs(
                int(item["dt_txt"][11:13]) - 12
            )
        )

        temperature = selected.get("main", {}).get("temp", "N/A")
        description = selected.get("weather", [{}])[0].get(
            "description", "N/A"
        )

        print(f"{date:<15}{str(temperature) + ' °C':<12}{description}")

    print("=" * 48)


# Main application
def main():
    print("\n🌦️ WELCOME TO WEATHER APP 🌦️")

    while True:
        city = input(
            "\nEnter city name (or press Enter to exit): "
        ).strip()

        if not city:
            print("Thank you for using Weather App!")
            break

        weather_data = get_weather(city)

        if weather_data:
            display_weather(weather_data)

            forecast_data = get_forecast(city)

            if forecast_data:
                display_forecast(forecast_data)


if __name__ == "__main__":
    main()
