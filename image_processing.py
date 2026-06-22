import numpy as np
from PIL import Image

#Images are stored as NumPy arrays.
img = Image.open("image.jpg")
img_array = np.array(img)

# Convert to grayscale
gray = np.mean(img_array, axis=2)

print(gray.shape)