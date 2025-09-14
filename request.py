import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():

    url = input("Please enter the image URL: ").strip()
    

    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)

    try:
        
        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()  

        
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        
        if not filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        filepath = os.path.join(folder, filename)


        with open(filepath, "wb") as file:
            for chunk in response.iter_content(1024):
                file.write(chunk)

        print(f" Image successfully fetched and saved as: {filepath}")

    except requests.exceptions.MissingSchema:
        print(" The URL you entered is not valid. Please include http:// or https://")
    except requests.exceptions.Timeout:
        print(" The request timed out. Please try again later.")
    except requests.exceptions.HTTPError as e:
        print(f" HTTP error occurred: {e}")
    except requests.exceptions.RequestException as e:
        print(f" An error occurred while fetching the image: {e}")
    except Exception as e:
        print(f" Unexpected error: {e}")


if __name__ == "__main__":
    fetch_image()
