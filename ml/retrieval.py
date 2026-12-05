
from pathlib import Path

from clip_encoder import CLIPEncoder
from image_database import ImageDatabase


class FashionRetrieval:

    def __init__(self, database_path="ml/embeddings/image_database.npz"):

        print("Initializing Fashion Retrieval System...")

        self.encoder = CLIPEncoder()
        self.database = ImageDatabase(database_path)

        self.database.load()

        print("Fashion Retrieval System ready!")
        print("Indexed images:", self.database.count())

    def search(self, query_image, top_k=5):
        """
        Retrieve visually similar fashion images.

        Args:
            query_image: Image path or PIL Image.
            top_k: Number of results.

        Returns:
            List of image paths and similarity scores.
        """

        if top_k < 1:
            raise ValueError("top_k must be at least 1.")

        # Generate query image embedding
        query_embedding = self.encoder.encode_image(query_image)

        # Search the image database
        results = self.database.search(
            query_embedding=query_embedding,
            top_k=top_k
        )

        return results


if __name__ == "__main__":

    retrieval = FashionRetrieval()

    # Example query image
    query_path = Path("datasets/processed/clothing/sample_shirt.jpg")

    if query_path.exists():

        results = retrieval.search(
            query_image=query_path,
            top_k=4
        )

        print("\nFashion Retrieval Results")
        print("=" * 45)

        for rank, result in enumerate(results, start=1):

            print(f"\nRank: {rank}")
            print("Image:", result["image_path"])
            print("Similarity:", round(result["similarity"], 4))

    else:
        print("Query image not found:", query_path)
