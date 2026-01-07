# Setup Guide

## Prerequisites

- **Python**: 3.8 or higher
- **Google Gemini API Key**: Required for image analysis and JSON generation
- **Google API Key**: Required for image generation (can be same as Gemini key)
- **Internet Connection**: Required for API calls

## Installation Steps

### 1. Clone or Navigate to Repository

```bash
cd json-prompt-agent
```

### 2. Create Virtual Environment (Recommended)

```bash
# Using venv
python3 -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

**Dependencies:**
- `google-genai>=0.3.0` - Google Gemini API client
- `python-dotenv>=1.0.0` - Environment variable management
- `pillow>=10.0.0` - Image processing
- `streamlit>=1.28.0` - Web framework
- `requests>=2.31.0` - HTTP library

### 4. Get API Keys

#### Google Gemini API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated API key

#### Google API Key (for Image Generation)

- Can use the same Gemini API key, or
- Get a separate key from [Google Cloud Console](https://console.cloud.google.com/)

### 5. Configure Environment Variables

#### Option A: Using .env File (Recommended)

1. Copy the example file:
```bash
cp .env.example .env
```

2. Edit `.env` file:
```bash
GEMINI_API_KEY=your_gemini_api_key_here
GOOGLE_API_KEY=your_google_api_key_here
```

**Note:** If using the same key for both, set both variables to the same value.

#### Option B: Export Environment Variables

```bash
export GEMINI_API_KEY=your_api_key_here
export GOOGLE_API_KEY=your_api_key_here
```

**Note:** These will only persist for the current terminal session. Add to your shell profile (`~/.bashrc`, `~/.zshrc`, etc.) for persistence.

### 6. Verify Installation

#### Test Command-Line Interface

```bash
python image_to_json_prompt.py --help
```

Should display help information.

#### Test API Connection

Create a simple test script:

```python
import os
from dotenv import load_dotenv
import google.genai as genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    client = genai.Client(api_key=api_key)
    print("✅ API key loaded successfully")
else:
    print("❌ API key not found")
```

## Workspace Setup

The application automatically creates a workspace directory structure:

```
workspace/
├── descriptions/          # Text description files
├── json_prompts/          # Generated JSON prompt files
├── generated_images/      # Generated image files
└── description-to-json-prompt-system-prompt.txt  # System prompt config
```

These directories are created automatically on first run.

## Running the Application

### Web Interface (Recommended)

```bash
streamlit run app.py
```

Or:

```bash
python -m streamlit run app.py
```

The application will:
1. Start a local server
2. Automatically open in your browser at `http://localhost:8501`
3. Create workspace directories if they don't exist

### Command-Line Interface

```bash
# Basic usage
python image_to_json_prompt.py path/to/image.jpg

# With options
python image_to_json_prompt.py image.jpg -o output.json --schema custom_schema.json
```

## Troubleshooting

### Common Issues

#### 1. Module Not Found Error

**Error:**
```
ModuleNotFoundError: No module named 'google.genai'
```

**Solution:**
```bash
pip install -r requirements.txt
```

#### 2. API Key Not Found

**Error:**
```
ValueError: API key not provided
```

**Solution:**
- Check `.env` file exists and contains `GEMINI_API_KEY`
- Verify environment variables are set: `echo $GEMINI_API_KEY`
- Ensure `.env` file is in the project root directory

#### 3. Permission Denied

**Error:**
```
PermissionError: [Errno 13] Permission denied
```

**Solution:**
- Check file/directory permissions
- Ensure workspace directory is writable
- Run with appropriate permissions if needed

#### 4. Streamlit Not Starting

**Error:**
```
Port 8501 is already in use
```

**Solution:**
```bash
# Kill existing Streamlit process
pkill -f streamlit

# Or use different port
streamlit run app.py --server.port 8502
```

#### 5. Image Generation Fails

**Error:**
```
ValueError: GOOGLE_API_KEY not set
```

**Solution:**
- Ensure `GOOGLE_API_KEY` is set in `.env`
- Verify API key has image generation permissions
- Check API key is valid and not expired

### Verification Checklist

- [ ] Python 3.8+ installed (`python --version`)
- [ ] Dependencies installed (`pip list | grep google-genai`)
- [ ] `.env` file created and configured
- [ ] API keys are valid and have proper permissions
- [ ] Workspace directories are writable
- [ ] Internet connection is available
- [ ] Port 8501 is available (for Streamlit)

## Development Setup

### For Contributors

1. Fork the repository
2. Clone your fork:
```bash
git clone https://github.com/yourusername/json-prompt-agent.git
cd json-prompt-agent
```

3. Create a development branch:
```bash
git checkout -b feature/your-feature-name
```

4. Install development dependencies (if any):
```bash
pip install -r requirements-dev.txt  # If exists
```

5. Make your changes
6. Test your changes
7. Submit a pull request

### Testing

Run basic functionality tests:

```bash
# Test image analysis (requires test image)
python image_to_json_prompt.py test_image.jpg --description-only

# Test Streamlit app
streamlit run app.py
```

## Platform-Specific Notes

### Linux

- Ensure `python3` and `pip3` are available
- May need to install `python3-venv` package
- Use `source venv/bin/activate` to activate virtual environment

### macOS

- Python 3 usually pre-installed
- May need to install via Homebrew: `brew install python3`
- Use `source venv/bin/activate` to activate virtual environment

### Windows

- Install Python from [python.org](https://www.python.org/)
- Use `venv\Scripts\activate` to activate virtual environment
- Use backslashes in paths: `python image_to_json_prompt.py path\to\image.jpg`

## Next Steps

After setup:

1. Read [WORKFLOW.md](./WORKFLOW.md) for usage instructions
2. Check [API.md](./API.md) for programmatic usage
3. Review [ARCHITECTURE.md](./ARCHITECTURE.md) for system overview
4. Start creating descriptions and generating images!

## Support

For issues or questions:
- Check existing GitHub issues
- Review documentation files
- Verify API key permissions
- Check Google Gemini API status
