# Architecture Overview

## System Architecture

The JSON Prompt Agent is a Python-based application that provides a complete workflow for image analysis, prompt generation, and image creation using Google's Gemini API.

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    User Interface Layer                      │
├─────────────────────────────────────────────────────────────┤
│  ┌──────────────┐         ┌─────────────────────────────┐  │
│  │ Streamlit UI │         │   Command-Line Interface   │  │
│  │   (app.py)   │         │ (image_to_json_prompt.py)  │  │
│  └──────┬───────┘         └──────────────┬──────────────┘  │
│         │                                 │                  │
│         └──────────────┬──────────────────┘                 │
│                        │                                    │
└────────────────────────┼────────────────────────────────────┘
                         │
┌────────────────────────┼────────────────────────────────────┐
│                    Core Logic Layer                          │
├────────────────────────┼────────────────────────────────────┤
│         ┌──────────────▼──────────────┐                    │
│         │ ImageToJSONPromptGenerator   │                    │
│         │   - get_image_description()  │                    │
│         │   - generate_json_prompt()   │                    │
│         │   - process_image()          │                    │
│         └──────────────┬───────────────┘                    │
│                        │                                    │
│         ┌──────────────▼──────────────┐                    │
│         │     ImageGenerator           │                    │
│         │   - generate()               │                    │
│         └──────────────┬───────────────┘                    │
└────────────────────────┼────────────────────────────────────┘
                         │
┌────────────────────────┼────────────────────────────────────┐
│                    API Layer                                 │
├────────────────────────┼────────────────────────────────────┤
│         ┌──────────────▼──────────────┐                    │
│         │   Google Gemini API          │                    │
│         │   - Vision Model             │                    │
│         │   - Text Generation Model    │                    │
│         │   - Image Generation Model   │                    │
│         └──────────────────────────────┘                    │
└─────────────────────────────────────────────────────────────┘
```

## Component Breakdown

### 1. User Interface Layer

#### Streamlit Application (`app.py`)
- **Purpose**: Provides a web-based file manager interface
- **Features**:
  - File creation and management
  - Description → JSON → Image workflow
  - System prompt customization
  - Direct file editing
- **Workspace Structure**:
  - `workspace/descriptions/` - Text description files
  - `workspace/json_prompts/` - Generated JSON prompt files
  - `workspace/generated_images/` - Generated image files
  - `workspace/description-to-json-prompt-system-prompt.txt` - System prompt configuration

#### Command-Line Interface (`image_to_json_prompt.py`)
- **Purpose**: Script-based image processing
- **Features**:
  - Direct image analysis
  - JSON prompt generation
  - Custom schema support
  - Batch processing capability

### 2. Core Logic Layer

#### ImageToJSONPromptGenerator Class
- **Responsibilities**:
  - Image analysis using Gemini Vision API
  - Description extraction
  - JSON prompt generation from descriptions
  - Schema validation and customization
- **Models Used**:
  - `gemini-2.5-flash-image` - Vision analysis
  - `gemini-2.5-flash` - Text/JSON generation

#### ImageGenerator Class
- **Responsibilities**:
  - Image generation from JSON prompts
  - File management for generated images
  - Error handling and validation
- **Models Used**:
  - `gemini-2.5-flash-image` - Image generation

### 3. Data Flow

#### Description → JSON Flow
1. User creates/edits description file
2. System prompt is loaded (customizable)
3. Description + System prompt sent to Gemini
4. JSON prompt generated and validated
5. JSON saved to workspace

#### JSON → Image Flow
1. User selects JSON prompt file
2. JSON validated and parsed
3. JSON sent to Gemini image generation API
4. Image received and saved to workspace
5. Image displayed in UI

## Design Patterns

### 1. Factory Pattern
- `ImageToJSONPromptGenerator` and `ImageGenerator` classes encapsulate API interactions
- Single responsibility principle maintained

### 2. Strategy Pattern
- System prompt can be customized to change JSON generation behavior
- Schema customization allows different output structures

### 3. File-Based Workflow
- Simple, transparent file system for data persistence
- Easy to integrate with external tools
- Version control friendly

## Dependencies

### Core Libraries
- `google-genai` - Google Gemini API client
- `streamlit` - Web framework
- `pillow` - Image processing
- `python-dotenv` - Environment management
- `requests` - HTTP operations

### External Services
- Google Gemini API (Vision, Text, Image Generation)

## Configuration

### Environment Variables
- `GEMINI_API_KEY` - Required for image analysis and JSON generation
- `GOOGLE_API_KEY` - Required for image generation
- `GEMINI_IMAGE_MODEL` - Optional, defaults to `gemini-2.5-flash-image`

### File-Based Configuration
- System prompt stored in workspace directory
- Custom JSON schemas supported via `example_schema.json`

## Error Handling

- API errors are caught and displayed to users
- Invalid JSON is validated before saving
- Missing API keys trigger clear error messages
- Image processing errors create note files for debugging

## Extensibility

The architecture supports:
- Custom JSON schemas
- Custom system prompts
- Additional image formats (via PIL)
- Integration with other image generation APIs
- Batch processing workflows
