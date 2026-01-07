#!/usr/bin/env python3
"""
Streamlit File Manager Interface for Image Generation Workflow
Simplified: Description → JSON Prompt → Image
"""

import os
import json
from pathlib import Path
from datetime import datetime
import streamlit as st
from image_to_json_prompt import ImageToJSONPromptGenerator

# Configuration
WORKSPACE_DIR = Path("workspace")
WORKSPACE_DIR.mkdir(exist_ok=True)

DESCRIPTIONS_DIR = WORKSPACE_DIR / "descriptions"
DESCRIPTIONS_DIR.mkdir(exist_ok=True)

JSON_PROMPTS_DIR = WORKSPACE_DIR / "json_prompts"
JSON_PROMPTS_DIR.mkdir(exist_ok=True)

GENERATED_IMAGES_DIR = WORKSPACE_DIR / "generated_images"
GENERATED_IMAGES_DIR.mkdir(exist_ok=True)

SYSTEM_PROMPT_FILE = WORKSPACE_DIR / "description-to-json-prompt-system-prompt.txt"

# Page configuration
st.set_page_config(page_title="Image Generation Workflow", page_icon="🖼️", layout="wide")

# Initialize session state
if "selected_file" not in st.session_state:
    st.session_state.selected_file = None
if "file_content" not in st.session_state:
    st.session_state.file_content = ""
if "file_type" not in st.session_state:
    st.session_state.file_type = None


def load_system_prompt():
    """Load or create default system prompt."""
    if SYSTEM_PROMPT_FILE.exists():
        return SYSTEM_PROMPT_FILE.read_text(encoding="utf-8")
    else:
        default_prompt = """You are an expert at converting image descriptions into structured JSON prompts for image generation.

Your task is to analyze a text description of an image and convert it into a well-structured JSON object that can be used to generate similar images.

The JSON output should include:
- prompt: A detailed text prompt describing the image
- style: Artistic style or genre
- colors: Array of primary, secondary, and accent colors
- composition: Description of layout and arrangement
- mood: Emotional tone or atmosphere
- subjects: Array of main subjects in the image
- technical: Object with aspect_ratio, lighting, and perspective
- metadata: Object with description and tags

Return ONLY valid JSON, no markdown formatting or code blocks."""
        SYSTEM_PROMPT_FILE.write_text(default_prompt, encoding="utf-8")
        return default_prompt


