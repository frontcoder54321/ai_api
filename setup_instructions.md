# Setup Instructions for Hugging Face Image Generation

Dependencies: `huggingface_hub`, `pillow` (install via `pip install -r requirements.txt`)

## Available Scripts

### 1. Image-to-Image (`image_to_image_gen.py`)
- Input: Image file (e.g., `cat.png`)
- Usage: `python image_to_image_gen.py`
- Example: cat → tiger

### 2. Text-to-Image (`text_to_image_flux.py`)
- Input: Text prompt
- Usage: `python text_to_image_flux.py`
- Example: "Astronaut riding a horse" → `astronaut_horse.png` (FLUX.1-dev via fal-ai)

## Quick Start
```
pip install -r requirements.txt
python text_to_image_gen.py  # or image_to_image_gen.py
```

*All scripts have your HF token embedded and example usage commented out.*



