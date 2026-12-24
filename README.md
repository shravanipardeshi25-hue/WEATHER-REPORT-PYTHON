# WEATHER-REPORT-PYTHON
Python-based Weather Report Application using the free Open-Meteo Public API. Fetches current weather and daily forecasts for any city with proper error handling.
🌦️ Weather Report Application Using Python

A Python-based Weather Report Application that fetches real-time weather information and today's forecast for any city using the free Open-Meteo Public API.

This project demonstrates API integration, JSON data handling, exception handling, Python functions, and command-line application development.

---

📌 Project Overview

The Weather Report Application allows users to enter the name of any city and retrieve its weather information.

It uses two Open-Meteo services:

- Geocoding API: Finds the geographical coordinates of a city.
- Weather Forecast API: Fetches current weather conditions and today's forecast.

The application does not require an API key.

✨ Features

- Search weather information for any city.
- Retrieve city coordinates using the Geocoding API.
- Display current temperature.
- Display weather conditions.
- Display relative humidity.
- Display current wind speed.
- Show today's minimum and maximum temperatures.
- Show the probability of rain.
- Display maximum wind speed.
- Convert weather codes into readable descriptions.
- Handle invalid city names.
- Handle internet connection errors.
- Handle API timeout errors.
- Handle invalid JSON responses.
- Support offline testing using saved responses.

🛠️ Technologies Used

Technology| Purpose
Python| Main programming language
Requests| Sending HTTP requests
Open-Meteo API| Weather information
JSON| Handling API responses
Dataclasses| Storing location information
Argparse| Command-line arguments

📂 Project Structure

Weather-Report-Python/
│
├── data/
│   └── saved/
│
├── weather.py
├── check.py
├── offline.py
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE

⚙️ Installation and Setup

1. Clone the Repository

git clone https://github.com/YOUR-USERNAME/Weather-Report-Python.git

2. Open the Project Folder

cd Weather-Report-Python

3. Install Dependencies

python -m pip install -r requirements.txt

4. Run the Application

python weather.py Pune

▶️ Usage Examples

Search for Pune

python weather.py Pune

Search for Leh, India

python weather.py "Leh, India"

Enter a City Manually

python weather.py

The application will ask:

City:

Enter your desired city name.

Run in Offline Mode

python weather.py Pune --saved data/saved

Offline mode uses saved responses instead of accessing the internet.

🌐 APIs Used

1. Open-Meteo Geocoding API

Endpoint:

https://geocoding-api.open-meteo.com/v1/search

Purpose:

- Search for a city.
- Retrieve latitude and longitude.
- Retrieve state and country information.

2. Open-Meteo Forecast API

Endpoint:

https://api.open-meteo.com/v1/forecast

Purpose:

- Retrieve current weather.
- Retrieve temperature and humidity.
- Retrieve wind speed.
- Retrieve today's minimum and maximum temperatures.
- Retrieve precipitation probability.

Official website: https://open-meteo.com/

🧪 Testing

The project includes a provided automated test file.

Run:

python check.py

The tests check the implementation of the five main tasks:

1. "get_json()" – API requests and error handling.
2. "find_place()" – City search and geocoding.
3. "get_forecast()" – Current weather and daily forecast.
4. "make_report()" – Readable weather report generation.
5. "weather_for()" – Integration of all functions.

📊 Sample Output

The following is an illustrative example of the report format:

========================================
             WEATHER REPORT
========================================

Location: Pune, Maharashtra, India
Date: YYYY-MM-DD

CURRENT WEATHER
----------------------------------------
Temperature: 27.0 °C
Conditions: partly cloudy
Humidity: 55%
Wind Speed: 10 km/h

TODAY'S FORECAST
----------------------------------------
Minimum Temperature: 20.0 °C
Maximum Temperature: 29.0 °C
Chance of Rain: 10%
Maximum Wind Speed: 15 km/h
Expected Conditions: partly cloudy

========================================
          HAVE A NICE DAY!
========================================

Note: The values above are examples. Actual results depend on the API response.

⚠️ Error Handling

The application handles:

- Empty city names.
- Unknown cities.
- Network connection failures.
- Request timeouts.
- Unsuccessful HTTP responses.
- Invalid JSON responses.
- Missing forecast information.

Errors are displayed in readable messages instead of exposing unnecessary Python tracebacks.

🔐 API Key

This project uses the free Open-Meteo API and does not require an API key.

🎯 Learning Outcomes

Through this project, I practised:

- Working with public REST APIs.
- Sending HTTP requests using Python.
- Processing JSON responses.
- Handling exceptions.
- Using Python functions and dataclasses.
- Working with command-line arguments.
- Writing modular and reusable code.
- Testing applications using automated tests.

🚀 Future Improvements

- Add a graphical user interface.
- Display a five-day weather forecast.
- Add weather icons.
- Save favourite cities.
- Add weather charts.
- Create a web-based weather dashboard.

👩‍💻 Author

YOUR NAME

GitHub: https://github.com/YOUR-USERNAME

---

⭐ If you find this project useful, consider giving the repository a star!

Project: Weather Report Application Using Python
API: Open-Meteo
Language: Python
