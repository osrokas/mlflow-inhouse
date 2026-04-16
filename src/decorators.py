import inspect
import functools

from mlflow import get_current_active_span, trace

from src.utils import image_to_base64

def image_trace_ollama(func):
    """Decorator to trace image inputs in Ollama interactions using MLflow."""

    # Load mlflow tracing decorator
    @trace()
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)

        # Use inspect to get function argumentss
        sig = inspect.signature(func)
        bound = sig.bind(*args, **kwargs)
        bound.apply_defaults()

        # Extract image path and content from function arguments
        image_path = bound.arguments.get("image_path")
        content = bound.arguments.get("content")
        model = bound.arguments.get("model")

        # Convert image to base64 if image path is provided
        image_b64 = image_to_base64(image_path)

        # Get the current active span and log the image input as a base64 string
        span = get_current_active_span()

        # Log the image input as a base64 string in the span's inputs
        try:
            prompt = content or "Describe the image in 1 sentence."
            message_content = [{"type": "text", "text": prompt}]
            if image_b64:
                message_content.append(
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:image/jpeg;base64,{image_b64}"},
                    }
                )
            # Log the messages and model as inputs to the span
            span.set_inputs(
                {
                    "messages": [
                        {
                            "role": "user",
                            "content": message_content,
                        }
                    ],
                    "model": model,
                }
            )
        except Exception as e:
            print({"error": f"Failed to trace message inputs: {str(e)}"})

        return result 

    return wrapper

