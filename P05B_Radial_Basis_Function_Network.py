"""Required packages: numpy, scipy, matplotlib. Install with: python -m pip install numpy scipy matplotlib"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import pinv

class RBF:
    def __init__(self, input_dimension, center_count, output_dimension, beta=8.0):
        self.input_dimension = input_dimension
        self.center_count = center_count
        self.output_dimension = output_dimension
        self.beta = beta
        self.centers = None
        self.weights = None

    def basis(self, center, sample):
        return np.exp(-self.beta * np.linalg.norm(center - sample) ** 2)

    def activation_matrix(self, data):
        return np.array([[self.basis(center, sample) for center in self.centers] for sample in data])

    def train(self, data, targets):
        indices = np.random.choice(len(data), self.center_count, replace=False)
        self.centers = data[indices]
        activations = self.activation_matrix(data)
        self.weights = pinv(activations) @ targets

    def predict(self, data):
        return self.activation_matrix(data) @ self.weights

x = np.linspace(-1, 1, 100).reshape(-1, 1)
y = np.sin(3 * (x + 0.5) ** 3 - 1)
network = RBF(1, 10, 1)
network.train(x, y)
predictions = network.predict(x)

print("Centers:", network.centers.flatten())
print("First five predictions:", predictions[:5].flatten())

plt.plot(x, y, label="Original")
plt.plot(x, predictions, label="RBF output")
plt.scatter(network.centers, np.zeros(len(network.centers)), label="Centers")
plt.xlabel("Input")
plt.ylabel("Output")
plt.title("Radial Basis Function Network")
plt.legend()
plt.show()

"""Description: Trains a Gaussian radial basis function network and compares its predictions with the sample function from the manual."""
