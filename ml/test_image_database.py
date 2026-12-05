
import numpy as np
from image_database import ImageDatabase

# Create database
database = ImageDatabase()

# Create sample embeddings
embedding_a = np.random.rand(512).astype(np.float32)
embedding_b = np.random.rand(512).astype(np.float32)

# Add sample images
database.add_image("sample_shirt.jpg", embedding_a)
database.add_image("sample_shoes.jpg", embedding_b)

# Save database
database.save()

# Load database
loaded_database = ImageDatabase()
loaded_database.load()

# Search using the first embedding
results = loaded_database.search(embedding_a, top_k=2)

print("\nSearch Results:")
for result in results:
    print(result)

print("\nTotal images:", loaded_database.count())
