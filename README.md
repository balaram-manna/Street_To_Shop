# STREET TO SHOP

### Unisex Clothing & Wearable Fashion Image Retrieval Using Machine Learning

## 1. Project Overview

**Street to Shop** is a machine-learning-based visual search system that retrieves visually similar fashion catalogue images from an uploaded query image.

The project focuses on cross-domain fashion image retrieval, where a user can upload an image of a clothing item or wearable accessory and retrieve visually similar catalogue items.

The system aims to support:

- Clothing
- Footwear and shoes
- Socks and gloves
- Caps and hats
- Jewellery and ornaments
- Other wearable accessories

## 2. Research Objectives

- Develop an image-based fashion retrieval system.
- Extract visual features using pretrained deep-learning models.
- Compare query images with catalogue images using similarity search.
- Investigate the performance of different image-embedding models.
- Evaluate retrieval performance using standard information-retrieval metrics.
- Develop a responsive and user-friendly web application.

## 3. Technology Stack

### Frontend
- React.js
- Vite
- Tailwind CSS
- Lucide React
- Framer Motion

### Backend
- Python
- FastAPI
- Uvicorn
- Pillow

### Machine Learning
- OpenAI CLIP (ViT-B/32)
- ResNet50 (pretrained ImageNet baseline)
- PyTorch
- Torchvision
- Hugging Face Transformers
- NumPy
- Scikit-learn

### Research and Evaluation
- Cosine Similarity
- Precision@K
- Recall@K
- Average Precision (AP)
- Mean Average Precision (mAP)

## 4. System Architecture

1. The user uploads a fashion or wearable-item image through the React interface.
2. The frontend sends the image to the FastAPI backend.
3. The backend validates and preprocesses the uploaded image.
4. The CLIP model extracts the query image embedding.
5. The retrieval system compares the query embedding with stored catalogue embeddings.
6. Similarity scores are calculated and the top matching images are returned.
7. The frontend displays the retrieved catalogue images and similarity scores.

## 5. Project Structure

```text
StreetToShop/
│
├── frontend/
│   └── src/
│       ├── components/
│       ├── services/
│       ├── pages/
│       └── data/
│
├── backend/
│   ├── api/
│   ├── services/
│   └── utils/
│
├── datasets/
│   ├── raw/
│   ├── processed/
│   ├── metadata/
│   └── README.md
│
├── ml/
│   ├── preprocessing/
│   ├── evaluation/
│   ├── embeddings/
│   ├── models/
│   ├── clip_encoder.py
│   ├── resnet_encoder.py
│   ├── image_database.py
│   ├── retrieval.py
│   └── similarity.py
│
├── research/
│   ├── literature_review/
│   ├── experiments/
│   └── results/
│
├── docs/
├── requirements.txt
└── README.md
```

## 6. Installation and Setup

### Prerequisites

- Python
- Node.js and npm
- Git

### Step 1: Clone the repository

```bash
git clone https://github.com/balaram-manna/Street_To_Shop.git
cd Street_To_Shop
```

### Step 2: Set up the Python environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install Python dependencies:

```bash
python -m pip install -r requirements.txt
```

### Step 3: Install frontend dependencies

```bash
cd frontend
npm install
```

Start the frontend:

```bash
npm run dev
```

The frontend development server normally runs at:

`http://localhost:5173`

### Step 4: Prepare the image catalogue

Place permitted catalogue images in the appropriate subfolders inside:

```text
datasets/processed/
```

Build the CLIP image index from the project root:

```bash
python ml/build_image_index.py
```

This generates the local image embedding database.

### Step 5: Start the backend

From the project root, activate the Python environment and run:

```bash
python -m uvicorn backend.api.main:app --reload
```

Backend API:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## 7. Research Experiments

The project includes two image-feature extraction approaches:

| Model | Embedding Dimension | Role |
|---|---:|---|
| CLIP ViT-B/32 | 512 | Main retrieval model |
| ResNet50 | 2048 | CNN baseline |

Build the ResNet50 index:

```bash
python ml/build_resnet_index.py
```

Run the model comparison:

```bash
python research/experiments/compare_models.py
```

The research evaluation includes:

- Precision@K
- Recall@K
- Average Precision
- Mean Average Precision
- Retrieval latency
- Category-wise performance

Formal benchmark evaluation is pending verified dataset pairs and ground-truth annotations.

## 8. Dataset and Licensing

Potential research datasets include:

- DeepFashion2
- Fashionpedia

Dataset images are not included in this GitHub repository.

Users must obtain datasets through their official sources and follow the applicable access agreements, licensing conditions and usage restrictions.

DeepFashion2 is restricted to permitted non-commercial research use under its access agreement. Its images must not be redistributed or exposed through a public application without permission.

Fashionpedia annotations and images may have different licensing terms. Check the original image-source conditions before using or redistributing images.

## 9. Current Project Status

### Completed
- React frontend implementation
- FastAPI backend implementation
- Image upload and retrieval integration
- Image preprocessing pipeline
- CLIP embedding extraction
- ResNet50 embedding extraction
- Image database and similarity search
- Basic model-comparison pipeline
- Initial research experiment protocol
- GitHub repository setup

### In Progress
- Dataset acquisition and verification
- Ground-truth annotation
- Large-scale retrieval experiments
- Quantitative model evaluation
- Research analysis and report preparation
- Public deployment

**Note:** Current model-comparison tests use a small sample dataset to validate the pipeline. They do not establish benchmark performance or prove that one model is superior.

## 10. Project Team

Four-member final-year B.Tech Computer Science and Engineering research project.

## 11. Repository

GitHub: https://github.com/balaram-manna/Street_To_Shop

---

**Street to Shop — From Street Fashion Images to Catalogue Retrieval.**