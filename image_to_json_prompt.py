#!/usr/bin/env python3
"""
Image to JSON Prompt Generator using Gemini API

This script takes an image file, gets its description using Gemini Vision API,
and generates a structured JSON prompt based on that description.
"""

import os
import json
import argparse
from pathlib import Path
from typing import Optional, Dict, Any
import google.genai as genai
from dotenv import load_dotenv
from PIL import Image

# Load environment variables
load_dotenv()


class ImageToJSONPromptGenerator:
    """Generate JSON prompts from images using Gemini API."""

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the generator with Gemini API key.

        Args:
            api_key: Gemini API key. If None, will try to load from environment.
        """
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError(
                "API key not provided. Set GEMINI_API_KEY environment variable "
                "or pass it as an argument."
            )

        self.client = genai.Client(api_key=self.api_key)
        self.vision_model = "gemini-2.5-flash-image"
        self.json_model_name = "gemini-2.5-flash"

    def get_image_description(self, image_path: str) -> str:
        """
        Get a detailed description of an image using Gemini Vision API.

        Args:
            image_path: Path to the image file

        Returns:
            Detailed description of the image
        """
        try:
            image = Image.open(image_path)
        except Exception as e:
            raise ValueError(f"Failed to open image: {e}")

        prompt = """Analyze this image in detail and provide a comprehensive description.
Include:
- Main subjects and objects
- Colors, composition, and style
- Mood and atmosphere
- Any text visible in the image
- Technical details (if relevant)
- Context and setting

Provide a detailed, structured description."""

        try:
            response = self.client.models.generate_content(
                model=self.vision_model, contents=[prompt, image]
            )
            return response.text
        except Exception as e:
            raise RuntimeError(f"Failed to get image description: {e}")

    def generate_json_prompt(
        self, description: str, custom_schema: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Generate a JSON prompt based on the image description.

        Args:
            description: The image description from Gemini
            custom_schema: Optional custom JSON schema to guide the output

        Returns:
            A dictionary representing the JSON prompt
        """
        schema_prompt = ""
        if custom_schema:
            schema_prompt = f"\n\nUse this JSON schema as a guide:\n{json.dumps(custom_schema, indent=2)}"

        prompt = f"""Based on the following image description, generate a structured JSON prompt that could be used to recreate or generate similar images.

Image Description:
{description}

Generate a JSON object with the following structure:
{{
  "prompt": "A detailed text prompt describing the image",
  "style": "Artistic style or genre",
  "colors": ["primary", "secondary", "accent colors"],
  "composition": "Description of layout and arrangement",
  "mood": "Emotional tone or atmosphere",
  "subjects": ["list of main subjects"],
  "technical": {{
    "aspect_ratio": "suggested aspect ratio",
    "lighting": "lighting description",
    "perspective": "camera/viewpoint perspective"
  }},
  "metadata": {{
    "description": "Brief summary",
    "tags": ["relevant", "tags"]
  }}
}}

Return ONLY valid JSON, no markdown formatting or code blocks.{schema_prompt}"""

        try:
            response = self.client.models.generate_content(
                model=self.json_model_name, contents=prompt
            )
            response_text = response.text.strip()

            # Remove markdown code blocks if present
            if response_text.startswith("```json"):
                response_text = response_text[7:]
            if response_text.startswith("```"):
                response_text = response_text[3:]
            if response_text.endswith("```"):
                response_text = response_text[:-3]
            response_text = response_text.strip()

            return json.loads(response_text)
        except json.JSONDecodeError as e:
            raise ValueError(
                f"Failed to parse JSON response: {e}\nResponse was: {response_text}"
            )
        except Exception as e:
            raise RuntimeError(f"Failed to generate JSON prompt: {e}")

    def process_image(
        self,
        image_path: str,
        output_path: Optional[str] = None,
        custom_schema: Optional[Dict] = None,
    ) -> Dict[str, Any]:
        """
        Process an image: get description and generate JSON prompt.

        Args:
            image_path: Path to the image file
            output_path: Optional path to save the JSON output
            custom_schema: Optional custom JSON schema

        Returns:
            Dictionary containing description and JSON prompt
        """
        print(f"Processing image: {image_path}")

        # Get image description
        print("Getting image description...")
        description = self.get_image_description(image_path)
        print(f"Description: {description[:200]}...")

        # Generate JSON prompt
        print("Generating JSON prompt...")
        json_prompt = self.generate_json_prompt(description, custom_schema)

        result = {
            "image_path": str(image_path),
            "description": description,
            "json_prompt": json_prompt,
        }

        # Save to file if output path provided
        if output_path:
            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(result, f, indent=2, ensure_ascii=False)
            print(f"Results saved to: {output_path}")

        return result


def main():
    """Main entry point for the script."""
    parser = argparse.ArgumentParser(
        description="Generate JSON prompts from images using Gemini API"
    )
    parser.add_argument("image", type=str, help="Path to the image file")
    parser.add_argument(
        "-o",
        "--output",
        type=str,
        default=None,
        help="Output JSON file path (default: <image_name>_prompt.json)",
    )
    parser.add_argument(
        "--api-key",
        type=str,
        default=None,
        help="Gemini API key (or set GEMINI_API_KEY env var)",
    )
    parser.add_argument(
        "--schema", type=str, default=None, help="Path to custom JSON schema file"
    )
    parser.add_argument(
        "--description-only",
        action="store_true",
        help="Only get image description, don't generate JSON prompt",
    )

    args = parser.parse_args()

    # Validate image path
    image_path = Path(args.image)
    if not image_path.exists():
        print(f"Error: Image file not found: {image_path}")
        return 1

    # Load custom schema if provided
    custom_schema = None
    if args.schema:
        schema_path = Path(args.schema)
        if not schema_path.exists():
            print(f"Error: Schema file not found: {schema_path}")
            return 1
        with open(schema_path, "r") as f:
            custom_schema = json.load(f)

    # Determine output path
    output_path = args.output
    if not output_path and not args.description_only:
        output_path = image_path.stem + "_prompt.json"

    try:
        # Initialize generator
        generator = ImageToJSONPromptGenerator(api_key=args.api_key)

        if args.description_only:
            # Only get description
            description = generator.get_image_description(str(image_path))
            print("\n" + "=" * 60)
            print("IMAGE DESCRIPTION")
            print("=" * 60)
            print(description)
            if output_path:
                with open(output_path, "w", encoding="utf-8") as f:
                    json.dump(
                        {"description": description}, f, indent=2, ensure_ascii=False
                    )
                print(f"\nDescription saved to: {output_path}")
        else:
            # Full processing
            result = generator.process_image(
                str(image_path), output_path=output_path, custom_schema=custom_schema
            )

            print("\n" + "=" * 60)
            print("JSON PROMPT")
            print("=" * 60)
            print(json.dumps(result["json_prompt"], indent=2, ensure_ascii=False))

        return 0

    except Exception as e:
        print(f"Error: {e}")
        return 1


if __name__ == "__main__":
    exit(main())
