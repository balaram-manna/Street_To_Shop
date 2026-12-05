
import os
import numpy as np


class ImageDatabase:

    def __init__(
        self,
        database_path="ml/embeddings/image_database.npz",
        embedding_dim=512
    ):

        if embedding_dim < 1:
            raise ValueError("Embedding dimension must be positive.")

        self.database_path = str(database_path)
        self.embedding_dim = embedding_dim

        self.image_paths = []
        self.embeddings = []

    def add_image(self, image_path, embedding):
        """Add or update an image embedding."""

        image_path = str(image_path)

        embedding = np.asarray(
            embedding,
            dtype=np.float32
        ).flatten()

        if embedding.size != self.embedding_dim:
            raise ValueError(
                f"Expected {self.embedding_dim}-dimensional embedding."
            )

        if not np.all(np.isfinite(embedding)):
            raise ValueError("Embedding contains invalid values.")

        norm = np.linalg.norm(embedding)

        if norm == 0:
            raise ValueError("Embedding cannot be a zero vector.")

        embedding = embedding / norm

        if image_path in self.image_paths:

            index = self.image_paths.index(image_path)
            self.embeddings[index] = embedding

        else:

            self.image_paths.append(image_path)
            self.embeddings.append(embedding)

    def save(self):
        """Save image paths and embeddings."""

        directory = os.path.dirname(self.database_path)

        if directory:
            os.makedirs(directory, exist_ok=True)

        embedding_array = (
            np.stack(self.embeddings).astype(np.float32)
            if self.embeddings
            else np.empty(
                (0, self.embedding_dim),
                dtype=np.float32
            )
        )

        np.savez_compressed(
            self.database_path,
            image_paths=np.asarray(self.image_paths, dtype=str),
            embeddings=embedding_array
        )

        print(f"Database saved: {self.database_path}")
        print(f"Total images: {len(self.image_paths)}")
        print(f"Embedding dimensions: {self.embedding_dim}")

    def load(self):
        """Load and validate the saved database."""

        if not os.path.exists(self.database_path):
            raise FileNotFoundError(
                f"Database not found: {self.database_path}"
            )

        with np.load(self.database_path, allow_pickle=False) as data:

            image_paths = data["image_paths"].tolist()
            embeddings = data["embeddings"]

        if (
            embeddings.ndim != 2
            or embeddings.shape[1] != self.embedding_dim
        ):
            raise ValueError(
                f"Expected database embeddings with "
                f"{self.embedding_dim} dimensions."
            )

        if len(image_paths) != len(embeddings):
            raise ValueError(
                "Image paths and embeddings count do not match."
            )

        if not np.all(np.isfinite(embeddings)):
            raise ValueError("Database contains invalid values.")

        if len(embeddings) > 0:

            norms = np.linalg.norm(embeddings, axis=1)

            if np.any(norms == 0):
                raise ValueError(
                    "Database contains zero embeddings."
                )

            embeddings = embeddings / norms[:, np.newaxis]

        self.image_paths = image_paths
        self.embeddings = list(
            embeddings.astype(np.float32)
        )

        print(f"Loaded {len(self.image_paths)} images.")
        print(f"Embedding dimensions: {self.embedding_dim}")

    def search(self, query_embedding, top_k=5):
        """Find the top K most similar images."""

        if top_k < 1:
            raise ValueError("top_k must be at least 1.")

        if not self.image_paths:
            return []

        query = np.asarray(
            query_embedding,
            dtype=np.float32
        ).flatten()

        if query.size != self.embedding_dim:
            raise ValueError(
                f"Query embedding must have "
                f"{self.embedding_dim} dimensions."
            )

        if not np.all(np.isfinite(query)):
            raise ValueError("Query contains invalid values.")

        query_norm = np.linalg.norm(query)

        if query_norm == 0:
            raise ValueError("Query cannot be a zero vector.")

        query = query / query_norm

        database = np.stack(self.embeddings)

        scores = database @ query

        indices = np.argsort(scores)[::-1][:top_k]

        return [
            {
                "image_path": self.image_paths[index],
                "similarity": float(scores[index])
            }
            for index in indices
        ]

    def count(self):
        """Return the number of indexed images."""
        return len(self.image_paths)


if __name__ == "__main__":

    database = ImageDatabase()

    print("Image database initialized.")
    print("Embedding dimensions:", database.embedding_dim)
    print("Number of images:", database.count())
