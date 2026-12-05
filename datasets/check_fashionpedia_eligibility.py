
import csv
import json
from collections import defaultdict, Counter
from pathlib import Path

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

ANNOTATION_FILE = (
    PROJECT_ROOT
    / "datasets"
    / "raw"
    / "fashionpedia"
    / "annotations"
    / "instances_attributes_val2020.json"
)

CATEGORY_MAPPING_FILE = (
    PROJECT_ROOT
    / "datasets"
    / "metadata"
    / "fashionpedia_category_mapping.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "datasets"
    / "metadata"
    / "fashionpedia_image_eligibility.csv"
)

# --------------------------------------------------
# LICENSE REVIEW RULES
# --------------------------------------------------

LICENSE_STATUS = {
    0: "review_required",
    1: "review_required",
    2: "modification_restricted",
    3: "review_required",
    4: "modification_restricted",
    5: "review_required",
    6: "individual_verification_required",
    7: "source_terms_review_required",
    8: "source_terms_review_required",
    9: "source_terms_review_required",
    10: "source_terms_review_required",
    11: "permission_not_established",
}

# --------------------------------------------------
# LOAD CATEGORY MAPPING
# --------------------------------------------------

def load_category_mapping():
    mapping = {}

    with open(
        CATEGORY_MAPPING_FILE,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:
            category_id = int(row["category_id"])

            mapping[category_id] = {
                "category_name": row["category_name"],
                "project_category": row["project_category"],
                "retrieval_eligible": row["retrieval_eligible"]
            }

    return mapping

# --------------------------------------------------
# MAIN ELIGIBILITY CHECK
# --------------------------------------------------

def main():

    if not ANNOTATION_FILE.exists():
        raise FileNotFoundError(
            f"Annotation file not found: {ANNOTATION_FILE}"
        )

    if not CATEGORY_MAPPING_FILE.exists():
        raise FileNotFoundError(
            f"Category mapping file not found: {CATEGORY_MAPPING_FILE}"
        )

    print("Loading Fashionpedia annotations...")

    with open(
        ANNOTATION_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        data = json.load(file)

    category_mapping = load_category_mapping()

    images = data["images"]
    annotations = data["annotations"]

    categories = {
        category["id"]: category["name"]
        for category in data["categories"]
    }

    licenses = {
        license_info["id"]: license_info["name"]
        for license_info in data["licenses"]
    }

    # Group annotations by image
    image_annotations = defaultdict(list)

    for annotation in annotations:
        image_annotations[annotation["image_id"]].append(annotation)

    results = []

    for image in images:

        image_id = image["id"]
        license_id = image.get("license", -1)

        annotations_for_image = image_annotations.get(
            image_id, []
        )

        mapped_categories = set()
        eligible_categories = set()
        excluded_categories = set()

        for annotation in annotations_for_image:

            category_id = annotation["category_id"]

            category_info = category_mapping.get(category_id)

            if category_info is None:
                continue

            project_category = category_info["project_category"]

            mapped_categories.add(project_category)

            if category_info["retrieval_eligible"].lower() == "true":
                eligible_categories.add(project_category)
            else:
                excluded_categories.add(project_category)

        license_name = licenses.get(
            license_id,
            "unknown"
        )

        license_status = LICENSE_STATUS.get(
            license_id,
            "unknown_license_review_required"
        )

        results.append({

            "image_id": image_id,

            "file_name": image["file_name"],

            "width": image.get("width"),

            "height": image.get("height"),

            "license_id": license_id,

            "license_name": license_name,

            "license_status": license_status,

            "annotation_count": len(annotations_for_image),

            "project_categories": "|".join(
                sorted(mapped_categories)
            ),

            "eligible_categories": "|".join(
                sorted(eligible_categories)
            ),

            "excluded_categories": "|".join(
                sorted(excluded_categories)
            ),

            # This is only a screening result.
            # It is NOT legal permission or final approval.
            "ml_usage_approved": "NO",

            "image_modification_approved": "NO",

            "final_permission_verified": "NO",

        })

    # --------------------------------------------------
    # SAVE CSV
    # --------------------------------------------------

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    fieldnames = [
        "image_id",
        "file_name",
        "width",
        "height",
        "license_id",
        "license_name",
        "license_status",
        "annotation_count",
        "project_categories",
        "eligible_categories",
        "excluded_categories",
        "ml_usage_approved",
        "image_modification_approved",
        "final_permission_verified"
    ]

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(results)

    # --------------------------------------------------
    # SUMMARY
    # --------------------------------------------------

    license_counts = Counter(
        row["license_id"]
        for row in results
    )

    status_counts = Counter(
        row["license_status"]
        for row in results
    )

    print("\nFashionpedia Eligibility Audit")
    print("--------------------------------")

    print("Total images:", len(results))
    print("Total annotations:", len(annotations))

    print("\nLicense distribution:")

    for license_id, count in sorted(license_counts.items()):
        print(
            f"License ID {license_id}: {count} images"
        )

    print("\nLicense review status:")

    for status, count in status_counts.items():
        print(f"{status}: {count}")

    print("\nOutput saved to:")
    print(OUTPUT_FILE)

    print(
        "\nIMPORTANT: This audit does not grant "
        "permission to use any image for ML."
    )

if __name__ == "__main__":
    main()