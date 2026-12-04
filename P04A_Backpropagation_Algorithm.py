"""Required packages: None (Python standard library only)."""

import math

def sigmoid(value):
    return 1 / (1 + math.exp(-max(-60, min(60, value))))

x1 = 0.0
x2 = 1.0
target = 1.0
learning_rate = 0.25

v1 = [0.6, 0.3]
v2 = [-0.1, 0.4]
w = [-0.2, 0.4, 0.1]
b1 = 0.3
b2 = 0.5

zin1 = b1 + x1 * v1[0] + x2 * v2[0]
zin2 = b2 + x1 * v1[1] + x2 * v2[1]
z1 = sigmoid(zin1)
z2 = sigmoid(zin2)
yin = w[0] + z1 * w[1] + z2 * w[2]
y = sigmoid(yin)

output_delta = (target - y) * y * (1 - y)
hidden_delta1 = z1 * (1 - z1) * w[1] * output_delta
hidden_delta2 = z2 * (1 - z2) * w[2] * output_delta

w[0] += learning_rate * output_delta
w[1] += learning_rate * output_delta * z1
w[2] += learning_rate * output_delta * z2
v1[0] += learning_rate * hidden_delta1 * x1
v2[0] += learning_rate * hidden_delta1 * x2
v1[1] += learning_rate * hidden_delta2 * x1
v2[1] += learning_rate * hidden_delta2 * x2
b1 += learning_rate * hidden_delta1
b2 += learning_rate * hidden_delta2

print("Hidden outputs:", round(z1, 6), round(z2, 6))
print("Network output:", round(y, 6))
print("Output error:", round(target - y, 6))
print("Updated input-to-hidden weights:", v1, v2)
print("Updated hidden-to-output weights:", w)
print("Updated hidden biases:", b1, b2)

"""Description: Performs one forward pass and one backpropagation weight update for the two-hidden-neuron network in the manual."""
