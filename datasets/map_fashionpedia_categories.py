
import csv
import json
from pathlib import Path

# ==========================================
# PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

ANNOTATION_FILE = (
    PROJECT_ROOT
    / "datasets"
    / "raw"
    / "fashionpedia"
    / "annotations"
    / "instances_attributes_val2020.json"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "datasets"
    / "metadata"
    / "fashionpedia_category_mapping.csv"
)

# ==========================================
# CATEGORY MAPPING
# ==========================================

CATEGORY_GROUPS = {

    "clothing": {
        0, 1, 2, 3, 4, 5, 6,
        7, 8, 9, 10, 11, 12
    },

    "footwear": {
        20, 21, 22, 23
    },

    "accessories": {
        13, 14, 15, 16, 17,
        18, 19, 24, 25, 26
    },

    "exclude_from_standalone_retrieval": {
        27, 28, 29, 30, 31, 32,
        33, 34, 35, 36, 37, 38,
        39, 40, 41, 42, 43, 44, 45
    }
}

# ==========================================
# MAPPING REASONS
# ==========================================

MAPPING_REASONS = {
    "clothing": "Standalone clothing category",
    "footwear": "Standalone footwear or legwear category",
    "accessories": "Standalone wearable accessory category",
    "exclude_from_standalone_retrieval": (
        "Garment component, closure or decorative detail"
    )
}

# ==========================================
# MAIN FUNCTION
# ==========================================

def map_categories():

    print("\nFashionpedia Category Mapping")
    print("=" * 50)

    if not ANNOTATION_FILE.exists():
        raise FileNotFoundError(
            f"Annotation file not found: {ANNOTATION_FILE}"
        )

    with open(
        ANNOTATION_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        data = json.load(file)

    categories = data.get("categories", [])

    # Validate category IDs
    all_ids = {
        category["id"]
        for category in categories
    }

    mapped_ids = set()

    for group_ids in CATEGORY_GROUPS.values():
        mapped_ids.update(group_ids)

    if all_ids != mapped_ids:

        raise ValueError(
            "Category mapping does not match the "
            "category IDs in the annotation file."
        )

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    counts = {
        group: 0
        for group in CATEGORY_GROUPS
    }

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        fieldnames = [
            "category_id",
            "category_name",
            "supercategory",
            "level",
            "project_category",
            "retrieval_eligible",
            "mapping_reason"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for category in categories:

            category_id = category["id"]

            project_group = None

            for group, ids in CATEGORY_GROUPS.items():

                if category_id in ids:
                    project_group = group
                    break

            eligible = (
                project_group
                != "exclude_from_standalone_retrieval"
            )

            writer.writerow({

                "category_id": category_id,

                "category_name": category["name"],

                "supercategory": category["supercategory"],

                "level": category["level"],

                "project_category": project_group,

                "retrieval_eligible": eligible,

                "mapping_reason": MAPPING_REASONS[
                    project_group
                ]
            })

            counts[project_group] += 1

    # ======================================
    # SUMMARY
    # ======================================

    print("\nMapping Summary")
    print("-" * 50)

    for group, count in counts.items():

        print(f"{group}: {count}")

    print("\nTotal categories:", sum(counts.values()))

    print("\nOutput saved to:")
    print(OUTPUT_FILE)

    print("\nCategory mapping completed successfully!")

if __name__ == "__main__":
    map_categories()