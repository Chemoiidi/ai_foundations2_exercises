import requests

city = "Kapchorwa"

url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    city_name = data["results"][0]["name"]
    country_name = data["results"][0]["country"]
    time_zone = data["results"][0]["timezone"]
    population = data["results"][0]["population"]
    latitude = data["results"][0]["latitude"]
    longitude = data["results"][0]["longitude"]
    longitude = data["results"][0]["longitude"]

    print("="*20)
    print(f"City name: {city_name}")
    print(f"Country name: {country_name}")
    print(f"Time zone: {time_zone}")
    print(f"Population: {population}")
    print(f"Latitude: {latitude}")
    print(f"Longitude: {longitude}")
    print("="*20)
else:
    print(f"Search failed. {response.status_code}")