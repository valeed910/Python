# Imports requests to download webpage data.
import requests
# Imports BeautifulSoup to analyze or read and extract HTML elements.
from bs4 import BeautifulSoup

# Get website URL
url = input("Enter website URL: ")

try:
    # Send request to website
    response = requests.get(url, timeout=10)

    # Check if request was successful
    response.raise_for_status()

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Find headings
    headings = soup.find_all(["h1", "h2", "h3"])

    print("\n------ Web Scraper ------")

    # Display headings
    for heading in headings:
        text = heading.get_text(strip=True)  # strip=True removes unnecessary spaces.

        if text:
            print(text)

except requests.exceptions.RequestException as e:
    print("Error:", e)
    
    # The Requests and BeautifulSoup libraries are used to create a simple web scraper. The program first asks the user for a website URL and sends an HTTP GET request using requests.get(). The raise_for_status() method checks whether the request was successful. The returned HTML is then passed to BeautifulSoup, which parses the webpage and makes its elements searchable. The program uses find_all() to locate all <h1>, <h2>, and <h3> heading elements. A for loop processes each heading, while get_text() extracts its readable text. The extracted headings are displayed in the terminal. A try-except block handles network and HTTP-related errors, making the program more reliable.