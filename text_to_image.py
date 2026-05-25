import os
from huggingface_hub import InferenceClient
from PIL import Image

# Your Hugging Face token should be stored in an environment variable.
HF_TOKEN = os.getenv("HF_TOKEN", "hf_YOUR_TOKEN_HERE")

client = InferenceClient(
    provider="fal-ai",
    api_key=HF_TOKEN,
)

if __name__ == "__main__":
    # Run text-to-image generation only when executed directly.
    image = client.text_to_image(
        "Asfasdf sdfasdf a hgfdas",
        model="black-forest-labs/FLUX.1-dev",
    )

    # Save the result
    image.save("astronaut_horse.png")
    print("Image saved as astronaut_horse.png")

