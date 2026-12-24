"""
weather.py: Today's weather for any city using the free Open-Meteo service.

Usage:
    python weather.py Pune
    python weather.py "Leh, India"
    python weather.py
    python weather.py Pune --saved data/saved
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from datetime import date

import requests

from offline import saved_answers


GEOCODING_URL = 'https://geocoding-api.open-meteo.com/v1/search'
FORECAST_URL = 'https://api.open-meteo.com/v1/forecast'

TIMEOUT = 10

CURRENT = [
    'temperature_2m',
    'relative_humidity_2m',
    'wind_speed_10m',
    'weather_code'
]

DAILY = [
    'temperature_2m_max',
    'temperature_2m_min',
    'precipitation_probability_max',
    'wind_speed_10m_max',
    'weather_code'
]


# WMO weather codes

WEATHER_CODES = {
    0: 'clear sky',
    1: 'mainly clear',
    2: 'partly cloudy',
    3: 'overcast',
    45: 'fog',
    48: 'depositing rime fog',
    51: 'light drizzle',
    53: 'moderate drizzle',
    55: 'dense drizzle',
    56: 'light freezing drizzle',
    57: 'dense freezing drizzle',
    61: 'slight rain',
    63: 'moderate rain',
    65: 'heavy rain',
    66: 'light freezing rain',
    67: 'heavy freezing rain',
    71: 'slight snowfall',
    73: 'moderate snowfall',
    75: 'heavy snowfall',
    77: 'snow grains',
    80: 'slight rain showers',
    81: 'moderate rain showers',
    82: 'violent rain showers',
    85: 'slight snow showers',
    86: 'heavy snow showers',
    95: 'thunderstorm',
    96: 'thunderstorm with slight hail',
    97: 'heavy thunderstorm',
    99: 'thunderstorm with heavy hail'
}


class WeatherError(Exception):
    """A problem to tell the user in plain words instead of a traceback."""


@dataclass
class Place:
    name: str
    region: str
    country: str
    latitude: float
    longitude: float

    def label(self) -> str:
        """Return the place name with region and country."""
        return ', '.join(
            part for part in (self.name, self.region, self.country)
            if part
        )


def describe(code) -> str:
    """Convert a weather code into words."""
    return WEATHER_CODES.get(code, f'weather code {code}')


# ------------------------------------------------------------
# TODO 1: Get JSON data from the API
# ------------------------------------------------------------

def get_json(url: str, params: dict, get=requests.get) -> dict:
    """Ask the API for data and safely return its JSON response."""

    try:
        response = get(url, params=params, timeout=TIMEOUT)

    except requests.Timeout:
        raise WeatherError(
            f'The weather service did not answer within {TIMEOUT} seconds. '
            'Please try again.'
        )

    except requests.RequestException:
        raise WeatherError(
            'Could not reach the weather service. Check your internet connection.'
        )

    if response.status_code != 200:

        # Open-Meteo includes the actual error message in its JSON response.
        try:
            error_data = response.json()
        except (ValueError, TypeError):
            error_data = {}

        if isinstance(error_data, dict) and error_data.get('reason'):
            message = error_data['reason']
        else:
            message = (
                getattr(response, 'reason', None)
                or str(response.status_code)
            )

        raise WeatherError(str(message))

    try:
        data = response.json()

    except ValueError:
        raise WeatherError(
            'The weather service sent an answer that is not JSON.'
        )

    if not isinstance(data, dict):
        raise WeatherError(
            'The weather service sent an answer that is not JSON.'
        )

    return data


# ------------------------------------------------------------
# TODO 2: Find the city using the Geocoding API
# ------------------------------------------------------------

def find_place(name: str, get=requests.get) -> Place:
    """
    Search for a city and return its location information.
    """

    name = name.strip()

    if not name:
        raise WeatherError('Please type a city name.')

    params = {
        'name': name,
        'count': 1,
        'language': 'en',
        'format': 'json'
    }

    data = get_json(
        GEOCODING_URL,
        params,
        get
    )

    results = data.get('results', [])

    if not results:
        raise WeatherError(
            f"No place called '{name}' was found. "
            'Check the spelling, or add the country: Pune, India.'
        )

    result = results[0]

    try:
        place = Place(
            name=result['name'],
            region=result.get('admin1', '') or '',
            country=result.get('country', '') or '',
            latitude=float(result['latitude']),
            longitude=float(result['longitude'])
        )

    except (KeyError, TypeError, ValueError):
        raise WeatherError(
            'The location service returned invalid place information.'
        )

    return place


# ------------------------------------------------------------
# TODO 3: Get the current weather and daily forecast
# ------------------------------------------------------------

def get_forecast(place: Place, get=requests.get) -> dict:
    """
    Request current weather and today's forecast.
    """

    params = {
        'latitude': place.latitude,
        'longitude': place.longitude,
        'current': ','.join(CURRENT),
        'daily': ','.join(DAILY),
        'forecast_days': 1,
        'timezone': 'auto'
    }

    data = get_json(
        FORECAST_URL,
        params,
        get
    )

    if 'current' not in data:
        raise WeatherError(
            'The weather service did not provide current weather data.'
        )

    if 'daily' not in data:
        raise WeatherError(
            'The weather service did not provide daily forecast data.'
        )

    return data


# ------------------------------------------------------------
# TODO 4: Create the readable weather report
# ------------------------------------------------------------

def make_report(place: Place, data: dict) -> str:
    """Create a readable weather report using API values and units."""

    current = data['current']
    daily = data['daily']

    current_units = data.get('current_units', {})
    daily_units = data.get('daily_units', {})

    def format_value(value, unit):
        """Format a value with the correct unit."""

        if value is None:
            return 'not available'

        if not unit:
            return str(value)

        # Percentage must be displayed as 5%, not 5 %.
        if unit == '%':
            return f'{value}%'

        return f'{value} {unit}'

    def get_daily_value(key):
        """Get the first value from a daily forecast list."""

        values = daily.get(key)

        if not isinstance(values, list) or not values:
            return None

        return values[0]

    # Current weather details

    temperature = format_value(
        current.get('temperature_2m'),
        current_units.get('temperature_2m', '')
    )

    humidity = format_value(
        current.get('relative_humidity_2m'),
        current_units.get('relative_humidity_2m', '')
    )

    wind = format_value(
        current.get('wind_speed_10m'),
        current_units.get('wind_speed_10m', '')
    )

    weather_code = current.get('weather_code')

    if weather_code is None:
        conditions = 'not available'
    else:
        conditions = describe(weather_code)

    # Today's forecast details

    minimum = format_value(
        get_daily_value('temperature_2m_min'),
        daily_units.get('temperature_2m_min', '')
    )

    maximum = format_value(
        get_daily_value('temperature_2m_max'),
        daily_units.get('temperature_2m_max', '')
    )

    rain = format_value(
        get_daily_value('precipitation_probability_max'),
        daily_units.get('precipitation_probability_max', '')
    )

    max_wind = format_value(
        get_daily_value('wind_speed_10m_max'),
        daily_units.get('wind_speed_10m_max', '')
    )

    daily_code = get_daily_value('weather_code')

    if daily_code is None:
        daily_conditions = 'not available'
    else:
        daily_conditions = describe(daily_code)

    # Get the forecast date

    forecast_dates = daily.get('time', [])

    if isinstance(forecast_dates, list) and forecast_dates:
        report_date = forecast_dates[0]
    else:
        report_date = date.today().isoformat()

    # Generate the final report

    report = f"""
