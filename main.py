import os

import mlflow
from pillow_heif import register_heif_opener

from src.llm import explain_image

mlflow.set_tracking_uri("http://localhost:5000")
mlflow.set_experiment("ollama-image-explanation")

register_heif_opener()

current_path = os.getcwd()

dir_path = os.path.join(current_path, "assets", "images")

image_path = os.path.join(dir_path, "IMG_3969.HEIC")

with mlflow.start_run(run_name="ollama-image-explanation") as run:
    explanation = explain_image(image_path, content="Describe the image in 1 sentence.")
    print(explanation)