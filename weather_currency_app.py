import requests

import json

def get_weather(city):
    geo = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1").json()
    place = geo["results"][0]
    lat = place["latitude"]
    lon = place["longitude"]
    weather = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,wind_speed_10m").json()
    temp = weather["current"]["temperature_2m"]
    wind = weather["current"]["wind_speed_10m"]
    return f"{place['name']}, {place['country']}: {temp}°C, wind {wind} km/h"

def convert(amount, from_code, to_code):
    data = requests.get(f"https://open.er-api.com/v6/latest/{from_code}").json()
    rate = data["rates"][to_code]
    result = round(amount * rate, 2)
    return f"{amount} {from_code} = {result} {to_code}"

def load_history():
    try:
        with open("history.json", "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_history(history):
    with open("history.json", "w") as file:
        json.dump(history, file, indent=4)
history = load_history()

while True:
    print("\n=== Live Info App ===")
    print("1. Weather in a city")
    print("2. Convert currency")
    print("3. Show my search history")
    print("4. Quit")
    choice = input("Choose 1-4: ")

    if choice == "1":
        city = input("Which city? ")
        try:
            result = get_weather(city)
            print(result)
            history.append(result)
            save_history(history)
        except requests.exceptions.ConnectionError:
            print("No internet connection. Please try again.")
        except KeyError:
            print("City not found. Check the spelling.")
    elif choice == "2":
        try:
            amount = float(input("Amount: "))
            from_code = input("From (e.g. XAF, EUR, USD): ").upper()
            to_code = input("To (e.g. XAF, EUR, USD): ").upper()
            result = convert(amount, from_code, to_code)
            print(result)
            history.append(result)
            save_history(history)
        except requests.exceptions.ConnectionError:
            print("No internet connection. Please try again.")
        except KeyError:
            print("Unknown currency code. Try XAF, EUR, USD, GBP...")
        except ValueError:
            print("Please type a number for the amount.")
    elif choice == "3":
        if len(history) == 0:
            print("No searches yet.")
        else:
            for item in history:
                print("-", item)
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Please type 1, 2, 3 or 4.")
