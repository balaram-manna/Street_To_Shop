
import csv
import hashlib
from pathlib import Path

from PIL import Image, ImageOps, UnidentifiedImageError


# Project directories
PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATASET_DIRS = [
    PROJECT_ROOT / "datasets" / "raw",
    PROJECT_ROOT / "datasets" / "processed"
]

METADATA_FILE = (
    PROJECT_ROOT
    / "datasets"
    / "metadata"
    / "dataset_metadata.csv"
)

SUPPORTED_FORMATS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp"
}


def calculate_hash(image_path):
    """Calculate SHA-256 hash of an image."""

    sha256 = hashlib.sha256()

    with open(image_path, "rb") as image_file:
        for chunk in iter(lambda: image_file.read(8192), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def load_metadata():
    """Load image metadata from CSV."""

    if not METADATA_FILE.exists():
        raise FileNotFoundError(
            f"Metadata file not found: {METADATA_FILE}"
        )

    metadata = {}

    with open(
        METADATA_FILE,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as csv_file:

        reader = csv.DictReader(csv_file)

        required_columns = {
            "image_id",
            "image_path",
            "source_dataset",
            "category",
            "subcategory",
            "split",
            "source_url",
            "license",
            "usage_permission"
        }

        if not required_columns.issubset(
            set(reader.fieldnames or [])
        ):
            raise ValueError(
                "Metadata CSV is missing required columns."
            )

        for row in reader:

            image_path = row["image_path"].strip()

            if image_path:
                normalized_path = image_path.replace("\\", "/")
                metadata[normalized_path] = row

    return metadata


def validate_image(image_path):
    """Check whether an image can be opened and verified."""

    try:

        with Image.open(image_path) as image:
            image.verify()

        # Check that the image can also be decoded
        with Image.open(image_path) as image:
            image = ImageOps.exif_transpose(image)
            image.load()

        return True

    except (UnidentifiedImageError, OSError, ValueError):
        return False


def validate_dataset():

    print("\nStreet to Shop Dataset Validation")
    print("=" * 50)

    metadata = load_metadata()

    image_files = []

    for directory in DATASET_DIRS:

        if directory.exists():

            image_files.extend(
                path
                for path in directory.rglob("*")
                if path.is_file()
                and path.suffix.lower() in SUPPORTED_FORMATS
            )

    image_files.sort()

    print("Images discovered:", len(image_files))
    print("Metadata records:", len(metadata))

    valid_images = 0
    corrupted_images = []
    duplicate_images = []
    missing_metadata = []

    seen_hashes = {}

    for index, image_path in enumerate(image_files, start=1):

        relative_path = image_path.relative_to(
            PROJECT_ROOT
        ).as_posix()

        print(
            f"\n[{index}/{len(image_files)}] "
            f"Checking: {relative_path}"
        )

        if not validate_image(image_path):

            corrupted_images.append(relative_path)
            print("Status: CORRUPTED OR UNREADABLE")
            continue

        valid_images += 1
        print("Status: VALID")

        # Duplicate detection
        image_hash = calculate_hash(image_path)

        if image_hash in seen_hashes:

            duplicate_images.append({
                "image": relative_path,
                "duplicate_of": seen_hashes[image_hash]
            })

            print(
                "Duplicate of:",
                seen_hashes[image_hash]
            )

        else:
            seen_hashes[image_hash] = relative_path

        # Metadata validation
        if relative_path not in metadata:

            missing_metadata.append(relative_path)
            print("Metadata: MISSING")

        else:

            row = metadata[relative_path]

            required_values = [
                "image_id",
                "source_dataset",
                "category",
                "license",
                "usage_permission"
            ]

            missing_fields = [
                field
                for field in required_values
                if not row.get(field, "").strip()
            ]

            if missing_fields:
                print(
                    "Metadata fields missing:",
                    ", ".join(missing_fields)
                )
            else:
                print("Metadata: COMPLETE")

    # Find metadata records pointing to missing files
    invalid_metadata_paths = []

    for relative_path in metadata:

        full_path = PROJECT_ROOT / relative_path

        if not full_path.is_file():
            invalid_metadata_paths.append(relative_path)

    # Final report
    print("\nDataset Validation Summary")
    print("=" * 50)

    print("Total images:", len(image_files))
    print("Valid images:", valid_images)
    print("Corrupted images:", len(corrupted_images))
    print("Duplicate images:", len(duplicate_images))
    print("Images missing metadata:", len(missing_metadata))
    print(
        "Metadata paths without files:",
        len(invalid_metadata_paths)
    )

    if corrupted_images:
        print("\nCorrupted images:")
        for path in corrupted_images:
            print("-", path)

    if duplicate_images:
        print("\nDuplicate images:")
        for item in duplicate_images:
            print(
                f"- {item['image']} duplicates "
                f"{item['duplicate_of']}"
            )

    if missing_metadata:
        print("\nImages missing metadata:")
        for path in missing_metadata:
            print("-", path)

    if invalid_metadata_paths:
        print("\nMetadata paths without files:")
        for path in invalid_metadata_paths:
            print("-", path)

    print("\nDataset validation completed!")


if __name__ == "__main__":
    validate_dataset()
