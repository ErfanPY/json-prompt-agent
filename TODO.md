# TODO List

## Features to Implement

### 1. Image Paste and JSON Prompt Generation
- [ ] Add image paste functionality to web interface
- [ ] Support drag-and-drop image upload
- [ ] Allow clipboard image paste (Ctrl+V / Cmd+V)
- [ ] Automatically analyze pasted image and generate JSON prompt
- [ ] Display image preview before processing
- [ ] Show processing status and progress
- [ ] Save pasted images to workspace for reference

**Implementation Notes:**
- Use Streamlit's file uploader with image preview
- Integrate with existing `ImageToJSONPromptGenerator` class
- Add image validation (format, size limits)
- Create temporary storage for pasted images

---

### 2. Settings Page for System Prompt Management
- [ ] Create dedicated Settings page/section in Streamlit app
- [ ] Allow editing multiple system prompts (for different use cases)
- [ ] Save/load system prompt presets
- [ ] Preview system prompt effects before applying
- [ ] Export/import system prompt configurations
- [ ] Add system prompt templates (default, detailed, minimal, etc.)
- [ ] Show system prompt history/versioning

**Implementation Notes:**
- Add new Streamlit page: `pages/settings.py`
- Create system prompt manager class
- Store prompts in `workspace/system_prompts/` directory
- Add UI for prompt selection and editing
- Implement preset management

---

### 3. Enhanced CLI Interface
- [ ] Improve CLI with better argument parsing
- [ ] Add interactive CLI mode with prompts
- [ ] Support batch processing of multiple images
- [ ] Add progress bars and better output formatting
- [ ] Implement CLI configuration file support
- [ ] Add CLI commands for managing system prompts
- [ ] Create CLI workflow automation scripts
- [ ] Add verbose/debug modes

**Implementation Notes:**
- Enhance `image_to_json_prompt.py` with click or argparse improvements
- Add batch processing loop
- Create CLI config file (`.json-prompt-agent.json`)
- Add colored output with rich or colorama
- Implement progress indicators

---

### 4. Node and Graph Workflow Editing Interface
- [ ] Design node-based workflow system
- [ ] Create visual workflow editor (using React Flow, Cytoscape.js, or similar)
- [ ] Implement node types:
  - [ ] Image Input Node (upload/paste image)
  - [ ] Description Node (text input)
  - [ ] JSON Generator Node (description → JSON)
  - [ ] Image Generator Node (JSON → Image)
  - [ ] System Prompt Node (custom prompts)
  - [ ] Filter/Transform Nodes (JSON manipulation)
- [ ] Add workflow save/load functionality
- [ ] Implement workflow execution engine
- [ ] Add node connection validation
- [ ] Create workflow templates/examples
- [ ] Export workflows as JSON/YAML

**Implementation Notes:**
- Consider using Streamlit components or separate React app
- Design workflow data structure (JSON schema)
- Create workflow execution engine
- Implement node validation and error handling
- Add workflow visualization library integration
- Store workflows in `workspace/workflows/` directory

---

## Additional Improvements

### Documentation
- [ ] Add screenshots for new features
- [ ] Update README with new feature descriptions
- [ ] Create video tutorials
- [ ] Add API examples for new features

### Testing
- [ ] Add unit tests for new features
- [ ] Create integration tests for workflows
- [ ] Add end-to-end tests for web interface

### Performance
- [ ] Optimize image processing pipeline
- [ ] Add caching for API responses
- [ ] Implement async processing for batch operations

### UI/UX
- [ ] Improve error messages and user feedback
- [ ] Add keyboard shortcuts
- [ ] Implement dark mode
- [ ] Add responsive design for mobile devices

---

## Priority Order

1. **High Priority**: Image paste feature (#1) - Most requested and straightforward
2. **High Priority**: Settings page (#2) - Improves usability significantly
3. **Medium Priority**: Enhanced CLI (#3) - Builds on existing functionality
4. **Low Priority**: Node/Graph interface (#4) - Most complex, requires significant architecture changes

---

## Notes

- All features should maintain backward compatibility
- Consider user feedback before implementing complex features
- Test thoroughly with real API keys before release
- Document all new features in CURSOR/ documentation folder
