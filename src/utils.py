import io
import base64

from PIL import Image


def image_to_base64(image_path):
    # # Read + encode image
    with Image.open(image_path) as img:
        img.verify()
        img = Image.open(image_path)
        img = img.convert("RGB")
        # Compress image to reduce size
        img.thumbnail((1024, 1024), Image.LANCZOS)
        buffered = io.BytesIO()
        img.save(buffered, format="JPEG")
        image_b64 = base64.b64encode(buffered.getvalue()).decode("utf-8")
        
        return image_b64