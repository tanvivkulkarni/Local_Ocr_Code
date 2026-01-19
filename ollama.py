import requests
import base64
import json

def ollama_image_prompt(model, image_path, prompt):
    # Read and encode image
    with open(image_path, "rb") as img:
        img_bytes = base64.b64encode(img.read()).decode("utf-8")

    payload = {
        "model": model,
        "prompt": prompt,
        "images": [img_bytes]
    }

    response = requests.post("http://localhost:11434/api/generate", json=payload)

    # Parse only model response
    try:
        data = json.loads(response.text)
        return data.get("response", "")     # return ONLY extracted text
    except:
        return response.text



result = ollama_image_prompt(
    model="llama3.2-vision",  # IMPORTANT: vision model
    image_path="C:/work/text_detection/WhatsApp Image 2025-12-09 at 4.39.41 PM.jpeg",
    prompt="Extract all text from this image exactly as written."
)

print(result)
