import os
import requests
from dotenv import load_dotenv
from datetime import datetime

# Load API key
load_dotenv()
API_KEY = os.getenv("OWM_API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city, units):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": units
    }

    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if response.status_code != 200:
            print("Error:", data.get("message", "Something went wrong"))
            return None

        return data

    except:
        print("Network error")
        return None


def show_weather(data, unit_symbol):
    city = data["name"]
    country = data["sys"]["country"]
    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    desc = data["weather"][0]["description"]
    wind = data["wind"]["speed"]

    sunrise = datetime.fromtimestamp(data["sys"]["sunrise"])
    sunset = datetime.fromtimestamp(data["sys"]["sunset"])

    print("\n----- WEATHER -----")
    print("Location:", city, country)
    print("Temperature:", temp, unit_symbol)
    print("Condition:", desc)
    print("Humidity:", humidity, "%")
    print("Wind:", wind)
    print("Sunrise:", sunrise.strftime("%H:%M:%S"))
    print("Sunset:", sunset.strftime("%H:%M:%S"))
    print("-------------------")


def main():
    if not API_KEY:
        print("No API key found")
        return

    while True:
        city = input("\nEnter city (or exit): ")

        if city.lower() == "exit":
            break

        unit_choice = input("1 = Celsius, 2 = Fahrenheit: ")

        if unit_choice == "1":
            units = "metric"
            symbol = "°C"
        else:
            units = "imperial"
            symbol = "°F"

        data = get_weather(city, units)

        if data:
            show_weather(data, symbol)


main()