# Project 05: Weather App with Live OpenWeather API

## Description
A Python-based weather application that fetches real-time weather information and five-day forecasts for different cities using the OpenWeather API.

## Features
- Fetches live weather information for any supported city.
- Displays temperature in Celsius.
- Shows humidity percentage.
- Displays weather descriptions.
- Shows wind speed.
- Provides a five-day weather forecast.
- Handles invalid city names.
- Handles API and network errors.
- Allows users to check multiple cities.

## Technologies Used
- Python
- Requests
- OpenWeather API
- JSON
- Python-dotenv

## Project Files
- `weather.py` – Main Python application.
- `.env` – Stores the private OpenWeather API key.
- `.gitignore` – Prevents secret files from being uploaded.
- `README.md` – Project documentation.

## Installation

Install the required libraries:

```bash
pip install requests python-dotenv
```

## API Key Setup

1. Create a free account at https://openweathermap.org/
2. Generate an API key.
3. Create a `.env` file in the project folder.
4. Add your API key:

```text
OPENWEATHER_KEY=your_api_key_here
```

**Important:** Never upload your `.env` file or expose your API key publicly.

## How to Run

Open the terminal in the project folder and execute:

```bash
python weather.py
```

Enter a city name to view its current weather and five-day forecast.

Press Enter without entering a city to exit.

## Testing
The application was tested with:
- Bengaluru
- Mumbai
- Delhi
- London
- New York

An invalid city name was also tested to verify error handling.

## API Used
OpenWeather Current Weather API and 5 Day / 3 Hour Forecast API.

https://openweathermap.org/api

## Security
- API key is stored in a `.env` file.
- `.env` is excluded using `.gitignore`.
- API requests use a 10-second timeout.
- Network and invalid-city errors are handled.

## Conclusion
This project demonstrates how Python can connect to a real-world REST API, process JSON responses, handle errors, and display live weather information.