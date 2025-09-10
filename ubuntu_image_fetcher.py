import os
import requests
from urllib.parse import urlparse

# Directory to save images
FOLDER = "Fetched_Images"
os.makedirs(FOLDER, exist_ok=True)

# Keep track of downloaded images to prevent duplicates
downloaded_files = set()

# Safety precautions
# - Avoid overwriting existing files
# - Validate content-type to ensure it's an image
# - Set User-Agent header to identify your script politely
HEADERS = {
    "User-Agent": "UbuntuImageFetcher/1.0 (+https://github.com/YOUR-USERNAME/Ubuntu_Requests)"
}

def fetch_image(url):
    """Download a single image from the URL, handle errors, and prevent duplicates."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()  # Check for HTTP errors

        # Check Content-Type
        content_type = response.headers.get('Content-Type', '')
        if not content_type.startswith('image/'):
            print(f"⚠️ Skipping URL (not an image): {url}")
            return

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image.jpg"

        # Avoid duplicates
        if filename in downloaded_files or os.path.exists(os.path.join(FOLDER, filename)):
            print(f"⚠️ Duplicate image skipped: {filename}")
            return

        downloaded_files.add(filename)
        filepath = os.path.join(FOLDER, filename)

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Image saved: {filepath}")

    except requests.exceptions.MissingSchema:
        print(f"⚠️ Invalid URL: {url}")
    except requests.exceptions.HTTPError as e:
        print(f"⚠️ HTTP error for {url}: {e}")
    except requests.exceptions.ConnectionError:
        print(f"⚠️ Connection error for {url}")
    except requests.exceptions.Timeout:
        print(f"⚠️ Timeout for {url}")
    except Exception as e:
        print(f"⚠️ Unexpected error for {url}: {e}")


def fetch_multiple_images():
    """Prompt user for multiple URLs (comma-separated) and fetch them."""
    urls_input = input("🌐 Enter image URLs (comma-separated): ").strip()
    urls = [u.strip() for u in urls_input.split(",") if u.strip()]
    for url in urls:
        fetch_image(url)


if __name__ == "__main__":
    print("🕊️ Ubuntu-Inspired Image Fetcher — Respect, Community, Sharing")
    fetch_multiple_images()
