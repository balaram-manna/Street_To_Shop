
from pathlib import Path
import sys

# --------------------------------------------------
# 1. Project paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]
ML_DIR = PROJECT_ROOT / "ml"

sys.path.insert(0, str(ML_DIR))

from resnet_encoder import ResNetEncoder
from image_database import ImageDatabase


DATASET_DIR = PROJECT_ROOT / "datasets" / "processed"

DATABASE_PATH = (
    PROJECT_ROOT / "ml" / "embeddings" / "resnet_database.npz"
)

SUPPORTED_FORMATS = {".jpg", ".jpeg", ".png", ".webp"}


# --------------------------------------------------
# 2. Build ResNet50 image index
# --------------------------------------------------

def build_resnet_index():

    print("\nStarting Street to Shop ResNet50 Indexing")
    print("=" * 55)

    if not DATASET_DIR.exists():
        raise FileNotFoundError(
            f"Dataset directory not found: {DATASET_DIR}"
        )

    # Discover images
    image_paths = sorted(
        path
        for path in DATASET_DIR.rglob("*")
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_FORMATS
    )

    if not image_paths:
        print("No images found in the dataset directory.")
        return

    print("Dataset directory:", DATASET_DIR)
    print("Images discovered:", len(image_paths))

    # Initialize encoder
    print("\nLoading ResNet50 encoder...")
    encoder = ResNetEncoder()

    # Initialize a fresh database
    database = ImageDatabase(
        database_path=str(DATABASE_PATH),
        embedding_dim=2048
    )

    successful = 0
    failed = 0

    # Extract image embeddings
    for index, image_path in enumerate(image_paths, start=1):

        try:
            embedding = encoder.encode_image(image_path)

            # Store project-relative image path
            relative_path = image_path.relative_to(
                PROJECT_ROOT
            ).as_posix()

            database.add_image(
                image_path=relative_path,
                embedding=embedding
            )

            successful += 1

            print(
                f"[{index}/{len(image_paths)}] "
                f"Indexed: {relative_path}"
            )

        except Exception as error:

            failed += 1

            print(
                f"[{index}/{len(image_paths)}] "
                f"Failed: {image_path.name} | {error}"
            )

    # Save database
    if successful > 0:

        DATABASE_PATH.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        database.save()

    # Summary
    print("\nResNet50 Indexing Summary")
    print("=" * 55)

    print("Total discovered:", len(image_paths))
    print("Successfully indexed:", successful)
    print("Failed:", failed)
    print("Database image count:", database.count())
    print("Database saved at:", DATABASE_PATH)

    print("\nResNet50 indexing completed!")


if __name__ == "__main__":
    build_resnet_index()
