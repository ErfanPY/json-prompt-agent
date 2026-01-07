# Image to JSON Prompt Generator

A Python system that uses Google's Gemini API to analyze images and generate structured JSON prompts. Perfect for creating prompts for image generation models or documenting image characteristics.

🌐 **Live Demo**: [https://json-prompt.streamlit.app/](https://json-prompt.streamlit.app/)

## Features

- 📝 **Description to JSON**: Convert text descriptions into structured JSON prompts
- 🎨 **JSON to Image**: Generate images from JSON prompts using Google Gemini
- ⚙️ **System Prompt**: Customize how descriptions are converted to JSON
- 📁 **File Manager**: Simple file-based workflow interface
- 🔧 **Command-Line Interface**: Original CLI for image analysis (optional)

## Prerequisites

- Python 3.8 or higher
- Google Gemini API key ([Get one here](https://makersuite.google.com/app/apikey))

## Installation

1. Clone or navigate to this repository:
```bash
cd json-prompt-agent
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your API keys:
```bash
cp .env.example .env
# Edit .env and add your API keys:
# - GEMINI_API_KEY (required for description-to-JSON conversion)
# - GOOGLE_API_KEY (required for image generation)
```

Or export them as environment variables:
```bash
export GEMINI_API_KEY=your_api_key_here
export GOOGLE_API_KEY=your_google_api_key_here
```

## Usage

### Web Interface (Recommended)

The easiest way to use this tool is through the Streamlit file manager interface:

![Main Interface](docs/images/dashboard.png)

1. Start the Streamlit app:
```bash
streamlit run app.py
```

Or if you prefer using Python directly:
```bash
python -m streamlit run app.py
```

2. The app will automatically open in your browser at:
```
http://localhost:8501
```

#### Workflow

Simple three-step process:

1. **Create Description**: Write a text description of the image you want to generate
2. **Generate JSON Prompt**: Click "Generate JSON" to convert description to structured JSON
3. **Generate Image**: Click "Generate Image" to create the image using Google Gemini

#### Features

- **Simple File Manager**: Browse files organized by type (descriptions, JSON prompts, images)
- **System Prompt Editor**: Customize how descriptions convert to JSON
- **Direct Editing**: Edit files directly in the interface
- **Clean Workflow**: Focused on the core flow without distractions

### Command-Line Usage

### Basic Usage

Process an image and generate a JSON prompt:
```bash
python image_to_json_prompt.py path/to/your/image.jpg
```

This will:
1. Analyze the image using Gemini Vision API
2. Generate a structured JSON prompt
3. Save the results to `<image_name>_prompt.json`

### Get Only Description

To get just the image description without generating a JSON prompt:
```bash
python image_to_json_prompt.py path/to/your/image.jpg --description-only
```

### Custom Output Path

Specify where to save the JSON output:
```bash
python image_to_json_prompt.py image.jpg -o custom_output.json
```

### Custom JSON Schema

Use a custom schema to control the JSON structure:
```bash
python image_to_json_prompt.py image.jpg --schema custom_schema.json
```

See `example_schema.json` for a schema example.

### Command-Line API Key

You can also pass the API key directly:
```bash
python image_to_json_prompt.py image.jpg --api-key your_key_here
```

## Output Format

The generated JSON prompt includes:

```json
{
  "prompt": "A detailed text prompt describing the image",
  "style": "Artistic style or genre",
  "colors": ["primary", "secondary", "accent colors"],
  "composition": "Description of layout and arrangement",
  "mood": "Emotional tone or atmosphere",
  "subjects": ["list of main subjects"],
  "technical": {
    "aspect_ratio": "suggested aspect ratio",
    "lighting": "lighting description",
    "perspective": "camera/viewpoint perspective"
  },
  "metadata": {
    "description": "Brief summary",
    "tags": ["relevant", "tags"]
  }
}
```

## Example

```bash
python image_to_json_prompt.py sunset.jpg
```

Output (`sunset_prompt.json`):
```json
{
  "image_path": "sunset.jpg",
  "description": "A beautiful sunset over mountains...",
  "json_prompt": {
    "prompt": "A breathtaking sunset scene with vibrant orange and pink hues...",
    "style": "landscape photography",
    "colors": ["orange", "pink", "purple", "blue"],
    "composition": "Horizon line with mountains in silhouette",
    "mood": "peaceful, serene, awe-inspiring",
    "subjects": ["sunset", "mountains", "sky"],
    "technical": {
      "aspect_ratio": "16:9",
      "lighting": "warm golden hour lighting",
      "perspective": "wide-angle landscape view"
    },
    "metadata": {
      "description": "Mountain sunset landscape",
      "tags": ["sunset", "mountains", "landscape", "nature"]
    }
  }
}
```

## Supported Image Formats

The system supports all formats that PIL/Pillow can handle, including:
- JPEG/JPG
- PNG
- GIF
- BMP
- WebP
- And more...

## API Usage

You can also use the `ImageToJSONPromptGenerator` class programmatically:

```python
from image_to_json_prompt import ImageToJSONPromptGenerator

# Initialize generator
generator = ImageToJSONPromptGenerator()

# Process an image
result = generator.process_image("image.jpg", output_path="output.json")

# Or get just the description
description = generator.get_image_description("image.jpg")

# Or generate JSON from existing description
json_prompt = generator.generate_json_prompt(description)
```

## Requirements

- `google-generativeai`: Google Gemini API client
- `python-dotenv`: Environment variable management
- `pillow`: Image processing
- `streamlit`: Web framework for the interface
- `requests`: HTTP library for API calls

## Documentation

Comprehensive documentation is available in the [`CURSOR/`](./CURSOR/) folder:

- **[ARCHITECTURE.md](./CURSOR/ARCHITECTURE.md)** - System architecture, design patterns, and technical overview
- **[API.md](./CURSOR/API.md)** - Complete API reference with examples and usage
- **[WORKFLOW.md](./CURSOR/WORKFLOW.md)** - Detailed workflow documentation for web and CLI interfaces
- **[SETUP.md](./CURSOR/SETUP.md)** - Detailed setup guide, troubleshooting, and platform-specific notes
- **[COMPONENTS.md](./CURSOR/COMPONENTS.md)** - Component documentation, data formats, and extension points

See [CURSOR/README.md](./CURSOR/README.md) for a complete documentation index.

## Roadmap

See [TODO.md](./TODO.md) for planned features and improvements, including:
- Image paste and direct JSON prompt generation
- Settings page for system prompt management
- Enhanced CLI interface
- Node and graph workflow editing interface

## License

MIT License

## Contributing

Feel free to submit issues and enhancement requests!
