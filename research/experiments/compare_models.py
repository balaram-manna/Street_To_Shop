
import sys
from pathlib import Path

# --------------------------------------------------
# 1. Project paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]
ML_DIR = PROJECT_ROOT / "ml"

sys.path.insert(0, str(ML_DIR))

from clip_encoder import CLIPEncoder
from resnet_encoder import ResNetEncoder
from image_database import ImageDatabase


# --------------------------------------------------
# 2. Experiment configuration
# --------------------------------------------------

QUERY_IMAGE = (
    PROJECT_ROOT
    / "datasets"
    / "processed"
    / "clothing"
    / "sample_shirt.jpg"
)

TOP_K = 3

CLIP_DATABASE_PATH = (
    PROJECT_ROOT / "ml" / "embeddings" / "image_database.npz"
)

RESNET_DATABASE_PATH = (
    PROJECT_ROOT / "ml" / "embeddings" / "resnet_database.npz"
)


# --------------------------------------------------
# 3. Helper functions
# --------------------------------------------------

def resolve_image_path(image_path):
    """Convert relative or absolute image paths to resolved paths."""

    path = Path(image_path)

    if not path.is_absolute():
        path = PROJECT_ROOT / path

    return path.resolve()


def get_results_by_path(results):
    """Create a dictionary using normalized image paths as keys."""

    result_map = {}

    for result in results:
        image_path = resolve_image_path(result["image_path"])
        result_map[str(image_path)] = result

    return result_map


def display_results(model_name, results):
    """Display ranked retrieval results."""

    print(f"\n{model_name} Results")
    print("-" * 60)

    if not results:
        print("No matching gallery images found.")
        return

    for rank, result in enumerate(results, start=1):
        print(f"\nRank: {rank}")
        print("Image:", result["image_path"])
        print("Similarity:", round(float(result["similarity"]), 4))


# --------------------------------------------------
# 4. Main experiment
# --------------------------------------------------

def run_model_comparison():

    print("\nCLIP vs ResNet50 Model Comparison")
    print("=" * 60)

    # Validate query image
    if not QUERY_IMAGE.exists():
        raise FileNotFoundError(
            f"Query image not found: {QUERY_IMAGE}"
        )

    # Validate database files
    if not CLIP_DATABASE_PATH.exists():
        raise FileNotFoundError(
            f"CLIP database not found: {CLIP_DATABASE_PATH}"
        )

    if not RESNET_DATABASE_PATH.exists():
        raise FileNotFoundError(
            f"ResNet database not found: {RESNET_DATABASE_PATH}"
        )

    # Initialize encoders
    print("\nInitializing CLIP...")
    clip_encoder = CLIPEncoder()

    print("\nInitializing ResNet50...")
    resnet_encoder = ResNetEncoder()

    # Load databases
    print("\nLoading image databases...")

    clip_database = ImageDatabase(
        database_path=str(CLIP_DATABASE_PATH),
        embedding_dim=512
    )

    resnet_database = ImageDatabase(
        database_path=str(RESNET_DATABASE_PATH),
        embedding_dim=2048
    )

    clip_database.load()
    resnet_database.load()

    clip_count = clip_database.count()
    resnet_count = resnet_database.count()

    print("CLIP database images:", clip_count)
    print("ResNet database images:", resnet_count)

    if clip_count == 0 or resnet_count == 0:
        raise ValueError("One or both databases are empty.")

    # Generate query embeddings
    print("\nGenerating query embeddings...")

    clip_embedding = clip_encoder.encode_image(QUERY_IMAGE)
    resnet_embedding = resnet_encoder.encode_image(QUERY_IMAGE)

    # Search complete databases
    print("\nSearching both databases...")

    clip_results = clip_database.search(
        clip_embedding,
        top_k=clip_count
    )

    resnet_results = resnet_database.search(
        resnet_embedding,
        top_k=resnet_count
    )

    # Normalize paths
    clip_map = get_results_by_path(clip_results)
    resnet_map = get_results_by_path(resnet_results)

    # Exclude the query image from both galleries
    query_path = str(QUERY_IMAGE.resolve())

    clip_map.pop(query_path, None)
    resnet_map.pop(query_path, None)

    # Find common gallery images
    clip_paths = set(clip_map.keys())
    resnet_paths = set(resnet_map.keys())

    common_paths = clip_paths.intersection(resnet_paths)

    print("\nGallery verification")
    print("-" * 60)
    print("CLIP gallery images:", len(clip_paths))
    print("ResNet gallery images:", len(resnet_paths))
    print("Common gallery images:", len(common_paths))

    if clip_paths != resnet_paths:
        print("\nWARNING: The two databases do not contain identical galleries.")

        print("\nImages only in CLIP:")
        for path in sorted(clip_paths - resnet_paths):
            print(path)

        print("\nImages only in ResNet:")
        for path in sorted(resnet_paths - clip_paths):
            print(path)

    if not common_paths:
        raise ValueError(
            "No common gallery images found. "
            "Rebuild both databases using the same dataset."
        )

    # Restrict both models to the same gallery
    clip_common_results = [
        clip_map[path] for path in common_paths
    ]

    resnet_common_results = [
        resnet_map[path] for path in common_paths
    ]

    # Sort independently by each model's similarity
    clip_common_results.sort(
        key=lambda item: item["similarity"],
        reverse=True
    )

    resnet_common_results.sort(
        key=lambda item: item["similarity"],
        reverse=True
    )

    # Apply the same Top-K limit
    effective_top_k = min(TOP_K, len(common_paths))

    clip_common_results = clip_common_results[:effective_top_k]
    resnet_common_results = resnet_common_results[:effective_top_k]

    # Display results
    display_results(
        "CLIP ViT-B/32",
        clip_common_results
    )

    display_results(
        "ResNet50",
        resnet_common_results
    )

    # Experiment summary
    print("\nExperiment Summary")
    print("=" * 60)

    print("Query image:", QUERY_IMAGE.name)
    print("CLIP database size:", clip_count)
    print("ResNet database size:", resnet_count)
    print("Shared gallery size:", len(common_paths))
    print("Top-K evaluated:", effective_top_k)

    print("\nBoth models were evaluated using the same gallery images.")
    print("Similarity scores are model-specific and should not be")
    print("directly compared as if they were the same measurement.")

    print("\nModel comparison completed!")


if __name__ == "__main__":
    run_model_comparison()
