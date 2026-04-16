from ollama import chat
from src.utils import image_to_base64
from src.decorators import image_trace_ollama

@image_trace_ollama
def explain_image(image_path, content, model: str="gemma4:31b-cloud",) -> str:

    if not content:
        content = "Describe the image in 1 sentence."

    image_b64 = image_to_base64(image_path)
    
    response = chat(
        model=model,
        messages=[
            {
                'role': 'user',
                'content': content,
                'images': [image_b64],  # Pass base64-encoded image(s)
            }
        ],
    )


    return response.message.content