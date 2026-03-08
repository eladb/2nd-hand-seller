#!/usr/bin/env python3
"""Edit an image using the Gemini API (gemini-3.1-flash-image-preview)."""

import argparse
import sys
from pathlib import Path

from google import genai
from google.genai import types
from PIL import Image


def edit_image(input_path: str, output_path: str, prompt: str) -> None:
    client = genai.Client()
    image = Image.open(input_path)

    response = client.models.generate_content(
        model="gemini-3.1-flash-image-preview",
        contents=[prompt, image],
        config=types.GenerateContentConfig(
            response_modalities=["TEXT", "IMAGE"],
        ),
    )

    for part in response.parts:
        if part.inline_data is not None:
            part.as_image().save(output_path)
            print(f"Saved edited image to {output_path}")
            return

    print("ERROR: No image returned by the model.", file=sys.stderr)
    if response.text:
        print(f"Model response: {response.text}", file=sys.stderr)
    sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Edit an image with Gemini API")
    parser.add_argument("input", help="Path to the input image")
    parser.add_argument("output", help="Path for the output image")
    parser.add_argument("prompt", help="Editing instructions")
    args = parser.parse_args()
    edit_image(args.input, args.output, args.prompt)
