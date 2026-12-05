
import torch
import torch.nn.functional as F

from pathlib import Path
from PIL import Image
from transformers import CLIPModel, CLIPProcessor

# Support both direct script execution and package imports
try:
    from .preprocessing.image_preprocessing import (
        preprocess_image,
        resize_image
    )
except ImportError:
    from preprocessing.image_preprocessing import (
        preprocess_image,
        resize_image
    )


class CLIPEncoder:

    def __init__(self, model_name="openai/clip-vit-base-patch32"):

        self.device = torch.device(
            "cuda" if torch.cuda.is_available() else "cpu"
        )

        print(f"Loading CLIP model: {model_name}")
        print(f"Using device: {self.device}")

        self.processor = CLIPProcessor.from_pretrained(model_name)
        self.model = CLIPModel.from_pretrained(model_name)

        self.model.to(self.device)
        self.model.eval()

        print("CLIP model loaded successfully!")

    def encode_image(self, image):
        """
        Convert an image into a normalized CLIP embedding.

        Accepts:
        - Image file path (str or Path)
        - PIL Image object

        Returns:
        - 512-dimensional normalized NumPy embedding
        """

        # Preprocess image file paths
        if isinstance(image, (str, Path)):
            image = preprocess_image(image)

        # Preprocess an existing PIL image
        elif isinstance(image, Image.Image):
            image = resize_image(image)

        else:
            raise TypeError(
                "Input must be a file path or PIL Image."
            )

        # Convert image into CLIP input tensors
        inputs = self.processor(
            images=image,
            return_tensors="pt"
        )

        inputs = {
            key: value.to(self.device)
            for key, value in inputs.items()
        }

        with torch.no_grad():

            features = self.model.get_image_features(**inputs)

            # Handle different Transformers output formats
            if hasattr(features, "pooler_output"):
                features = features.pooler_output

            elif hasattr(features, "image_embeds"):
                features = features.image_embeds

            # Normalize embedding
            features = F.normalize(
                features,
                p=2,
                dim=-1
            )

        return features.cpu().squeeze(0).numpy()


if __name__ == "__main__":

    encoder = CLIPEncoder()

    print("\nCLIP encoder initialized successfully.")
