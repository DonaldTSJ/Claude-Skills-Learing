#!/usr/bin/env python3
"""
Generate images using OpenRouter API with Gemini 3 Pro Image Preview.

Supports:
- Text-to-image generation
- Image editing with reference image

Usage:
    python generate_image.py "A beautiful sunset" --output cover.png
    python generate_image.py "Edit this image" --input ref.png --output edited.png
"""

import sys
import json
import base64
import argparse
import os
from pathlib import Path
from typing import Optional


def get_api_key() -> Optional[str]:
    """Get API key from environment variable or .env file."""
    # Check environment variable first
    api_key = os.environ.get('OPENROUTER_API_KEY')
    if api_key:
        return api_key

    # Look for .env in current directory and parent directories
    current_dir = Path.cwd()
    for parent in [current_dir] + list(current_dir.parents):
        env_file = parent / ".env"
        if env_file.exists():
            with open(env_file, 'r') as f:
                for line in f:
                    if line.startswith('OPENROUTER_API_KEY='):
                        api_key = line.split('=', 1)[1].strip().strip('"').strip("'")
                        if api_key:
                            return api_key
    return None


def load_image_as_base64(image_path: str) -> str:
    """Load an image file and return it as a base64 data URL."""
    path = Path(image_path)
    if not path.exists():
        print(f"Error: Image file not found: {image_path}")
        sys.exit(1)

    # Determine MIME type from extension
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


def save_base64_image(base64_data: str, output_path: str) -> None:
    """Save base64 encoded image to file."""
    # Remove data URL prefix if present
    if ',' in base64_data:
        base64_data = base64_data.split(',', 1)[1]

    # Decode and save
    image_data = base64.b64decode(base64_data)
    with open(output_path, 'wb') as f:
        f.write(image_data)


def generate_image(
    prompt: str,
    model: str = "google/gemini-2.5-flash-preview-image-generation",
    output_path: str = "generated_image.png",
    api_key: Optional[str] = None,
    input_image: Optional[str] = None
) -> dict:
    """
    Generate or edit an image using OpenRouter API.

    Args:
        prompt: Text description of the image to generate
        model: OpenRouter model ID
        output_path: Path to save the generated image
        api_key: OpenRouter API key
        input_image: Path to reference image (optional)

    Returns:
        dict: Response from OpenRouter API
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
        print("Error: OPENROUTER_API_KEY not found!")
        print("\nPlease set the environment variable:")
        print("export OPENROUTER_API_KEY=your-api-key-here")
        sys.exit(1)

    # Build message content
    if input_image:
        print(f"Generating image with reference: {input_image}")
        print(f"Model: {model}")
        print(f"Prompt: {prompt[:100]}...")

        # Load reference image as base64
        image_data_url = load_image_as_base64(input_image)

        # Multimodal message with image reference
        message_content = [
            {
                "type": "text",
                "text": prompt
            },
            {
                "type": "image_url",
                "image_url": {
                    "url": image_data_url
                }
            }
        ]
    else:
        print(f"Generating image with model: {model}")
        print(f"Prompt: {prompt[:100]}...")
        message_content = prompt

    # Make API request
    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json={
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": message_content
                }
            ],
            "modalities": ["image", "text"]
        },
        timeout=180
    )

    # Check for errors
    if response.status_code != 200:
        print(f"API Error ({response.status_code}): {response.text}")
        sys.exit(1)

    result = response.json()

    # Extract and save image
    if result.get("choices"):
        message = result["choices"][0]["message"]

        # Handle different response formats
        images = []

        if message.get("images"):
            images = message["images"]
        elif message.get("content"):
            content = message["content"]
            if isinstance(content, list):
                for part in content:
                    if isinstance(part, dict) and part.get("type") == "image":
                        images.append(part)

        if images:
            image = images[0]
            if "image_url" in image:
                image_url = image["image_url"]["url"]
                save_base64_image(image_url, output_path)
                print(f"Image saved to: {output_path}")
            elif "url" in image:
                save_base64_image(image["url"], output_path)
                print(f"Image saved to: {output_path}")
            else:
                print(f"Unexpected image format: {image}")
        else:
            print("No image found in response")
            if message.get("content"):
                print(f"Response content: {message['content']}")
    else:
        print("No choices in response")
        print(f"Response: {json.dumps(result, indent=2)}")

    return result


def main():
    parser = argparse.ArgumentParser(
        description="Generate images using OpenRouter API",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate a new image
  python generate_image.py "A beautiful sunset over mountains"

  # Use a reference image
  python generate_image.py "Create cover based on this character" --input ref.png

  # Specify output path
  python generate_image.py "Abstract art" --output my_image.png

  # Use a specific model
  python generate_image.py "A cat" --model "google/gemini-2.0-flash-exp:free"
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
        default="google/gemini-2.5-flash-preview-image-generation",
        help="OpenRouter model ID (default: google/gemini-2.5-flash-preview-image-generation)"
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
        help="Reference image path (optional)"
    )

    parser.add_argument(
        "--api-key",
        type=str,
        help="OpenRouter API key (will check env if not provided)"
    )

    args = parser.parse_args()

    generate_image(
        prompt=args.prompt,
        model=args.model,
        output_path=args.output,
        api_key=args.api_key,
        input_image=args.input
    )


if __name__ == "__main__":
    main()
