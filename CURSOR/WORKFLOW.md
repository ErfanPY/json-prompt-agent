# Workflow Documentation

## Overview

The JSON Prompt Agent provides two main workflows:
1. **Web Interface Workflow** - User-friendly Streamlit application
2. **Command-Line Workflow** - Script-based automation

## Web Interface Workflow

### Step-by-Step Process

#### 1. Start the Application

```bash
streamlit run app.py
```

The application opens at `http://localhost:8501`

#### 2. Create a Description

1. In the sidebar, enter a filename in "New Description File"
2. Click "➕ Create" button
3. The file appears in the "📝 Descriptions" section
4. Click on the file to open it in the editor

#### 3. Write Your Description

- Edit the description text in the editor
- Describe the image you want to generate:
  - Main subjects and objects
  - Colors and style
  - Composition and layout
  - Mood and atmosphere
  - Any specific details

**Example:**
```
A serene mountain landscape at sunset with vibrant orange and pink hues. 
Snow-capped peaks in the distance, a calm lake in the foreground reflecting 
the colorful sky. Peaceful and awe-inspiring atmosphere.
```

#### 4. Save the Description

- Click "💾 Save" to save your description
- The file is saved to `workspace/descriptions/`

#### 5. Generate JSON Prompt

- Click "🚀 Generate JSON" button
- The system:
  1. Loads the system prompt (customizable in sidebar)
  2. Sends description + system prompt to Gemini API
  3. Generates structured JSON prompt
  4. Saves to `workspace/json_prompts/<filename>_prompt.json`
  5. Opens the JSON file in the editor

#### 6. Review/Edit JSON Prompt

- The generated JSON is displayed in the editor
- You can edit it directly if needed
- Click "💾 Save" to save changes

**Example JSON Output:**
```json
{
  "prompt": "A serene mountain landscape at sunset with vibrant orange and pink hues...",
  "style": "landscape photography",
  "colors": ["orange", "pink", "purple", "blue"],
  "composition": "Horizon line with mountains in silhouette, calm lake in foreground",
  "mood": "peaceful, serene, awe-inspiring",
  "subjects": ["mountains", "sunset", "lake", "sky"],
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
```

#### 7. Generate Image

- Click "🎨 Generate Image" button
- The system:
  1. Validates the JSON prompt
  2. Sends JSON to Gemini image generation API
  3. Receives generated image
  4. Saves to `workspace/generated_images/generated_<timestamp>.png`
  5. Displays the image in the interface

#### 8. View Generated Images

- Generated images appear in the "🖼️ Images" section
- Last 5 images are displayed
- Click on images to view full size

### Customizing System Prompt

The system prompt controls how descriptions are converted to JSON:

1. Edit the system prompt in the sidebar
2. Click "💾 Save" to save changes
3. Future JSON generations will use the new prompt

**Default System Prompt:**
```
You are an expert at converting image descriptions into structured JSON prompts 
for image generation.

Your task is to analyze a text description of an image and convert it into a 
well-structured JSON object that can be used to generate similar images.

The JSON output should include:
- prompt: A detailed text prompt describing the image
- style: Artistic style or genre
- colors: Array of primary, secondary, and accent colors
- composition: Description of layout and arrangement
- mood: Emotional tone or atmosphere
- subjects: Array of main subjects in the image
- technical: Object with aspect_ratio, lighting, and perspective
- metadata: Object with description and tags

Return ONLY valid JSON, no markdown formatting or code blocks.
```

## Command-Line Workflow

### Basic Image Analysis

```bash
python image_to_json_prompt.py image.jpg
```

**Process:**
1. Analyzes image using Gemini Vision API
2. Generates JSON prompt
3. Saves to `<image_name>_prompt.json`

### Description Only

```bash
python image_to_json_prompt.py image.jpg --description-only
```

Extracts only the image description without generating JSON.

### Custom Output

```bash
python image_to_json_prompt.py image.jpg -o custom_output.json
```

Saves JSON to a custom location.

### Custom Schema

```bash
python image_to_json_prompt.py image.jpg --schema custom_schema.json
```

Uses a custom JSON schema to control output structure.

## File Organization

### Workspace Structure

```
workspace/
├── descriptions/
│   ├── my-image.txt
│   └── another-image.txt
├── json_prompts/
│   ├── my-image_prompt.json
│   └── another-image_prompt.json
├── generated_images/
│   ├── generated_20240101_120000.png
│   └── generated_20240101_130000.png
└── description-to-json-prompt-system-prompt.txt
```

### File Naming Conventions

- **Descriptions**: `<name>.txt`
- **JSON Prompts**: `<name>_prompt.json`
- **Generated Images**: `generated_<timestamp>.png`

## Workflow Tips

### 1. Iterative Refinement

- Start with a basic description
- Generate JSON and review
- Edit description based on JSON output
- Regenerate to refine results

### 2. System Prompt Customization

- Modify system prompt for different output styles
- Add specific instructions for your use case
- Test with sample descriptions

### 3. Batch Processing

- Create multiple description files
- Process them sequentially
- Use consistent naming for organization

### 4. JSON Editing

- Manually refine generated JSON prompts
- Add specific technical details
- Adjust colors, mood, or composition

### 5. Image Generation

- Review JSON before generating images
- Ensure all required fields are present
- Save successful prompts for reuse

## Error Handling

### Common Issues

1. **Empty Description**
   - Error: "Description is empty!"
   - Solution: Add content to description file

2. **Invalid JSON**
   - Error: "Invalid JSON: ..."
   - Solution: Check JSON syntax, ensure valid format

3. **API Key Missing**
   - Error: "API key not provided"
   - Solution: Set `GEMINI_API_KEY` or `GOOGLE_API_KEY` in `.env`

4. **Image Generation Failed**
   - Error: "Image generation failed"
   - Solution: Check `GOOGLE_API_KEY`, verify JSON structure

### Debugging

- Check workspace files for error notes
- Review API responses in console output
- Validate JSON structure before image generation
- Ensure API keys have proper permissions

## Advanced Workflows

### Programmatic Usage

```python
from image_to_json_prompt import ImageToJSONPromptGenerator
from image_generator import generate_image_from_json
from pathlib import Path

# Initialize
generator = ImageToJSONPromptGenerator()

# Process image
result = generator.process_image("input.jpg", output_path="output.json")

# Generate image from JSON
image_path = generate_image_from_json(
    result["json_prompt"],
    Path("output_images/")
)
```

### Custom Schema Workflow

1. Create custom schema file (`custom_schema.json`)
2. Use in CLI: `--schema custom_schema.json`
3. Or in code: `generate_json_prompt(description, custom_schema=schema)`

### Integration Workflows

- Export JSON prompts for other tools
- Import descriptions from external sources
- Integrate with image databases
- Automate batch processing scripts
