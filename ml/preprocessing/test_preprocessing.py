from pathlib import Path
from PIL import Image

from image_preprocessing import preprocess_image

# Create a temporary sample image
sample_path = Path("sample_test.jpg")

sample_image = Image.new("RGB", (640, 480), color="blue")
sample_image.save(sample_path)

# Preprocess the image
processed_image = preprocess_image(sample_path)

# Display results
print("Preprocessing Test Successful!")
print("Image size:", processed_image.size)
print("Image mode:", processed_image.mode)

# Verify output
assert processed_image.size == (224, 224)
assert processed_image.mode == "RGB"

print("All tests passed!")

# Remove temporary image
sample_path.unlink()