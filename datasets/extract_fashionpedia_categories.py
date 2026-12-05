
import csv
import json
from pathlib import Path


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
    / "fashionpedia_categories.csv"
)


def extract_categories():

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

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "category_id",
                "category_name",
                "supercategory",
                "level",
                "taxonomy_id"
            ]
        )

        writer.writeheader()

        for category in categories:

            writer.writerow({
                "category_id": category.get("id"),
                "category_name": category.get("name"),
                "supercategory": category.get("supercategory"),
                "level": category.get("level"),
                "taxonomy_id": category.get("taxonomy_id")
            })

    print("Fashionpedia category extraction completed!")
    print("Total categories:", len(categories))
    print("Output file:", OUTPUT_FILE)


if __name__ == "__main__":
    extract_categories()
