# Live Info App 🌦️💱

A command-line app that gives live weather and currency information from the internet.
Built with Python as part of my Cloud & AI learning journey.

## Features
- Live weather for any city in the world (e.g. Yaounde, Berlin, London, New Delhi): temperature and wind speed
- Live currency conversion between currency codes (e.g. XAF, EUR, USD, GBP)
- Uses two free web APIs: Open-Meteo (weather) and open.er-api.com (exchange rates)
- Saves your search history in a JSON file, so it is kept between runs
- Friendly messages instead of crashes: no internet, unknown city or currency, wrong amount

## How to run
1. Install Python 3
2. Install the requests package: `pip install requests`
3. Make sure you are connected to the internet
4. Run: `python weather_currency_app.py`

## What I learned
Calling web APIs with requests, reading nested JSON data, Python functions, loops,
saving and loading JSON files, and error handling with try/except.