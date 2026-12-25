import requests

# Get URL from user
long_url = input("Enter Long URL: ")

# TinyURL API
url = f"https://tinyurl.com/api-create.php?url={long_url}"

try:
    # Send request
    response = requests.get(url)

    # Check response
    if response.status_code == 200:
        print("\n------ URL Shortener ------")
        print("Original URL :", long_url)
        print("Short URL    :", response.text)
    else:
        print("Failed to shorten URL.")

except requests.exceptions.RequestException:
    print("Network Error!")