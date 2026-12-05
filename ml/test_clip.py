
from pathlib import Path

import numpy as np
from PIL import Image

from clip_encoder import CLIPEncoder


# Initialize CLIP only once
encoder = CLIPEncoder()

# Create a temporary sample fashion image
sample_path = Path("sample_fashion_test.jpg")

sample_image = Image.new(
    "RGB",
    (640, 480),
    color="white"
)

sample_image.save(sample_path)


def test_embedding(embedding, test_name):

    print(f"\n{test_name}")
    print("-" * 40)

    print("Embedding shape:", embedding.shape)
    print("Data type:", embedding.dtype)
    print("First 10 values:", embedding[:10])
    print("Embedding norm:", np.linalg.norm(embedding))

    assert embedding.shape == (512,)
    assert embedding.dtype == np.float32
    assert np.isclose(np.linalg.norm(embedding), 1.0, atol=1e-5)

    print("Test passed!")


try:

    # Test 1: Image file path input
    path_embedding = encoder.encode_image(sample_path)

    test_embedding(
        path_embedding,
        "TEST 1: Image Path Input"
    )

    # Test 2: PIL Image input
    pil_embedding = encoder.encode_image(sample_image)

    test_embedding(
        pil_embedding,
        "TEST 2: PIL Image Input"
    )

    print("\nAll CLIP pipeline tests passed successfully!")

finally:

    # Remove temporary image
    if sample_path.exists():
        sample_path.unlink()
