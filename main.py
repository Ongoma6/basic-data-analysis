import requests
import os
from urllib.parse import urlparse
import hashlib

def fetch_image(url):
    try:
        # Ensure directory exists
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch image
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Check Content-Type header to ensure it's an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped (not an image): {url}")
            return

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If filename missing, generate one using hash
        if not filename:
            file_ext = content_type.split("/")[-1] or "jpg"
            filename = f"image_{hashlib.md5(url.encode()).hexdigest()}.{file_ext}"

        filepath = os.path.join("Fetched_Images", filename)

        # Prevent duplicates by checking existing files
        if os.path.exists(filepath):
            print(f"✗ Duplicate skipped: {filename}")
            return

        # Save the image
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Support multiple URLs
    urls = input("Please enter image URL(s), separated by spaces:\n").split()

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
