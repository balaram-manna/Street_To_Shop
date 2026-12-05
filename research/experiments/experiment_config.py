
from pathlib import Path


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]


# Dataset configuration
DATASET_CONFIG = {
    "dataset_root": PROJECT_ROOT / "datasets",
    "processed_dir": PROJECT_ROOT / "datasets" / "processed",
    "metadata_dir": PROJECT_ROOT / "datasets" / "metadata",
}


# Model configurations
MODEL_CONFIG = {
    "clip": {
        "name": "CLIP ViT-B/32",
        "model_id": "openai/clip-vit-base-patch32",
        "embedding_dimension": 512,
    },

    # Future baseline model
    "cnn": {
        "name": "CNN Baseline",
        "model_id": None,
        "embedding_dimension": None,
    },
}


# Retrieval experiment settings
EXPERIMENT_CONFIG = {
    "top_k_values": [1, 5, 10, 20],

    "metrics": [
        "Precision@K",
        "Recall@K",
        "mAP",
    ],

    "similarity_method": "cosine",

    "image_size": (224, 224),

    "random_seed": 42,
}


# Output directories
RESULTS_DIR = PROJECT_ROOT / "research" / "results"

RESULTS_DIR.mkdir(
    parents=True,
    exist_ok=True
)


if __name__ == "__main__":

    print("Street to Shop Experiment Configuration")
    print("=" * 45)

    print("\nDataset directory:")
    print(DATASET_CONFIG["processed_dir"])

    print("\nAvailable models:")

    for model in MODEL_CONFIG.values():
        print("-", model["name"])

    print("\nTop-K values:")
    print(EXPERIMENT_CONFIG["top_k_values"])

    print("\nEvaluation metrics:")
    print(EXPERIMENT_CONFIG["metrics"])

    print("\nResults directory:")
    print(RESULTS_DIR)

    print("\nConfiguration loaded successfully!")
