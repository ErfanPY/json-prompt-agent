# Contributing to JSON Prompt Agent

Thank you for your interest in contributing to JSON Prompt Agent! This document provides guidelines and instructions for contributing.

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and help them learn
- Focus on constructive feedback
- Respect different viewpoints and experiences

## How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- A clear, descriptive title
- Steps to reproduce the issue
- Expected vs actual behavior
- Environment details (OS, Python version, etc.)
- Screenshots if applicable

### Suggesting Features

Feature suggestions are welcome! Please include:
- A clear description of the feature
- Use cases and examples
- Potential implementation approach (if you have ideas)

### Pull Requests

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/json-prompt-agent.git
   cd json-prompt-agent
   ```

2. **Create a branch**
   ```bash
   git checkout -b feature/your-feature-name
   # or
   git checkout -b fix/your-bug-fix
   ```

3. **Make your changes**
   - Follow existing code style
   - Add comments for complex logic
   - Update documentation if needed
   - Test your changes

4. **Commit your changes**
   ```bash
   git add .
   git commit -m "Description of your changes"
   ```
   
   Use clear, descriptive commit messages:
   - Start with a verb (Add, Fix, Update, Remove)
   - Keep it concise but informative
   - Reference issue numbers if applicable

5. **Push and create Pull Request**
   ```bash
   git push origin feature/your-feature-name
   ```
   
   Then create a Pull Request on GitHub with:
   - Clear title and description
   - Reference to related issues
   - Screenshots for UI changes

## Development Setup

1. **Clone and setup**
   ```bash
   git clone https://github.com/yourusername/json-prompt-agent.git
   cd json-prompt-agent
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

3. **Test your changes**
   ```bash
   # Test CLI
   python image_to_json_prompt.py test_image.jpg --description-only
   
   # Test web interface
   streamlit run app.py
   ```

## Code Style Guidelines

### Python

- Follow PEP 8 style guide
- Use meaningful variable and function names
- Add docstrings for classes and functions
- Keep functions focused and small
- Use type hints where appropriate

### Documentation

- Update README.md for user-facing changes
- Update CURSOR/ documentation for architectural changes
- Add inline comments for complex logic
- Keep code examples up to date

### File Structure

- Keep related functionality together
- Use clear, descriptive file names
- Organize imports: standard library, third-party, local

## Project Structure

```
json-prompt-agent/
├── app.py                    # Streamlit web interface
├── image_to_json_prompt.py   # Core image analysis module
├── image_generator.py        # Image generation module
├── requirements.txt          # Python dependencies
├── README.md                 # Main documentation
├── CONTRIBUTING.md          # This file
├── .env.example             # Environment template
├── example_schema.json      # Example JSON schema
├── docs/                    # Documentation assets
│   └── images/
└── CURSOR/                  # Detailed documentation
    ├── ARCHITECTURE.md
    ├── API.md
    ├── WORKFLOW.md
    ├── SETUP.md
    └── COMPONENTS.md
```

## Areas for Contribution

- **Bug fixes**: Check open issues
- **Documentation**: Improve clarity and examples
- **Testing**: Add unit tests or integration tests
- **Features**: Discuss in issues before implementing
- **Performance**: Optimize API calls or processing
- **UI/UX**: Improve Streamlit interface
- **Examples**: Add more use cases and examples

## Security

- **Never commit API keys or secrets**
- Use `.env` file (already in .gitignore)
- Report security vulnerabilities privately
- Don't expose sensitive data in issues or PRs

## Questions?

- Open an issue for questions
- Check existing documentation in `CURSOR/` folder
- Review closed issues for similar questions

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

Thank you for contributing! 🎉
