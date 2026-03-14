import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

while True:
    city = input("Enter a city name/type 'quit' to exit: ")

    if city.lower() == 'quit': 
        break
    else:
        request_url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(request_url)

        if response.status_code == 200:
            data = response.json() 

            if response.status_code == 200:
                data = response.json()

                city_name = data["name"]
                temp = data["main"]["temp"]
                feels_like = data["main"]["feels_like"]

                description = data["weather"][0]["description"]
                
                print(f"\n--- Weather in {city_name} ---")
                print(f"Temperature: {temp}°C (Feels like {feels_like}°C)")
                print(f"Conditions:  {description.capitalize()}\n")

        else:
            print("Error! Could not fetch the weather. Status Code:", response.status_code)