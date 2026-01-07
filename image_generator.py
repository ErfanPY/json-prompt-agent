#!/usr/bin/env python3
"""
Image Generation Module - Google Gemini
"""

import os
import json
from pathlib import Path
from typing import Dict, Any
from datetime import datetime
from dotenv import load_dotenv
import google.genai as genai
from PIL import Image

load_dotenv()


class ImageGenerator:
    """Generate images from JSON prompts using Google Gemini API."""

    def __init__(self):
        """Initialize Google Gemini image generator."""
        api_key = os.getenv("GOOGLE_API_KEY")
        self.model = os.getenv("GEMINI_IMAGE_MODEL", "gemini-2.5-flash-image")

        if not api_key:
            raise ValueError("GOOGLE_API_KEY not set in .env file")

        self.client = genai.Client(api_key=api_key)

    def generate(self, json_prompt: Dict[str, Any], output_dir: Path) -> str:
        """
        Generate image from JSON prompt.

        Args:
            json_prompt: JSON prompt dictionary (passed directly to model)
            output_dir: Directory to save the generated image

        Returns:
            Path to generated image file
        """
        # Convert JSON prompt to string and pass directly to model
        prompt_content = json.dumps(json_prompt, ensure_ascii=False)

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt_content,
        )

        # Extract image from response
        image = None
        for part in response.parts:
            if part.inline_data:
                image = part.as_image()
                break

        if not image:
            raise ValueError("No image data found in API response")

        # Save the image
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = output_dir / f"generated_{timestamp}.png"
        image.save(output_path, "PNG")

        return str(output_path)


def generate_image_from_json(json_prompt: Dict[str, Any], output_dir: Path) -> str:
    """
    Convenience function to generate image from JSON prompt.

    Args:
        json_prompt: JSON prompt dictionary
        output_dir: Directory to save the generated image

    Returns:
        Path to generated image file
    """
    generator = ImageGenerator()
    return generator.generate(json_prompt, output_dir)
