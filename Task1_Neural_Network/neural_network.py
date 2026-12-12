
import gzip
import numpy as np
import matplotlib.pyplot as plt

# --------------------------------
# 1. LOAD MNIST DATASET
# --------------------------------

def load_images(filename):
    with gzip.open(filename, "rb") as f:
        images = np.frombuffer(f.read(), dtype=np.uint8, offset=16)

    images = images.reshape(-1, 784)
    return images.astype(np.float32) / 255.0


def load_labels(filename):
    with gzip.open(filename, "rb") as f:
        labels = np.frombuffer(f.read(), dtype=np.uint8, offset=8)

    return labels


# Load training data 
X_train = load_images("dataset/train-images-idx3-ubyte.gz")[:10000]
y_train = load_labels("dataset/train-labels-idx1-ubyte.gz")[:10000]

# Load separate test data 
X_test = load_images("dataset/t10k-images-idx3-ubyte.gz")
y_test = load_labels("dataset/t10k-labels-idx1-ubyte.gz")

print("Training images:", X_train.shape)
print("Testing images:", X_test.shape)

# --------------------------------
# 2. INITIALIZE NEURAL NETWORK
# --------------------------------

np.random.seed(42)

W1 = np.random.randn(784, 128) * np.sqrt(2 / 784)
b1 = np.zeros((1, 128))

W2 = np.random.randn(128, 10) * np.sqrt(2 / 128)
b2 = np.zeros((1, 10))


# --------------------------------
# 3. ACTIVATION FUNCTIONS
# --------------------------------

def relu(Z):
    return np.maximum(0, Z)


def softmax(Z):
    exp_values = np.exp(Z - np.max(Z, axis=1, keepdims=True))
    return exp_values / np.sum(exp_values, axis=1, keepdims=True)


# --------------------------------
# 4. FORWARD PROPAGATION
# --------------------------------

def forward_propagation(X):
    Z1 = X @ W1 + b1
    A1 = relu(Z1)

    Z2 = A1 @ W2 + b2
    A2 = softmax(Z2)

    return A2, Z1, A1


# --------------------------------
# 5. LOSS CALCULATION
# --------------------------------

def calculate_loss(predictions, labels):
    m = labels.shape[0]

    correct_predictions = predictions[
        np.arange(m), labels
    ]

    loss = -np.mean(np.log(correct_predictions + 1e-9))

    return loss


# --------------------------------
# 6. TRAINING
# --------------------------------

Y_train = np.eye(10)[y_train]

learning_rate = 0.1
epochs = 200

loss_history = []

print("\nTraining started...")

for epoch in range(epochs):

    predictions, Z1, A1 = forward_propagation(X_train)

    loss = calculate_loss(predictions, y_train)
    loss_history.append(loss)

    m = X_train.shape[0]

    # Backpropagation
    dZ2 = predictions - Y_train

    dW2 = (A1.T @ dZ2) / m
    db2 = np.sum(dZ2, axis=0, keepdims=True) / m

    dZ1 = (dZ2 @ W2.T) * (Z1 > 0)

    dW1 = (X_train.T @ dZ1) / m
    db1 = np.sum(dZ1, axis=0, keepdims=True) / m

    # Update weights and biases
    W1 -= learning_rate * dW1
    b1 -= learning_rate * db1

    W2 -= learning_rate * dW2
    b2 -= learning_rate * db2

    if (epoch + 1) % 20 == 0:
        print(
            f"Epoch {epoch + 1}/{epochs}, Loss: {loss:.4f}"
        )


print("\nTraining completed!")


# --------------------------------
# 7. EVALUATE TRAINING ACCURACY
# --------------------------------

train_predictions, _, _ = forward_propagation(X_train)

train_predicted_labels = np.argmax(train_predictions, axis=1)

train_accuracy = np.mean(
    train_predicted_labels == y_train
) * 100


# --------------------------------
# 8. EVALUATE TEST ACCURACY
# --------------------------------

test_predictions, _, _ = forward_propagation(X_test)

test_predicted_labels = np.argmax(test_predictions, axis=1)

test_accuracy = np.mean(
    test_predicted_labels == y_test
) * 100

test_loss = calculate_loss(test_predictions, y_test)


# --------------------------------
# 9. DISPLAY RESULTS
# --------------------------------

print("\n========== FINAL RESULTS ==========")

print(f"Training Accuracy: {train_accuracy:.2f}%")
print(f"Test Accuracy: {test_accuracy:.2f}%")
print(f"Test Loss: {test_loss:.4f}")

print("\nFirst Test Image")
print("Actual digit:", y_test[0])
print("Predicted digit:", test_predicted_labels[0])


# --------------------------------
# 10. DISPLAY GRAPHS
# --------------------------------

plt.figure(figsize=(7, 4))
plt.plot(loss_history)
plt.title("Training Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.grid()
plt.show()

plt.figure(figsize=(7, 4))
plt.bar(
    ["Training Accuracy", "Test Accuracy"],
    [train_accuracy, test_accuracy]
)
plt.title("Accuracy Comparison")
plt.ylabel("Accuracy (%)")
plt.ylim(0, 100)
plt.show()


# Display a test image
plt.imshow(X_test[0].reshape(28, 28), cmap="gray")
plt.title(
    f"Actual: {y_test[0]}, Predicted: {test_predicted_labels[0]}"
)
plt.axis("off")
plt.show()
