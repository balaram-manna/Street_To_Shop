# Street to Shop – Dataset Information

## 1. DeepFashion2

- **Purpose:** Primary clothing image retrieval benchmark.
- **Usage:** Consumer-to-shop image matching.
- **Categories:** 13 clothing categories.
- **Status:** Dataset access requested; awaiting response. Not downloaded yet.
- **License/access:** Restricted to non-commercial research under the dataset access agreement.
- **Redistribution:** Dataset images must not be redistributed.
- **Public deployment:** Do not expose restricted dataset images in the public application.

## 2. Fashionpedia

- **Purpose:** Clothing and wearable accessory coverage.
- **Categories:** Clothing, shoes, socks, gloves, hats, glasses, watches and other accessories.
- **Status:** Validation annotations downloaded and inspected. Corresponding image files not downloaded yet.
- **Annotation license:** Fashionpedia annotations and ontology are CC BY 4.0.
- **Image license:** Subject to the original image-source terms recorded for individual images.
- **Important:** The annotation license does not automatically grant permission to use the original images for machine learning, modification, redistribution or public deployment.

### Fashionpedia Validation Annotation Statistics

| Component | Count |
|---|---:|
| Images | 1,158 |
| Annotations | 8,781 |
| Categories | 46 |
| Attributes | 294 |
| License records | 12 |

### Project Category Mapping

The 46 official Fashionpedia categories are mapped into our project categories:

| Project category | Number of categories |
|---|---:|
| Clothing | 13 |
| Footwear | 4 |
| Accessories | 10 |
| Excluded garment components and details | 19 |
| **Total** | **46** |

The project mapping is a proposed retrieval taxonomy, not an official Fashionpedia classification.

## 3. Dataset License Audit

We created a license-aware eligibility checker to inspect the Fashionpedia validation annotations.

**Script:**
`datasets/check_fashionpedia_eligibility.py`

**Input:**
`datasets/raw/fashionpedia/annotations/instances_attributes_val2020.json`

**Category mapping:**
`datasets/metadata/fashionpedia_category_mapping.csv`

**License summary:**
`datasets/metadata/fashionpedia_license_summary.csv`

**Generated audit report:**
`datasets/metadata/fashionpedia_image_eligibility.csv`

### Audit Results

| Preliminary license status | Images |
|---|---:|
| Review required | 398 |
| Modification restricted | 657 |
| Source terms review required | 103 |
| **Total** | **1,158** |

### What the Audit Checks

- Image IDs and filenames.
- Image dimensions.
- Original image license IDs and names.
- Annotation counts.
- Project-level category mapping.
- Retrieval-eligible categories.
- Excluded categories.
- Preliminary license review status.

### Approval Safeguards

The generated audit CSV contains three approval fields:

- `ml_usage_approved`
- `image_modification_approved`
- `final_permission_verified`

All 1,158 images currently have `NO` in all three fields.

**Important:** The checker performs preliminary license screening only. It does not establish legal permission or grant approval for machine learning, image modification, redistribution or public deployment. Each image's actual source terms and intended use must be independently verified.

## 4. Dataset Organization

- `raw/`: Original downloaded datasets and annotation files.
- `processed/`: Cleaned and prepared images.
- `metadata/`: Dataset labels, category mappings, license information and image records.

Original datasets must remain separate from processed data.

## 5. Important Research and Licensing Rules

1. Verify image-use permissions before including images in ML experiments.
2. Do not assume that an annotation license also covers the original images.
3. Respect attribution, non-commercial, ShareAlike and NoDerivatives conditions.
4. Do not redistribute restricted dataset images.
5. Do not expose restricted or unapproved dataset images in the public application.
6. Keep large image datasets and generated embeddings out of GitHub.
7. Maintain image-level source and license metadata for reproducibility.
8. Never mark an image as approved without documented permission verification.

## 6. Current Dataset Status

| Dataset/component | Status |
|---|---|
| DeepFashion2 | Access follow-up sent; awaiting response |
| Fashionpedia validation annotations | Downloaded and inspected |
| Fashionpedia image files | Not downloaded |
| Fashionpedia category extraction | Completed |
| Project category mapping | Completed |
| License summary | Completed |
| Image eligibility audit | Completed |
| Image-use permission verification | Pending |

**Research principle:** Dataset quality, reproducibility and image licensing must be considered together throughout the Street to Shop project.