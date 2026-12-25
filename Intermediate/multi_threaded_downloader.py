import os
# run multiple tasks concurrently using threads. This is what allows multiple files to download at the exact same time.
import threading
# Imports a specific tool from Python's URL parsing library to break down a web address (e.g., extracting just the filename from a long URL path).
from urllib.parse import urlparse
# A popular third-party Python library used to send HTTP requests
import requests

def get_filename_from_url(url):
    """Extracts the filename from the URL, or provides a default if none is found."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    # Fallback filename if URL ends with a slash or has no filename extension
    if not filename:
        filename = "downloaded_file"

    return filename

def download_file(url, output_folder):
    """Downloads a single file from a given URL and saves it to the output folder."""
    filename = get_filename_from_url(url)
    filepath = os.path.join(output_folder, filename) # Combines the folder path and the filename

    print(f"[START] Starting download: {filename}")

    try:
        # Send HTTP GET request with a 10-second timeout
        # stream=True allows us to stream large files without loading them completely into RAM
        response = requests.get(url, stream=True, timeout=10)

        # Raise an error if the HTTP status code indicates a failure (e.g., 404, 500)
        response.raise_for_status()

        # Open the target file in binary write mode ('wb')
        with open(filepath, "wb") as file:
            # Read the response content in chunks of 8KB (8192 bytes)
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:  # Filter out keep-alive new chunks
                    file.write(chunk)

        print(f"[SUCCESS] Finished: {filename} -> Saved to {filepath}")

    except requests.exceptions.MissingSchema:
        print(f"[ERROR] Invalid URL format for: {url}")
    except requests.exceptions.ConnectionError:
        print(f"[ERROR] Connection failed for: {url}")
    except requests.exceptions.Timeout:
        print(f"[ERROR] Request timed out for: {url}")
    except requests.exceptions.HTTPError as err:
        print(f"[ERROR] HTTP Error for {url}: {err}")
    except Exception as err:
        print(f"[ERROR] Failed to download {url}: {err}")

def main():
    print("=== Multi-threaded File Downloader ===")

    # 1. Ask user for destination folder
    output_folder = input("Enter output folder path: ").strip()
    if not output_folder:
        output_folder = "downloads"

    # Create directory if it doesn't exist
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        print(f"Created folder: {output_folder}")

    # 2. Get the number of files and their URLs
    while True:
        try:
            num_files = int(input("\nHow many files do you want to download? "))
            if num_files > 0:
                break
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

    urls = []
    for i in range(1, num_files + 1):
        url = input(f"Enter URL for file {i}: ").strip()
        urls.append(url)

    # 3. Create and start threads
    print("\n--- Starting Downloads Simultaneously ---\n")
    threads = []

    for url in urls:
        # Create a separate thread for each URL
        thread = threading.Thread(
            target=download_file, args=(url, output_folder)
        )
        threads.append(thread)
        thread.start()  # Start thread execution

    # 4. Wait for all threads to complete
    for thread in threads:
        thread.join()

    print("\n=== All downloads have finished ===")

if __name__ == "__main__":
    main()