========================================
             WEATHER REPORT
========================================

Location: {place.label()}
Date: {report_date}

CURRENT WEATHER
----------------------------------------
Temperature: {temperature}
Conditions: {conditions}
Humidity: {humidity}
Wind Speed: {wind}

TODAY'S FORECAST
----------------------------------------
Minimum Temperature: {minimum}
Maximum Temperature: {maximum}
Chance of Rain: {rain}
Maximum Wind Speed: {max_wind}
Expected Conditions: {daily_conditions}

========================================
          HAVE A NICE DAY!
========================================
"""

    return report.strip()
# ------------------------------------------------------------
# TODO 5: Connect all functions
# ------------------------------------------------------------

def weather_for(name: str, get=requests.get) -> str:
    """
    Find the place, fetch its forecast and return the report.
    """

    place = find_place(name, get)

    forecast = get_forecast(place, get)

    report = make_report(place, forecast)

    return report


# ------------------------------------------------------------
# Main program
# ------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:

    parser = argparse.ArgumentParser(
        description="Today's weather for a city, from Open-Meteo."
    )

    parser.add_argument(
        'city',
        nargs='*',
        help='the city, such as Pune or "Leh, India"'
    )

    parser.add_argument(
        '--saved',
        metavar='FOLDER',
        help='answer from saved files instead of the internet'
    )

    args = parser.parse_args(argv)

    try:
        name = ' '.join(args.city) or input('City: ')

        get = (
            saved_answers(args.saved)
            if args.saved
            else requests.get
        )

        print(weather_for(name, get))

    except WeatherError as err:
        print(f'Sorry: {err}')
        return 1

    except (EOFError, KeyboardInterrupt):
        print()
        return 1

    return 0


if __name__ == '__main__':
    sys.exit(main())