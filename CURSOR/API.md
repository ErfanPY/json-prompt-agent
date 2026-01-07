# API Documentation

## ImageToJSONPromptGenerator Class

### Overview
Main class for converting images to structured JSON prompts using Google's Gemini API.

### Initialization

```python
from image_to_json_prompt import ImageToJSONPromptGenerator

# Using environment variable
generator = ImageToJSONPromptGenerator()

# Or with explicit API key
generator = ImageToJSONPromptGenerator(api_key="your_api_key")
```

**Parameters:**
- `api_key` (str, optional): Gemini API key. If not provided, reads from `GEMINI_API_KEY` environment variable.

**Raises:**
- `ValueError`: If API key is not provided or found in environment.

### Methods

#### `get_image_description(image_path: str) -> str`

Extracts a detailed description from an image using Gemini Vision API.

**Parameters:**
- `image_path` (str): Path to the image file

**Returns:**
- `str`: Detailed text description of the image

**Raises:**
- `ValueError`: If image file cannot be opened
- `RuntimeError`: If API call fails

**Example:**
```python
description = generator.get_image_description("photo.jpg")
print(description)
```

#### `generate_json_prompt(description: str, custom_schema: Optional[Dict] = None) -> Dict[str, Any]`

Converts a text description into a structured JSON prompt.

**Parameters:**
- `description` (str): Text description of the image
- `custom_schema` (Dict, optional): Custom JSON schema to guide output structure

**Returns:**
- `Dict[str, Any]`: Structured JSON prompt with fields:
  - `prompt`: Detailed text prompt
  - `style`: Artistic style or genre
  - `colors`: Array of color names
  - `composition`: Layout description
  - `mood`: Emotional tone
  - `subjects`: Array of main subjects
  - `technical`: Object with aspect_ratio, lighting, perspective
  - `metadata`: Object with description and tags

**Raises:**
- `ValueError`: If JSON parsing fails
- `RuntimeError`: If API call fails

**Example:**
```python
json_prompt = generator.generate_json_prompt(description)
# Or with custom schema
with open("custom_schema.json") as f:
    schema = json.load(f)
json_prompt = generator.generate_json_prompt(description, custom_schema=schema)
```

#### `process_image(image_path: str, output_path: Optional[str] = None, custom_schema: Optional[Dict] = None) -> Dict[str, Any]`

Complete workflow: analyze image and generate JSON prompt.

**Parameters:**
- `image_path` (str): Path to the image file
- `output_path` (str, optional): Path to save JSON output file
- `custom_schema` (Dict, optional): Custom JSON schema

**Returns:**
- `Dict[str, Any]`: Dictionary containing:
  - `image_path`: Original image path
  - `description`: Extracted description
  - `json_prompt`: Generated JSON prompt

**Example:**
```python
result = generator.process_image(
    "image.jpg",
    output_path="output.json",
    custom_schema=my_schema
)
print(result["description"])
print(result["json_prompt"])
```

## ImageGenerator Class

### Overview
Generates images from JSON prompts using Google Gemini API.

### Initialization

```python
from image_generator import ImageGenerator

generator = ImageGenerator()
```

**Raises:**
- `ValueError`: If `GOOGLE_API_KEY` is not set in environment

### Methods

#### `generate(json_prompt: Dict[str, Any], output_dir: Path) -> str`

Generates an image from a JSON prompt.

**Parameters:**
- `json_prompt` (Dict[str, Any]): JSON prompt dictionary
- `output_dir` (Path): Directory to save the generated image

**Returns:**
- `str`: Path to the generated image file

**Raises:**
- `ValueError`: If no image data found in API response
- `RuntimeError`: If API call fails

**Example:**
```python
from pathlib import Path

json_prompt = {
    "prompt": "A beautiful sunset over mountains",
    "style": "landscape photography",
    "colors": ["orange", "pink", "purple"],
    # ... other fields
}

output_path = generator.generate(json_prompt, Path("output/"))
print(f"Image saved to: {output_path}")
```

## Convenience Functions

### `generate_image_from_json(json_prompt: Dict[str, Any], output_dir: Path) -> str`

Convenience function that creates an ImageGenerator instance and generates an image.

**Example:**
```python
from image_generator import generate_image_from_json
from pathlib import Path

image_path = generate_image_from_json(json_prompt, Path("output/"))
```

## Command-Line Interface

### Basic Usage

```bash
python image_to_json_prompt.py <image_path>
```

### Options

- `-o, --output <path>`: Specify output JSON file path
- `--api-key <key>`: Provide API key directly
- `--schema <path>`: Use custom JSON schema file
- `--description-only`: Only extract description, skip JSON generation

### Examples

```bash
# Basic usage
python image_to_json_prompt.py photo.jpg

# Custom output path
python image_to_json_prompt.py photo.jpg -o custom_output.json

# With custom schema
python image_to_json_prompt.py photo.jpg --schema my_schema.json

# Description only
python image_to_json_prompt.py photo.jpg --description-only

# With API key
python image_to_json_prompt.py photo.jpg --api-key your_key_here
```

## JSON Schema Format

The default JSON prompt structure follows this schema:

```json
{
  "type": "object",
  "properties": {
    "prompt": {"type": "string"},
    "style": {"type": "string"},
    "colors": {"type": "array", "items": {"type": "string"}},
    "composition": {"type": "string"},
    "mood": {"type": "string"},
    "subjects": {"type": "array", "items": {"type": "string"}},
    "technical": {
      "type": "object",
      "properties": {
        "aspect_ratio": {"type": "string"},
        "lighting": {"type": "string"},
        "perspective": {"type": "string"}
      }
    },
    "metadata": {
      "type": "object",
      "properties": {
        "description": {"type": "string"},
        "tags": {"type": "array", "items": {"type": "string"}}
      }
    }
  },
  "required": ["prompt", "style", "colors", "composition", "mood", "subjects"]
}
```

Custom schemas can be provided to modify the output structure.

## Error Handling

All methods raise exceptions that should be caught:

```python
try:
    generator = ImageToJSONPromptGenerator()
    result = generator.process_image("image.jpg")
except ValueError as e:
    print(f"Configuration error: {e}")
except RuntimeError as e:
    print(f"API error: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
```

## Rate Limiting

The API calls are subject to Google Gemini API rate limits. Implement retry logic or rate limiting in production use cases.
