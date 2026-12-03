import os
import requests
from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv("WEATHER_MONITOR_API_KEY")
city = "Lagos"
url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"
response = requests.get(url)
# print(response.status_code)

if response.status_code == 200:
    data = response.json()
    temp = data["current"]["temp_c"]
    condition = data["current"]["condition"]["text"]
    print(f"Lagos weather: {temp} ℃ and {condition}.")
    limit = 25.0
    if temp > limit:
        print("Alarm: High temperature detected!")
    else:
        print("Temperature is normal.")