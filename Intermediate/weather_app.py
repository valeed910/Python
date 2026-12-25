
# Imports the requests library to communicate with the API.
import requests

# Enter your API key
API_KEY="cfe5dcf216cbc705e79d448226a0ca5d"

# Ask user for city name
city = input("Enter city name: ")

# API URL
# Creates the API request URL.
# q={city} → city name.
# appid → API key.
# units=metric → returns temperature in Celsius.
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

try:
    # Send request
    response = requests.get(url)
    print(response.status_code)
    print(response.text)
    # Convert response to JSON
    data = response.json()

    # Check if city exists, Checks whether the API found the requested city.
    if data["cod"] != 200:
        print("City not found!")
    else:
        # Extract weather information
        city_name = data["name"]
        country = data["sys"]["country"]
        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        weather = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]

        # Display results
        print("\n------ Weather Report ------")
        print("City         :", city_name)
        print("Country      :", country)
        print("Temperature  :", temperature, "°C")
        print("Feels Like   :", feels_like, "°C")
        print("Humidity     :", humidity, "%")
        print("Pressure     :", pressure, "hPa")
        print("Weather      :", weather.title())
        print("Wind Speed   :", wind_speed, "m/s")

except requests.exceptions.RequestException: # Runs if there is an internet or connection problem.
    print("Network Error! Please check your internet connection.")