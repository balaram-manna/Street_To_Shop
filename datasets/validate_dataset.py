
import csv
import hashlib
from collections import Counter
from pathlib import Path

from PIL import Image, ImageOps, UnidentifiedImageError


# ==================================================
# 1. PROJECT CONFIGURATION
# ==================================================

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

REQUIRED_COLUMNS = {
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

REQUIRED_VALUES = [
    "image_id",
    "source_dataset",
    "category",
    "license",
    "usage_permission"
]


# ==================================================
# 2. HASH CALCULATION
# ==================================================

def calculate_hash(image_path):
    """Calculate SHA-256 hash of an image."""

    sha256 = hashlib.sha256()

    with open(image_path, "rb") as image_file:

        for chunk in iter(
            lambda: image_file.read(8192),
            b""
        ):
            sha256.update(chunk)

    return sha256.hexdigest()


# ==================================================
# 3. LOAD AND VALIDATE METADATA
# ==================================================

def load_metadata():

    if not METADATA_FILE.exists():
        raise FileNotFoundError(
            f"Metadata file not found: {METADATA_FILE}"
        )

    metadata = {}
    duplicate_paths = []
    duplicate_ids = []
    missing_fields = []

    seen_ids = set()

    with open(
        METADATA_FILE,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as csv_file:

        reader = csv.DictReader(csv_file)

        columns = set(reader.fieldnames or [])

        if not REQUIRED_COLUMNS.issubset(columns):

            missing_columns = (
                REQUIRED_COLUMNS - columns
            )

            raise ValueError(
                "Metadata CSV is missing columns: "
                + ", ".join(sorted(missing_columns))
            )

        for row_number, row in enumerate(
            reader,
            start=2
        ):

            image_path = (
                row.get("image_path") or ""
            ).strip().replace("\\", "/")

            image_id = (
                row.get("image_id") or ""
            ).strip()

            if not image_path:
                missing_fields.append({
                    "row": row_number,
                    "fields": ["image_path"]
                })
                continue

            if image_path in metadata:
                duplicate_paths.append(image_path)
                continue

            metadata[image_path] = row

            if image_id:

                if image_id in seen_ids:
                    duplicate_ids.append(image_id)

                seen_ids.add(image_id)

            empty_fields = [
                field
                for field in REQUIRED_VALUES
                if not (row.get(field) or "").strip()
            ]

            if empty_fields:
                missing_fields.append({
                    "row": row_number,
                    "fields": empty_fields
                })

    return (
        metadata,
        duplicate_paths,
        duplicate_ids,
        missing_fields
    )


# ==================================================
# 4. IMAGE VALIDATION
# ==================================================

def validate_image(image_path):
    """Check image integrity and readability."""

    try:

        with Image.open(image_path) as image:
            image.verify()

        with Image.open(image_path) as image:

            image = ImageOps.exif_transpose(image)
            image.load()

            if image.width <= 0 or image.height <= 0:
                return False

        return True

    except (
        UnidentifiedImageError,
        OSError,
        ValueError
    ):
        return False


# ==================================================
# 5. DATASET IMAGE DISCOVERY
# ==================================================

def discover_images():

    image_files = []

    for directory in DATASET_DIRS:

        if not directory.exists():
            print(
                "Warning: Dataset directory missing:",
                directory
            )
            continue

        image_files.extend(
            path
            for path in directory.rglob("*")
            if path.is_file()
            and path.suffix.lower() in SUPPORTED_FORMATS
        )

    return sorted(image_files)


# ==================================================
# 6. MAIN VALIDATION
# ==================================================

def validate_dataset():

    print("\nSTREET TO SHOP DATASET VALIDATION")
    print("=" * 60)

    try:

        (
            metadata,
            duplicate_paths,
            duplicate_ids,
            metadata_missing_fields
        ) = load_metadata()

    except (FileNotFoundError, ValueError, csv.Error) as error:

        print("\nMetadata loading failed:", error)
        return

    image_files = discover_images()

    print("\nImages discovered:", len(image_files))
    print("Metadata records:", len(metadata))

    valid_images = 0
    corrupted_images = []
    duplicate_images = []
    missing_metadata = []
    metadata_without_files = []

    seen_hashes = {}

    # ----------------------------------------------
    # Validate discovered images
    # ----------------------------------------------

    for index, image_path in enumerate(
        image_files,
        start=1
    ):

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

        # SHA-256 duplicate detection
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

        # Metadata verification
        if relative_path not in metadata:

            missing_metadata.append(relative_path)

            print("Metadata: MISSING")

        else:

            print("Metadata: FOUND")

    # ----------------------------------------------
    # Find metadata records without actual files
    # ----------------------------------------------

    for relative_path in metadata:

        full_path = (
            PROJECT_ROOT / relative_path
        ).resolve()

        if not full_path.is_relative_to(
            PROJECT_ROOT.resolve()
        ):
            metadata_without_files.append(
                relative_path
            )
            continue

        if not full_path.is_file():

            metadata_without_files.append(
                relative_path
            )

    # ----------------------------------------------
    # Final report
    # ----------------------------------------------

    print("\nDATASET VALIDATION SUMMARY")
    print("=" * 60)

    print("Total images:", len(image_files))
    print("Valid images:", valid_images)

    print(
        "Corrupted images:",
        len(corrupted_images)
    )

    print(
        "Duplicate images:",
        len(duplicate_images)
    )

    print(
        "Images missing metadata:",
        len(missing_metadata)
    )

    print(
        "Metadata paths without files:",
        len(metadata_without_files)
    )

    print(
        "Duplicate metadata paths:",
        len(duplicate_paths)
    )

    print(
        "Duplicate image IDs:",
        len(duplicate_ids)
    )

    print(
        "Metadata records with missing fields:",
        len(metadata_missing_fields)
    )

    # ----------------------------------------------
    # Detailed errors
    # ----------------------------------------------

    if corrupted_images:

        print("\nCORRUPTED IMAGES")

        for path in corrupted_images:
            print("-", path)

    if duplicate_images:

        print("\nDUPLICATE IMAGES")

        for item in duplicate_images:

            print(
                f"- {item['image']} duplicates "
                f"{item['duplicate_of']}"
            )

    if missing_metadata:

        print("\nIMAGES MISSING METADATA")

        for path in missing_metadata:
            print("-", path)

    if metadata_without_files:

        print("\nMETADATA PATHS WITHOUT FILES")

        for path in metadata_without_files:
            print("-", path)

    if duplicate_paths:

        print("\nDUPLICATE METADATA PATHS")

        for path in duplicate_paths:
            print("-", path)

    if duplicate_ids:

        print("\nDUPLICATE IMAGE IDs")

        for image_id, count in Counter(
            duplicate_ids
        ).items():

            print(f"- {image_id}: repeated {count} time(s)")

    if metadata_missing_fields:

        print("\nMETADATA RECORDS WITH MISSING FIELDS")

        for item in metadata_missing_fields:

            print(
                f"- CSV row {item['row']}: "
                + ", ".join(item["fields"])
            )

    print("\nDataset validation completed!")


# ==================================================
# 7. EXECUTION
# ==================================================

if __name__ == "__main__":
    validate_dataset()
