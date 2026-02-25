import os
import requests
import time
from dotenv import load_dotenv
load_dotenv()
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

weather_cache = {}
country_cache = {}

def main():
    user_city = input("Enter a city: ")
    try:
        weather_data = get_weather_data(user_city)
        time.sleep(0.5)
        country_code = weather_data.get('sys', {}).get('country')
        if not country_code:
            print("Data Error: Could not find country code.")
            return
        country_data = get_country_info(country_code)
        display_results(user_city, weather_data, country_data)
    except requests.exceptions.Timeout:
        print("Connection Error: The request timed out.")
    except requests.exceptions.RequestException:
        print("Connection Error: A network issue occurred.")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception:
        print("An unexpected error occurred.")


def display_results(user_city, weather_data, country_data):
    temp = weather_data.get('main', {}).get('temp', 'N/A')
    conditions = weather_data.get('weather', [{}])[0].get('description', 'N/A').title()
    humidity = weather_data.get('main', {}).get('humidity', 'N/A')
    wind_speed = weather_data.get('wind', {}).get('speed', 'N/A')
    country_name = country_data.get('name', {}).get('official', 'N/A')
    capital = country_data.get('capital', ['N/A'])[0]
    population = country_data.get('population', 'N/A')
    languages_dict = country_data.get('languages', {})
    if languages_dict:
        languages = ", ".join(list(languages_dict.values()))
    else:
        languages = "N/A"
    currencies_dict = country_data.get('currencies', {})
    if currencies_dict:
        currency_info = list(currencies_dict.values())[0]
        currency_name = currency_info.get('name', 'N/A')
        currency_symbol = currency_info.get('symbol', 'N/A')
    else:
        currency_name = 'N/A'
        currency_symbol = 'N/A'

    print()
    print(f"{user_city}, {country_name}")
    print()
    print(f"Weather:")
    print(f"Temperature: {int(temp)}°F")
    print(f"Conditions: {conditions}")
    print(f"Humidity: {humidity}%")
    print(f"Wind Speed: {wind_speed}")
    print()
    print(f"Country Info:")
    print(f"Capital: {capital}")
    print(f"Population: {population:,}")
    print(f"Languages: {languages}")
    print(f"Currency: {currency_name} ({currency_symbol})")


def get_weather_data(city):
    if city in weather_cache:
        print("[cached]")
        return weather_cache[city]

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": WEATHER_API_KEY,
        "units": "imperial"
    }

    response = requests.get(url, params=params, timeout=5)
    if response.status_code == 404:
        raise ValueError("City not found.")
    if response.status_code == 401:
        raise ValueError("API key missing or invalid.")
    response.raise_for_status()
    data = response.json()
    #Chaching the info
    weather_cache[city] = data
    return data

def get_country_info(country_code):
    if country_code in country_cache:
        print("[cached]")
        return country_cache[country_code]

    url = f"https://restcountries.com/v3.1/alpha/{country_code}"
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    data = response.json()[0]
    #Cache the info
    country_cache[country_code] = data
    return data

if __name__ == "__main__":
    main()