
from pathlib import Path
from PIL import Image, ImageOps, UnidentifiedImageError


SUPPORTED_FORMATS = {".jpg", ".jpeg", ".png", ".webp"}


def load_image(image_path):
    """
    Load an image, correct its orientation and convert it to RGB.
    """

    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    if image_path.suffix.lower() not in SUPPORTED_FORMATS:
        raise ValueError("Unsupported image format.")

    try:
        with Image.open(image_path) as image:
            image = ImageOps.exif_transpose(image)
            return image.convert("RGB")

    except (UnidentifiedImageError, OSError) as error:
        raise ValueError(
            f"Unable to process image: {image_path}"
        ) from error


def resize_image(image, size=(224, 224)):
    """
    Resize an image while preserving its aspect ratio.
    """

    if not isinstance(image, Image.Image):
        raise TypeError("Expected a PIL Image object.")

    image = image.convert("RGB")

    return ImageOps.pad(
        image,
        size,
        method=Image.Resampling.LANCZOS,
        color=(255, 255, 255)
    )


def preprocess_image(image_path, size=(224, 224)):
    """
    Load and resize an image for the retrieval pipeline.
    """

    image = load_image(image_path)
    image = resize_image(image, size)

    return image


if __name__ == "__main__":
    print("Image preprocessing module initialized.")
    print("Supported formats:", SUPPORTED_FORMATS)
