
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

from PIL import Image, ImageOps
from torchvision.models import resnet50, ResNet50_Weights


class ResNetEncoder:

    def __init__(self):

        self.device = torch.device(
            "cuda" if torch.cuda.is_available() else "cpu"
        )

        print("Loading ResNet50 model...")
        print("Using device:", self.device)

        # Load pretrained ImageNet weights
        self.weights = ResNet50_Weights.DEFAULT

        self.model = resnet50(weights=self.weights)

        # Remove classification layer to extract features
        self.model.fc = nn.Identity()

        self.model.to(self.device)
        self.model.eval()

        # Use official ImageNet preprocessing
        self.transform = self.weights.transforms()

        print("ResNet50 loaded successfully!")

    def encode_image(self, image):
        """
        Extract a normalized 2048-dimensional feature vector.

        Accepts a PIL Image or an image file path.
        """

        if isinstance(image, (str, Path)):

            image_path = Path(image)

            if not image_path.exists():
                raise FileNotFoundError(
                    f"Image not found: {image_path}"
                )

            with Image.open(image_path) as img:
                image = ImageOps.exif_transpose(img).convert("RGB")

        elif isinstance(image, Image.Image):

            image = image.convert("RGB")

        else:

            raise TypeError(
                "Input must be a file path or PIL Image."
            )

        # Apply ResNet50 preprocessing
        image_tensor = self.transform(image)

        # Add batch dimension
        image_tensor = image_tensor.unsqueeze(0).to(self.device)

        # Extract image features
        with torch.no_grad():

            features = self.model(image_tensor)

            # Normalize feature vector
            features = F.normalize(
                features,
                p=2,
                dim=1
            )

        return features.cpu().squeeze(0).numpy()


if __name__ == "__main__":

    encoder = ResNetEncoder()

    sample_image = Image.new(
        "RGB",
        (640, 480),
        color="white"
    )

    embedding = encoder.encode_image(sample_image)

    print("\nResNet50 embedding generated successfully!")
    print("Embedding shape:", embedding.shape)
    print("Data type:", embedding.dtype)
    print("Embedding norm:", np.linalg.norm(embedding))
