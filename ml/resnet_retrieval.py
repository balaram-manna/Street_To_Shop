
from pathlib import Path

from resnet_encoder import ResNetEncoder
from image_database import ImageDatabase


class ResNetRetrieval:

    def __init__(
        self,
        database_path="ml/embeddings/resnet_database.npz"
    ):

        print("Initializing ResNet50 Retrieval System...")

        self.encoder = ResNetEncoder()

        self.database = ImageDatabase(
            database_path=database_path,
            embedding_dim=2048
        )

        self.database.load()

        print("ResNet50 Retrieval System ready!")
        print("Indexed images:", self.database.count())

    def search(self, query_image, top_k=5):
        """Retrieve visually similar images using ResNet50."""

        if top_k < 1:
            raise ValueError("top_k must be at least 1.")

        query_embedding = self.encoder.encode_image(query_image)

        results = self.database.search(
            query_embedding=query_embedding,
            top_k=top_k
        )

        return results


if __name__ == "__main__":

    retrieval = ResNetRetrieval()

    query_path = Path(
        "datasets/processed/clothing/sample_shirt.jpg"
    )

    if query_path.exists():

        results = retrieval.search(
            query_image=query_path,
            top_k=4
        )

        print("\nResNet50 Retrieval Results")
        print("=" * 45)

        for rank, result in enumerate(results, start=1):

            print(f"\nRank: {rank}")
            print("Image:", result["image_path"])
            print(
                "Similarity:",
                round(result["similarity"], 4)
            )

    else:
        print("Query image not found:", query_path)
