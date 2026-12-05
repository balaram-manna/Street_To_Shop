
# Street to Shop - Research Experiment Protocol

## 1. Research Objective

To evaluate and compare two pretrained image feature extraction models for fashion image retrieval:

1. CLIP ViT-B/32
2. ResNet50

The objective is to investigate how effectively each model retrieves visually relevant fashion products from a gallery using a query image.

## 2. Models Under Evaluation

| Model | Architecture | Feature Dimensions |
|---|---|---:|
| CLIP ViT-B/32 | Vision Transformer | 512 |
| ResNet50 | Convolutional Neural Network | 2048 |

Both models use pretrained weights.

## 3. Dataset

Planned datasets:

- DeepFashion2: Consumer-to-shop clothing retrieval.
- Fashionpedia: Clothing and wearable accessory coverage.

Additional project-created sample images may be used for initial software testing.

Important:
- Sample images are not benchmark datasets.
- Dataset licensing conditions must be respected.
- Restricted images must not be redistributed.
- Dataset train, validation and test splits must be preserved where provided.

## 4. Experimental Setup

The comparison will use:

- The same query images for both models.
- The same gallery images.
- Separate embedding databases for each model.
- Cosine similarity for ranking.
- Consistent relevance annotations.
- Identical retrieval evaluation rules.

Query images must be excluded from their own gallery results.

## 5. Evaluation Metrics

### Precision@K

Measures the proportion of relevant images among the top K retrieved results.

### Recall@K

Measures the proportion of all relevant gallery images retrieved within the top K results.

### Average Precision (AP)

Measures ranking quality by considering precision at the ranks where relevant images appear.

### Mean Average Precision (mAP)

Calculates the mean AP across all evaluated queries.

## 6. Additional Evaluation

The following aspects will also be investigated:

- Category-wise retrieval performance.
- Similarity ranking behaviour.
- Image feature extraction time.
- Retrieval latency.
- Performance differences between clothing and accessories.

## 7. Top-K Values

The planned evaluation values are:

- K = 1
- K = 5
- K = 10
- K = 20

## 8. Research Reproducibility

The experiments should record:

- Model name and pretrained weights.
- Dataset version and source.
- Dataset split.
- Number of query images.
- Number of gallery images.
- Embedding dimensions.
- Hardware and execution device.
- Random seed where applicable.
- Evaluation metric results.

## 9. Current Experiment Status

| Experiment | Status |
|---|---|
| CLIP feature extraction | Completed |
| ResNet50 feature extraction | Completed |
| Separate embedding databases | Completed |
| Initial retrieval tests | Completed |
| Dataset validation tool | Completed |
| Real benchmark evaluation | Pending |
| Category-wise evaluation | Pending |
| Model performance comparison | Pending |

## 10. Research Limitations

Current experiments use only four project sample images.

These preliminary tests demonstrate that the retrieval pipeline works, but they cannot establish model superiority or benchmark performance.

Reliable conclusions require larger datasets, multiple query images, gallery images and ground-truth relevance annotations.


## Pipeline Validation — 5 December 2026

The CLIP and ResNet50 indexing pipelines were rebuilt
using the same processed dataset.

- Dataset images indexed: 4
- CLIP embedding dimension: 512
- ResNet50 embedding dimension: 2048
- CLIP database size: 4
- ResNet50 database size: 4
- Shared gallery after excluding query: 3
- Comparison script: Successfully executed

This is a pipeline validation using sample images only.
It is not a benchmark evaluation and does not establish
which model performs better.

Formal evaluation requires a larger dataset and verified
ground-truth relevance annotations.