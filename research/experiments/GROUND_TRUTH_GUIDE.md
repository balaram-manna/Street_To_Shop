# Ground Truth Annotation Guide

## 1. Purpose
Ground truth identifies whether a gallery image is a correct match
for a given query image.

## 2. Relevance Labels
- 1: Relevant match.
- 0: Not a relevant match.

## 3. Annotation Rules
1. Use actual dataset-provided query/gallery pair relationships
   whenever available.
2. If dataset pair labels are unavailable, use human annotation.
3. Do not mark images relevant only because they belong to
   the same broad category.
4. Record the annotation source for every judgment.
5. Do not invent or assume relevance labels.

## 4. CSV Format

query_id,query_image,gallery_image,relevance,category,annotation_source

## 5. Annotation Sources
- dataset_pair_annotation
- human_annotation

## 6. Current Status
Ground-truth annotations are pending dataset access
and verification of image-pair relationships.