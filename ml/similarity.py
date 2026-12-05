
import numpy as np


def cosine_similarity(embedding1, embedding2):
    """Calculate cosine similarity between two embeddings."""

    vector1 = np.asarray(embedding1, dtype=np.float32).flatten()
    vector2 = np.asarray(embedding2, dtype=np.float32).flatten()

    if vector1.shape != vector2.shape:
        raise ValueError("Both embeddings must have the same dimensions.")

    if not np.all(np.isfinite(vector1)) or not np.all(np.isfinite(vector2)):
        raise ValueError("Embeddings must contain finite values.")

    norm1 = np.linalg.norm(vector1)
    norm2 = np.linalg.norm(vector2)

    if norm1 == 0 or norm2 == 0:
        raise ValueError("Cannot compare zero-vector embeddings.")

    return float(np.dot(vector1, vector2) / (norm1 * norm2))


def find_most_similar(query_embedding, database_embeddings, top_k=5):
    """Find the top K most similar images."""

    if top_k < 1:
        raise ValueError("top_k must be at least 1.")

    results = []

    for image_path, image_embedding in database_embeddings.items():

        score = cosine_similarity(query_embedding, image_embedding)

        results.append({
            "image_path": image_path,
            "similarity": score
        })

    results.sort(
        key=lambda item: item["similarity"],
        reverse=True
    )

    return results[:top_k]


def precision_at_k(retrieved_labels, relevant_label, k):
    """
    Calculate Precision@K.

    retrieved_labels: labels of retrieved images in ranked order.
    relevant_label: category considered relevant to the query.
    """

    if k < 1:
        raise ValueError("k must be at least 1.")

    top_results = retrieved_labels[:k]

    if not top_results:
        return 0.0

    relevant_count = sum(
        label == relevant_label for label in top_results
    )

    return relevant_count / len(top_results)


def recall_at_k(retrieved_labels, relevant_label, total_relevant, k):
    """Calculate Recall@K."""

    if k < 1:
        raise ValueError("k must be at least 1.")

    if total_relevant < 0:
        raise ValueError("total_relevant cannot be negative.")

    if total_relevant == 0:
        return 0.0

    top_results = retrieved_labels[:k]

    relevant_count = sum(
        label == relevant_label for label in top_results
    )

    return relevant_count / total_relevant


def average_precision(retrieved_labels, relevant_label, total_relevant):
    """Calculate Average Precision for one query."""

    if total_relevant < 0:
        raise ValueError("total_relevant cannot be negative.")

    if total_relevant == 0:
        return 0.0

    relevant_found = 0
    precision_sum = 0.0

    for rank, label in enumerate(retrieved_labels, start=1):

        if label == relevant_label:

            relevant_found += 1
            precision_sum += relevant_found / rank

    return precision_sum / total_relevant


def mean_average_precision(query_results):
    """
    Calculate mAP across multiple queries.

    query_results:
    List of dictionaries containing:
    retrieved_labels, relevant_label, total_relevant.
    """

    if not query_results:
        return 0.0

    average_precisions = []

    for query in query_results:

        ap = average_precision(
            query["retrieved_labels"],
            query["relevant_label"],
            query["total_relevant"]
        )

        average_precisions.append(ap)

    return float(np.mean(average_precisions))


if __name__ == "__main__":

    # Example retrieval labels
    retrieved = [
        "clothing",
        "footwear",
        "clothing",
        "accessories",
        "clothing"
    ]

    relevant_label = "clothing"
    total_relevant = 4

    print("Precision@3:", precision_at_k(
        retrieved, relevant_label, 3
    ))

    print("Recall@3:", recall_at_k(
        retrieved, relevant_label, total_relevant, 3
    ))

    print("Average Precision:", average_precision(
        retrieved, relevant_label, total_relevant
    ))
