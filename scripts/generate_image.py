#!/usr/bin/env python3
"""
Generate images using Doubao (豆包) API.

Usage:
    python generate_image.py "A beautiful sunset" --output cover.png
    python generate_image.py "Edit this image" --input ref.png --output edited.png
"""

import sys
import json
import argparse
import os
from pathlib import Path
from typing import Optional
import base64


def get_api_key() -> Optional[str]:
    """Get API key from environment variable or .env file."""
    # Check environment variable first
    api_key = os.environ.get('DOUBAO_API_KEY')
    if api_key:
        return api_key

    # Look for .env in current directory and parent directories
    current_dir = Path.cwd()
    for parent in [current_dir] + list(current_dir.parents):
        env_file = parent / ".env"
        if env_file.exists():
            with open(env_file, 'r') as f:
                for line in f:
                    if line.startswith('DOUBAO_API_KEY='):
                        api_key = line.split('=', 1)[1].strip().strip('"').strip("'")
                        if api_key:
                            return api_key
    return None


def image_to_base64_url(image_path: str) -> str:
    """Convert local image to base64 data URL."""
    path = Path(image_path)
    if not path.exists():
        print(f"Error: Image file not found: {image_path}")
        sys.exit(1)

    ext = path.suffix.lower()
    mime_types = {
        '.png': 'image/png',
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.gif': 'image/gif',
        '.webp': 'image/webp',
    }
    mime_type = mime_types.get(ext, 'image/png')

    with open(path, 'rb') as f:
        image_data = f.read()

    base64_data = base64.b64encode(image_data).decode('utf-8')
    return f"data:{mime_type};base64,{base64_data}"


def download_image(url: str, output_path: str) -> None:
    """Download image from URL and save to file."""
    try:
        import requests
    except ImportError:
        print("Error: 'requests' library not found. Install with: pip install requests")
        sys.exit(1)

    response = requests.get(url, timeout=60)
    if response.status_code == 200:
        with open(output_path, 'wb') as f:
            f.write(response.content)
    else:
        print(f"Error downloading image: {response.status_code}")
        sys.exit(1)


def generate_image(
    prompt: str,
    model: str = "doubao-seedream-4-0-250828",
    output_path: str = "generated_image.png",
    api_key: Optional[str] = None,
    input_image: Optional[str] = None,
    size: str = "1024x1024"
) -> dict:
    """
    Generate an image using Doubao API.

    Args:
        prompt: Text description of the image to generate
        model: Doubao model ID
        output_path: Path to save the generated image
        api_key: Doubao API key
        input_image: Path to reference image (optional)
        size: Image size (default: 1024x1024)

    Returns:
        dict: Response from Doubao API
    """
    try:
        import requests
    except ImportError:
        print("Error: 'requests' library not found. Install with: pip install requests")
        sys.exit(1)

    # Check for API key
    if not api_key:
        api_key = get_api_key()

    if not api_key:
        print("Error: DOUBAO_API_KEY not found!")
        print("\nPlease set the environment variable:")
        print("export DOUBAO_API_KEY=your-api-key-here")
        sys.exit(1)

    print(f"Generating image with model: {model}")
    print(f"Prompt: {prompt[:100]}...")

    # Build request body
    body = {
        "model": model,
        "prompt": prompt,
        "response_format": "url",
        "size": size,
        "stream": False,
        "watermark": False
    }

    # Add reference image if provided
    if input_image:
        print(f"Using reference image: {input_image}")
        # Check if it's a URL or local file
        if input_image.startswith('http://') or input_image.startswith('https://'):
            body["image"] = input_image
        else:
            # Convert local image to base64
            body["image"] = image_to_base64_url(input_image)

    # Make API request
    response = requests.post(
        url="https://ark.cn-beijing.volces.com/api/v3/images/generations",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json=body,
        timeout=180
    )

    # Check for errors
    if response.status_code != 200:
        print(f"API Error ({response.status_code}): {response.text}")
        sys.exit(1)

    result = response.json()

    # Extract and save image
    if result.get("data") and len(result["data"]) > 0:
        image_url = result["data"][0].get("url")
        if image_url:
            print(f"Downloading image from: {image_url[:50]}...")
            download_image(image_url, output_path)
            print(f"Image saved to: {output_path}")
        else:
            # Check for base64 response
            b64_data = result["data"][0].get("b64_json")
            if b64_data:
                import base64
                image_data = base64.b64decode(b64_data)
                with open(output_path, 'wb') as f:
                    f.write(image_data)
                print(f"Image saved to: {output_path}")
            else:
                print("No image URL or base64 data in response")
                print(f"Response: {json.dumps(result, indent=2)}")
    else:
        print("No image data in response")
        print(f"Response: {json.dumps(result, indent=2)}")

    return result


def main():
    parser = argparse.ArgumentParser(
        description="Generate images using Doubao (豆包) API",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate a new image
  python generate_image.py "A beautiful sunset over mountains"

  # Use a reference image
  python generate_image.py "Create cover based on this character" --input ref.png

  # Specify output path and size
  python generate_image.py "Abstract art" --output my_image.png --size 1024x1024
        """
    )

    parser.add_argument(
        "prompt",
        type=str,
        help="Text description of the image to generate"
    )

    parser.add_argument(
        "--model", "-m",
        type=str,
        default="doubao-seedream-4-0-250828",
        help="Doubao model ID (default: doubao-seedream-4-0-250828)"
    )

    parser.add_argument(
        "--output", "-o",
        type=str,
        default="generated_image.png",
        help="Output file path (default: generated_image.png)"
    )

    parser.add_argument(
        "--input", "-i",
        type=str,
        help="Reference image path or URL (optional)"
    )

    parser.add_argument(
        "--size", "-s",
        type=str,
        default="1024x1024",
        help="Image size (default: 1024x1024)"
    )

    parser.add_argument(
        "--api-key",
        type=str,
        help="Doubao API key (will check env if not provided)"
    )

    args = parser.parse_args()

    generate_image(
        prompt=args.prompt,
        model=args.model,
        output_path=args.output,
        api_key=args.api_key,
        input_image=args.input,
        size=args.size
    )


if __name__ == "__main__":
    main()
