import requests

# Enter your API key
API_KEY = "b325ba521867b7a8c24abb4b"

# User input
from_currency = input("From Currency (e.g., INR): ").upper()
to_currency = input("To Currency (e.g., USD): ").upper()
amount = float(input("Enter Amount: "))

# API URL
url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{from_currency}"

try:
    # Send request
    response = requests.get(url)

    # Convert to JSON
    data = response.json()

    # Check API status
    if data["result"] == "success":

        # Get exchange rate
        rate = data["conversion_rates"][to_currency]

        # Convert amount
        converted = amount * rate

        print("\n------ Currency Converter ------")
        print("From Currency :", from_currency)
        print("To Currency   :", to_currency)
        print("Amount        :", amount)
        print("Exchange Rate :", rate)
        print("Converted     :", round(converted, 2), to_currency)

    else:
        print("Invalid currency or API key!")

except requests.exceptions.RequestException:
    print("Network Error!")