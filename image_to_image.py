import os
from huggingface_hub import InferenceClient
from PIL import Image

# Your Hugging Face token should be stored in an environment variable.
HF_TOKEN = os.getenv("HF_TOKEN", "hf_YOUR_TOKEN_HERE")

# Initialize client with token
client = InferenceClient(
    provider="fal-ai",
    api_key=HF_TOKEN,
)

def generate_image(input_image_path, output_image_path, prompt="Turn the cat into a tiger."):
    if not os.path.exists(input_image_path):
        print(f"Error: Input image {input_image_path} not found. Please provide a cat.png or similar.")
        return
    
    # Load input image
    with open(input_image_path, "rb") as image_file:
        input_image = image_file.read()

    # Run image-to-image generation
    output_image = client.image_to_image(
        input_image,
        prompt=prompt,
        model="black-forest-labs/FLUX.2-dev",
    )

    # Save the result
    output_image.save(output_image_path)
    print(f"Image saved as {output_image_path}")

# Example usage (commented out, as per instructions not to run)
# generate_image("cat.png", "cat_to_tiger.png")

