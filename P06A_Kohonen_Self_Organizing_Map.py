"""Required packages: minisom, matplotlib. Install with: python -m pip install minisom matplotlib"""

import matplotlib.pyplot as plt
from minisom import MiniSom

data = [
    [0.80, 0.55, 0.22, 0.03],
    [0.82, 0.50, 0.23, 0.03],
    [0.80, 0.54, 0.22, 0.03],
    [0.80, 0.53, 0.26, 0.03],
    [0.79, 0.56, 0.22, 0.03],
    [0.75, 0.60, 0.25, 0.03],
    [0.77, 0.59, 0.22, 0.03],
]

som = MiniSom(6, 6, 4, sigma=0.3, learning_rate=0.5, random_seed=1)
som.train_random(data, 100)

plt.imshow(som.distance_map(), cmap="bone_r")
plt.title("Kohonen Self-Organizing Map")
plt.colorbar(label="Neuron distance")
plt.show()

for sample in data:
    print("Input:", sample, "Best matching unit:", som.winner(sample))

"""Description: Trains a 6-by-6 Kohonen self-organizing map on the sample data and displays its distance map."""
