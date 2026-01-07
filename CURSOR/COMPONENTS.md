# Component Documentation

## Project Components

This document describes each component of the JSON Prompt Agent system.

## Core Modules

### 1. `image_to_json_prompt.py`

**Purpose:** Main module for image analysis and JSON prompt generation.

**Key Classes:**
- `ImageToJSONPromptGenerator`: Core class for processing images and generating JSON prompts

**Features:**
- Image analysis using Gemini Vision API
- Description extraction from images
- JSON prompt generation from descriptions
- Custom schema support
- Command-line interface

**Dependencies:**
- `google.genai` - Google Gemini API client
- `PIL` (Pillow) - Image processing
- `python-dotenv` - Environment variable management

**Usage:**
```python
from image_to_json_prompt import ImageToJSONPromptGenerator

generator = ImageToJSONPromptGenerator()
result = generator.process_image("image.jpg")
```

### 2. `image_generator.py`

**Purpose:** Image generation from JSON prompts using Google Gemini API.

**Key Classes:**
- `ImageGenerator`: Generates images from JSON prompts

**Features:**
- JSON prompt to image conversion
- File management for generated images
- Error handling and validation

**Dependencies:**
- `google.genai` - Google Gemini API client
- `PIL` (Pillow) - Image processing
- `python-dotenv` - Environment variable management

**Usage:**
```python
from image_generator import ImageGenerator, generate_image_from_json
from pathlib import Path

generator = ImageGenerator()
image_path = generator.generate(json_prompt, Path("output/"))
```

### 3. `app.py`

**Purpose:** Streamlit web interface for the complete workflow.

**Features:**
- File manager interface
- Description → JSON → Image workflow
- System prompt customization
- Direct file editing
- Image preview

**Dependencies:**
- `streamlit` - Web framework
- `image_to_json_prompt` - Core functionality
- `image_generator` - Image generation

**Usage:**
```bash
streamlit run app.py
```

## Configuration Files

### 4. `requirements.txt`

**Purpose:** Python package dependencies.

**Contents:**
- `google-genai>=0.3.0` - Google Gemini API
- `python-dotenv>=1.0.0` - Environment variables
- `pillow>=10.0.0` - Image processing
- `streamlit>=1.28.0` - Web framework
- `requests>=2.31.0` - HTTP library

### 5. `.env.example`

**Purpose:** Template for environment variable configuration.

**Variables:**
- `GEMINI_API_KEY` - Required for image analysis and JSON generation
- `GOOGLE_API_KEY` - Required for image generation (optional, can use same as GEMINI_API_KEY)

**Usage:**
```bash
cp .env.example .env
# Edit .env with your API keys
```

### 6. `example_schema.json`

**Purpose:** Example JSON schema for custom prompt structure.

**Structure:**
- Defines required and optional fields
- Specifies data types
- Provides descriptions for each field

**Usage:**
```bash
python image_to_json_prompt.py image.jpg --schema example_schema.json
```

## Workspace Structure

### 7. `workspace/` Directory

**Purpose:** File-based storage for workflow data.

**Subdirectories:**
- `descriptions/` - Text description files (`.txt`)
- `json_prompts/` - Generated JSON prompt files (`.json`)
- `generated_images/` - Generated image files (`.png`, `.jpg`)
- `description-to-json-prompt-system-prompt.txt` - System prompt configuration

**Created Automatically:** Yes, on first run of `app.py`

## Data Flow

### Description Files (`workspace/descriptions/*.txt`)

**Format:** Plain text files
**Content:** User-written image descriptions
**Example:**
```
A beautiful sunset over mountains with vibrant colors.
```

### JSON Prompt Files (`workspace/json_prompts/*.json`)

**Format:** JSON files
**Content:** Structured prompts generated from descriptions
**Structure:**
```json
{
  "prompt": "...",
  "style": "...",
  "colors": [...],
  "composition": "...",
  "mood": "...",
  "subjects": [...],
  "technical": {...},
  "metadata": {...}
}
```

### Generated Images (`workspace/generated_images/*.png`)

**Format:** PNG image files
**Content:** Images generated from JSON prompts
**Naming:** `generated_<timestamp>.png`

## API Integration

### Google Gemini API

**Endpoints Used:**
1. **Vision Model** (`gemini-2.5-flash-image`)
   - Image analysis
   - Description extraction

2. **Text Model** (`gemini-2.5-flash`)
   - JSON prompt generation
   - Text processing

3. **Image Generation Model** (`gemini-2.5-flash-image`)
   - Image generation from prompts

**Authentication:**
- API keys via environment variables
- Client initialization: `genai.Client(api_key=api_key)`

## Error Handling

### Error Types

1. **Configuration Errors**
   - Missing API keys
   - Invalid environment variables
   - Missing dependencies

2. **API Errors**
   - Network failures
   - Invalid API keys
   - Rate limiting
   - Model errors

3. **Data Errors**
   - Invalid image formats
   - Malformed JSON
   - Missing files

### Error Handling Strategy

- Try-catch blocks around API calls
- User-friendly error messages
- Graceful degradation (note files for failed image generation)
- Validation before processing

## Extension Points

### Custom Schemas

Users can provide custom JSON schemas to modify output structure:
- Via command-line: `--schema custom_schema.json`
- Programmatically: `generate_json_prompt(description, custom_schema=schema)`

### System Prompts

Users can customize system prompts:
- Edit `workspace/description-to-json-prompt-system-prompt.txt`
- Modify behavior of description → JSON conversion

### Additional Models

The system can be extended to support:
- Different Gemini models
- Other image generation APIs
- Custom processing pipelines

## Performance Considerations

### API Rate Limits

- Subject to Google Gemini API rate limits
- Implement retry logic for production use
- Consider caching for repeated operations

### File Operations

- File-based storage is simple but may not scale
- Consider database for large-scale deployments
- Workspace cleanup may be needed periodically

### Image Processing

- PIL/Pillow handles various formats
- Large images may require resizing
- Consider compression for storage

## Security Considerations

### API Keys

- Never commit `.env` files to version control
- Use environment variables in production
- Rotate keys regularly

### File Access

- Workspace files are user-controlled
- Validate file paths to prevent directory traversal
- Sanitize user inputs

### API Calls

- Validate inputs before API calls
- Handle API errors gracefully
- Don't expose API keys in error messages

## Testing

### Unit Tests

Components can be tested individually:
- `ImageToJSONPromptGenerator` methods
- `ImageGenerator` methods
- File operations

### Integration Tests

Test complete workflows:
- Description → JSON → Image
- File management operations
- API interactions

### Manual Testing

Use provided examples:
- Test images for analysis
- Sample descriptions for JSON generation
- Example schemas for customization
