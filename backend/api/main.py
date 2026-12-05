
from pathlib import Path
from io import BytesIO
import sys
from urllib.parse import quote

from fastapi import FastAPI, UploadFile, File, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from PIL import Image, ImageOps, UnidentifiedImageError


# Project directories
PROJECT_ROOT = Path(__file__).resolve().parents[2]

ML_DIR = PROJECT_ROOT / "ml"
PROCESSED_DIR = PROJECT_ROOT / "datasets" / "processed"
DATABASE_PATH = PROJECT_ROOT / "ml" / "embeddings" / "image_database.npz"

# Make existing ML modules importable
sys.path.insert(0, str(ML_DIR))

from retrieval import FashionRetrieval


# Initialize FastAPI application
app = FastAPI(
    title="Street to Shop API",
    description="Machine Learning Based Fashion Image Retrieval System",
    version="1.0.0"
)


# Allow requests from React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Load retrieval model only when required
retrieval_system = None


def get_retrieval_system():

    global retrieval_system

    if retrieval_system is None:

        if not DATABASE_PATH.exists():
            raise HTTPException(
                status_code=503,
                detail="Image database not found. Build the image index first."
            )

        try:
            retrieval_system = FashionRetrieval(
                database_path=str(DATABASE_PATH)
            )

        except Exception as error:
            raise HTTPException(
                status_code=503,
                detail=f"Could not initialize retrieval system: {error}"
            )

    return retrieval_system


# Serve processed catalogue images
if PROCESSED_DIR.exists():
    app.mount(
        "/catalogue",
        StaticFiles(directory=str(PROCESSED_DIR)),
        name="catalogue"
    )


# Root endpoint
@app.get("/")
def home():

    return {
        "project": "Street to Shop",
        "message": "Fashion Image Retrieval API is running!",
        "status": "success"
    }


# Health check endpoint
@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "backend": "FastAPI",
        "project": "Street to Shop"
    }


# Fashion image search endpoint
@app.post("/api/search")
async def search_fashion_images(
    file: UploadFile = File(...),
    top_k: int = Query(default=5, ge=1, le=20)
):

    # Validate uploaded image format
    allowed_formats = {
        "image/jpeg",
        "image/png",
        "image/webp"
    }

    if file.content_type not in allowed_formats:
        raise HTTPException(
            status_code=400,
            detail="Unsupported image format. Upload JPG, PNG or WEBP."
        )

    try:

        image_bytes = await file.read()

        if not image_bytes:
            raise HTTPException(
                status_code=400,
                detail="Uploaded image is empty."
            )

        if len(image_bytes) > 10 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="Image size must not exceed 10 MB."
            )

        image = Image.open(BytesIO(image_bytes))
        image = ImageOps.exif_transpose(image).convert("RGB")

    except HTTPException:
        raise

    except (UnidentifiedImageError, OSError):
        raise HTTPException(
            status_code=400,
            detail="Invalid image file."
        )

    finally:
        await file.close()

    # Get retrieval system
    retrieval = get_retrieval_system()

    try:

        results = retrieval.search(
            query_image=image,
            top_k=top_k
        )

        formatted_results = []

        for result in results:

            image_path = Path(result["image_path"]).resolve()

            try:
                relative_path = image_path.relative_to(
                    PROCESSED_DIR.resolve()
                )

            except ValueError:
                continue

            image_url = (
                "/catalogue/"
                + quote(relative_path.as_posix(), safe="/")
            )

            formatted_results.append({
                "image_path": relative_path.as_posix(),
                "image_url": image_url,
                "similarity": round(result["similarity"], 4)
            })

        return {
            "status": "success",
            "query_filename": file.filename,
            "total_results": len(formatted_results),
            "results": formatted_results
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Fashion retrieval failed: {error}"
        )
