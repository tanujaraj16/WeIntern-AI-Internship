
import gzip
import numpy as np
import matplotlib.pyplot as plt

# Open the training images
with gzip.open("dataset/train-images-idx3-ubyte.gz", "rb") as file:
    images = np.frombuffer(file.read(), dtype=np.uint8, offset=16)

# Reshape images into 28x28 pixels
images = images.reshape(-1, 28, 28)

# Open the training labels
with gzip.open("dataset/train-labels-idx1-ubyte.gz", "rb") as file:
    labels = np.frombuffer(file.read(), dtype=np.uint8, offset=8)

# Display the first image
plt.imshow(images[0], cmap="gray")
plt.title(f"Digit: {labels[0]}")
plt.axis("off")
plt.show()

# Print dataset information
print("Total training images:", len(images))
print("Image size:", images[0].shape)
print("First image label:", labels[0])

# Convert the first image into 784 values
first_image = images[0].flatten()

print("Original image shape:", images[0].shape)
print("Flattened image shape:", first_image.shape)

print("First 20 pixel values:")
print(first_image[:20])