
import urllib.request
from pathlib import Path

# Create the dataset folder
dataset_folder = Path("dataset")
dataset_folder.mkdir(exist_ok=True)

# MNIST dataset files
base_url = "https://storage.googleapis.com/cvdf-datasets/mnist/"

files = [
    "train-images-idx3-ubyte.gz",
    "train-labels-idx1-ubyte.gz",
    "t10k-images-idx3-ubyte.gz",
    "t10k-labels-idx1-ubyte.gz"
]

# Download each file
for filename in files:
    file_path = dataset_folder / filename
    url = base_url + filename

    if file_path.exists():
        print(filename, "already downloaded.")
    else:
        print("Downloading:", filename)
        urllib.request.urlretrieve(url, file_path)
        print("Downloaded successfully!")

print("\nAll MNIST files are ready!")
