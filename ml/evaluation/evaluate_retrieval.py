
import sys
from pathlib import Path

# Allow importing modules from the ml directory
ML_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ML_DIR))

from similarity import (
    precision_at_k,
    recall_at_k,
    average_precision,
    mean_average_precision
)


def evaluate_query(
    retrieved_labels,
    relevant_label,
    total_relevant,
    k=5
):
    """Evaluate retrieval performance for one query."""

    precision = precision_at_k(
        retrieved_labels,
        relevant_label,
        k
    )

    recall = recall_at_k(
        retrieved_labels,
        relevant_label,
        total_relevant,
        k
    )

    ap = average_precision(
        retrieved_labels,
        relevant_label,
        total_relevant
    )

    return {
        "precision_at_k": precision,
        "recall_at_k": recall,
        "average_precision": ap
    }


def evaluate_dataset(query_results, k=5):
    """Evaluate multiple queries and calculate mean metrics."""

    if not query_results:
        raise ValueError("No query results provided.")

    evaluated_queries = []

    for query in query_results:

        metrics = evaluate_query(
            retrieved_labels=query["retrieved_labels"],
            relevant_label=query["relevant_label"],
            total_relevant=query["total_relevant"],
            k=k
        )

        evaluated_queries.append(metrics)

    map_score = mean_average_precision([
        {
            "retrieved_labels": query["retrieved_labels"],
            "relevant_label": query["relevant_label"],
            "total_relevant": query["total_relevant"]
        }
        for query in query_results
    ])

    mean_precision = sum(
        item["precision_at_k"] for item in evaluated_queries
    ) / len(evaluated_queries)

    mean_recall = sum(
        item["recall_at_k"] for item in evaluated_queries
    ) / len(evaluated_queries)

    return {
        "precision_at_k": mean_precision,
        "recall_at_k": mean_recall,
        "map": map_score,
        "total_queries": len(query_results)
    }


if __name__ == "__main__":

    # Demonstration data only.
    # These labels are illustrative, not benchmark annotations.

    sample_queries = [
        {
            "retrieved_labels": [
                "clothing",
                "footwear",
                "clothing",
                "accessories",
                "clothing"
            ],
            "relevant_label": "clothing",
            "total_relevant": 4
        },
        {
            "retrieved_labels": [
                "footwear",
                "clothing",
                "footwear",
                "accessories",
                "footwear"
            ],
            "relevant_label": "footwear",
            "total_relevant": 3
        }
    ]

    results = evaluate_dataset(
        query_results=sample_queries,
        k=3
    )

    print("\nStreet to Shop - Retrieval Evaluation")
    print("=" * 45)

    print("Total queries:", results["total_queries"])

    print(
        f"Mean Precision@3: "
        f"{results['precision_at_k']:.4f}"
    )

    print(
        f"Mean Recall@3: "
        f"{results['recall_at_k']:.4f}"
    )

    print(
        f"Mean Average Precision (mAP): "
        f"{results['map']:.4f}"
    )
