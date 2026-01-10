#!/usr/bin/env python3
"""
Upload images to free image hosting services.

Supports multiple services (no API key required):
- catbox.moe (default, permanent)
- litterbox.catbox.moe (temporary, 1h-72h)
- 0x0.st (permanent)

Usage:
    python upload_image.py image.png
    python upload_image.py image.png --service 0x0
"""

import sys
import argparse
from pathlib import Path
from typing import Optional


def upload_to_catbox(file_path: str) -> Optional[str]:
    """Upload image to catbox.moe (permanent hosting)."""
    try:
        import requests
    except ImportError:
        print("Error: 'requests' library not found. Install with: pip install requests")
        sys.exit(1)

    path = Path(file_path)
    if not path.exists():
        print(f"Error: File not found: {file_path}")
        return None

    print(f"Uploading to catbox.moe...")

    with open(path, 'rb') as f:
        response = requests.post(
            'https://catbox.moe/user/api.php',
            data={'reqtype': 'fileupload'},
            files={'fileToUpload': (path.name, f)},
            timeout=60
        )

    if response.status_code == 200:
        url = response.text.strip()
        print(f"Upload successful: {url}")
        return url
    else:
        print(f"Upload failed ({response.status_code}): {response.text}")
        return None


def upload_to_0x0(file_path: str) -> Optional[str]:
    """Upload image to 0x0.st (permanent hosting)."""
    try:
        import requests
    except ImportError:
        print("Error: 'requests' library not found. Install with: pip install requests")
        sys.exit(1)

    path = Path(file_path)
    if not path.exists():
        print(f"Error: File not found: {file_path}")
        return None

    print(f"Uploading to 0x0.st...")

    with open(path, 'rb') as f:
        response = requests.post(
            'https://0x0.st',
            files={'file': (path.name, f)},
            timeout=60
        )

    if response.status_code == 200:
        url = response.text.strip()
        print(f"Upload successful: {url}")
        return url
    else:
        print(f"Upload failed ({response.status_code}): {response.text}")
        return None


def upload_to_litterbox(file_path: str, time: str = "72h") -> Optional[str]:
    """Upload image to litterbox.catbox.moe (temporary hosting)."""
    try:
        import requests
    except ImportError:
        print("Error: 'requests' library not found. Install with: pip install requests")
        sys.exit(1)

    path = Path(file_path)
    if not path.exists():
        print(f"Error: File not found: {file_path}")
        return None

    print(f"Uploading to litterbox.catbox.moe (expires in {time})...")

    with open(path, 'rb') as f:
        response = requests.post(
            'https://litterbox.catbox.moe/resources/internals/api.php',
            data={'reqtype': 'fileupload', 'time': time},
            files={'fileToUpload': (path.name, f)},
            timeout=60
        )

    if response.status_code == 200:
        url = response.text.strip()
        print(f"Upload successful: {url}")
        return url
    else:
        print(f"Upload failed ({response.status_code}): {response.text}")
        return None


def upload_image(file_path: str, service: str = "catbox") -> Optional[str]:
    """
    Upload image to specified service.

    Args:
        file_path: Path to the image file
        service: Service name (catbox, 0x0, litterbox)

    Returns:
        URL of the uploaded image, or None if failed
    """
    services = {
        'catbox': upload_to_catbox,
        '0x0': upload_to_0x0,
        'litterbox': upload_to_litterbox,
    }

    if service not in services:
        print(f"Error: Unknown service '{service}'. Available: {', '.join(services.keys())}")
        return None

    return services[service](file_path)


def main():
    parser = argparse.ArgumentParser(description="Upload images to free hosting services")

    parser.add_argument(
        "file",
        type=str,
        help="Path to the image file to upload"
    )

    parser.add_argument(
        "--service", "-s",
        type=str,
        default="catbox",
        choices=["catbox", "0x0", "litterbox"],
        help="Hosting service (default: catbox)"
    )

    args = parser.parse_args()

    url = upload_image(args.file, args.service)
    if url:
        print(f"\nImage URL: {url}")
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