def generate_json_from_description(description: str, system_prompt: str) -> dict:
    """Generate JSON prompt from description using system prompt."""
    try:
        generator = ImageToJSONPromptGenerator()

        prompt = f"""{system_prompt}

Image Description:
{description}

Generate the JSON prompt now:"""

        response = generator.client.models.generate_content(
            model=generator.json_model_name,
            contents=prompt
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
    except Exception as e:
        raise Exception(f"Failed to generate JSON: {e}")


def generate_image_from_json(json_prompt: dict) -> str:
    """Generate image from JSON prompt. Returns path to generated image."""
    try:
        from image_generator import generate_image_from_json as gen_img

        return gen_img(json_prompt, GENERATED_IMAGES_DIR)
    except ImportError:
        note_file = (
            GENERATED_IMAGES_DIR
            / f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_note.txt"
        )
        note_file.write_text(
            f"Image generation requested for:\n{json.dumps(json_prompt, indent=2)}\n\n"
            "To enable image generation:\n"
            "1. Set GOOGLE_API_KEY in .env file",
            encoding="utf-8",
        )
        return str(note_file)
    except Exception as e:
        note_file = (
            GENERATED_IMAGES_DIR
            / f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_error.txt"
        )
        note_file.write_text(
            f"Image generation failed:\n{str(e)}\n\n"
            f"JSON Prompt:\n{json.dumps(json_prompt, indent=2)}",
            encoding="utf-8",
        )
        raise


def get_files_by_type(directory: Path, extension: str):
    """Get all files with given extension from directory."""
    return sorted(
        [f for f in directory.glob(f"*.{extension}")],
        key=lambda x: x.stat().st_mtime,
        reverse=True,
    )


# Header
st.title("🖼️ Image Generation Workflow")
st.markdown("**Description** → **JSON Prompt** → **Image**")

# Sidebar
with st.sidebar:
    st.header("📝 Create Description")

    new_file_name = st.text_input("New Description File", placeholder="my-image")
    if st.button("➕ Create", use_container_width=True):
        if new_file_name:
            file_path = DESCRIPTIONS_DIR / f"{new_file_name}.txt"
            if file_path.exists():
                st.error("File already exists!")
            else:
                file_path.write_text("", encoding="utf-8")
                st.success(f"Created!")
                st.rerun()
        else:
            st.warning("Enter a file name")

    st.markdown("---")

    st.header("⚙️ System Prompt")
    st.caption("Controls description → JSON conversion")

    system_prompt = st.text_area(
        "System Prompt",
        value=load_system_prompt(),
        height=200,
        label_visibility="collapsed",
    )

    if st.button("💾 Save", use_container_width=True):
        SYSTEM_PROMPT_FILE.write_text(system_prompt, encoding="utf-8")
        st.success("Saved!")

# Main content
col1, col2 = st.columns([1, 2])

with col1:
    st.header("📂 Files")

    # Description files
    st.subheader("📝 Descriptions")
    description_files = get_files_by_type(DESCRIPTIONS_DIR, "txt")

    if not description_files:
        st.info("Create a description file →")
    else:
        for file_path in description_files:
            file_name = file_path.name
            col_a, col_b = st.columns([4, 1])
            with col_a:
                if st.button(
                    f"📄 {file_name}", key=f"desc_{file_name}", use_container_width=True
                ):
                    st.session_state.selected_file = str(file_path)
                    st.session_state.file_type = "description"
                    st.session_state.file_content = file_path.read_text(
                        encoding="utf-8"
                    )
                    st.rerun()
            with col_b:
                if st.button("🗑️", key=f"del_desc_{file_name}"):
                    file_path.unlink()
                    if st.session_state.selected_file == str(file_path):
                        st.session_state.selected_file = None
                        st.session_state.file_content = ""
                    st.rerun()

    st.markdown("---")

    # JSON prompt files
    st.subheader("📋 JSON Prompts")
    json_files = get_files_by_type(JSON_PROMPTS_DIR, "json")

    if not json_files:
        st.info("Generate from description →")
    else:
        for file_path in json_files:
            file_name = file_path.name
            col_a, col_b = st.columns([4, 1])
            with col_a:
                if st.button(
                    f"📋 {file_name}", key=f"json_{file_name}", use_container_width=True
                ):
                    st.session_state.selected_file = str(file_path)
                    st.session_state.file_type = "json"
                    st.session_state.file_content = file_path.read_text(
                        encoding="utf-8"
                    )
                    st.rerun()
            with col_b:
                if st.button("🗑️", key=f"del_json_{file_name}"):
                    file_path.unlink()
                    if st.session_state.selected_file == str(file_path):
                        st.session_state.selected_file = None
                        st.session_state.file_content = ""
                    st.rerun()

    st.markdown("---")

    # Generated images
    st.subheader("🖼️ Images")
    image_files = list(GENERATED_IMAGES_DIR.glob("*.png")) + list(
        GENERATED_IMAGES_DIR.glob("*.jpg")
    )
    image_files = sorted(image_files, key=lambda x: x.stat().st_mtime, reverse=True)

    if not image_files:
        st.info("Generate from JSON →")
    else:
        for file_path in image_files[:5]:  # Show last 5
            st.image(str(file_path), caption=file_path.name, use_container_width=True)

with col2:
    st.header("✏️ Editor")

    if st.session_state.selected_file:
        file_path = Path(st.session_state.selected_file)
        file_name = file_path.name

        st.subheader(file_name)

        if st.session_state.file_type == "description":
            # Description file editor
            edited_content = st.text_area(
                "Description",
                value=st.session_state.file_content,
                height=300,
                label_visibility="collapsed",
            )

            col_save, col_gen = st.columns([1, 1])
            with col_save:
                if st.button("💾 Save", use_container_width=True):
                    file_path.write_text(edited_content, encoding="utf-8")
                    st.session_state.file_content = edited_content
                    st.success("Saved!")

            with col_gen:
                if st.button(
                    "🚀 Generate JSON", type="primary", use_container_width=True
                ):
                    if not edited_content.strip():
                        st.error("Description is empty!")
                    else:
                        try:
                            with st.spinner("Generating JSON prompt..."):
                                json_prompt = generate_json_from_description(
                                    edited_content, system_prompt
                                )

                                json_file_name = file_path.stem + "_prompt.json"
                                json_file_path = JSON_PROMPTS_DIR / json_file_name
                                json_file_path.write_text(
                                    json.dumps(
                                        json_prompt, indent=2, ensure_ascii=False
                                    ),
                                    encoding="utf-8",
                                )

                                st.success(f"✅ Generated: {json_file_name}")
                                st.json(json_prompt)

                                st.session_state.selected_file = str(json_file_path)
                                st.session_state.file_type = "json"
                                st.session_state.file_content = (
                                    json_file_path.read_text(encoding="utf-8")
                                )
                                st.rerun()
                        except Exception as e:
                            st.error(f"Error: {e}")

        elif st.session_state.file_type == "json":
            # JSON file editor/viewer
            try:
                json_data = json.loads(st.session_state.file_content)
                edited_json = st.text_area(
                    "JSON",
                    value=json.dumps(json_data, indent=2, ensure_ascii=False),
                    height=300,
                    label_visibility="collapsed",
                )

                col_save, col_gen = st.columns([1, 1])
                with col_save:
                    if st.button("💾 Save", use_container_width=True):
                        try:
                            json.loads(edited_json)
                            file_path.write_text(edited_json, encoding="utf-8")
                            st.session_state.file_content = edited_json
                            st.success("Saved!")
                        except json.JSONDecodeError as e:
                            st.error(f"Invalid JSON: {e}")

                with col_gen:
                    if st.button(
                        "🎨 Generate Image", type="primary", use_container_width=True
                    ):
                        try:
                            json_data = json.loads(edited_json)
                            with st.spinner("🎨 Generating image..."):
                                result_path = generate_image_from_json(json_data)

                                if result_path.endswith(".txt"):
                                    st.warning("⚠️ Set GOOGLE_API_KEY in .env")
                                    with open(result_path, "r") as f:
                                        st.text(f.read())
                                else:
                                    st.success("✅ Image generated!")
                                    st.image(result_path, use_container_width=True)
                                    st.caption(f"Saved: {result_path}")

                                st.rerun()
                        except Exception as e:
                            st.error(f"Error: {e}")

                st.markdown("---")
                st.json(json_data)

            except json.JSONDecodeError:
                st.error("Invalid JSON")
                edited_content = st.text_area(
                    "Raw Content",
                    value=st.session_state.file_content,
                    height=300,
                    label_visibility="collapsed",
                )
                if st.button("💾 Save", use_container_width=True):
                    file_path.write_text(edited_content, encoding="utf-8")
                    st.session_state.file_content = edited_content
                    st.success("Saved!")
    else:
        st.info("👈 Select a file to start")
