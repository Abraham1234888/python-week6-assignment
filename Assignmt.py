# create a python script that prompts the user for a URL containing an image
# downloads the image, converts it to grayscale, and saves it to the local filesystem.

import os
from PIL import Image
from io import BytesIO
from urllib.parse import urlparse
import sys
import errno
import re
import logging
from pathlib import Path
from PIL import UnidentifiedImageError
import requests
from requests.exceptions import RequestException
# Suppress only the single InsecureRequestWarning from urllib3 needed.disable_warnings(InsecureRequestWarning)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
def create_directory(directory):
    try:
        os.makedirs(directory, exist_ok=True)
        logging.info(f"Directory '{directory}' is ready.")
    except OSError as e:
        if e.errno != errno.EEXIST:
            logging.error(f"Error creating directory '{directory}': {e}")
            sys.exit(1)
def get_image_name_from_url(url):
    parsed_url = urlparse(url)
    image_name = os.path.basename(parsed_url.path)
    # Remove query parameters if present
    image_name = re.sub(r'\?.*$', '', image_name)
    if not image_name:
        logging.error("Could not extract image name from URL.")
        sys.exit(1)
    return image_name
def download_image(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return Image.open(BytesIO(response.content))
    except RequestException as e:
        logging.error(f"Error downloading image: {e}")
        sys.exit(1)
    except UnidentifiedImageError:
        logging.error("The downloaded file is not a valid image.")
        sys.exit(1)
def save_image(image, path):
    try:
        image.save(path)
        logging.info(f"Image saved to '{path}'")
    except IOError as e:
        logging.error(f"Error saving image: {e}")
        sys.exit(1)
def main():
    url = input("Please enter the URL of the image: ").strip()
    if not url:
        logging.error("No URL provided.")
        sys.exit(1)
    create_directory("Fetched_Images")
    image_name = get_image_name_from_url(url)
    image = download_image(url)
    save_path = os.path.join("Fetched_Images", image_name)
    save_image(image, save_path)
if __name__ == "__main__":
    main()

