"""Required packages: None (Python standard library only)."""

import math

def tanh(value):
    return math.tanh(value)

input_value = -1.0
target = -1.0

w1 = float(input("Enter first network weight: "))
b1 = float(input("Enter first network bias: "))
w2 = float(input("Enter second network weight: "))
b2 = float(input("Enter second network bias: "))
learning_rate = float(input("Enter learning coefficient: "))

if learning_rate <= 0:
    raise ValueError("Learning coefficient must be positive.")

net1 = w1 * input_value + b1
a1 = tanh(net1)
net2 = w2 * a1 + b2
a2 = tanh(net2)

error = target - a2
delta2 = -2 * (1 - a2 ** 2) * error
delta1 = (1 - a1 ** 2) * w2 * delta2

new_w2 = w2 - learning_rate * delta2 * a1
new_w1 = w1 - learning_rate * delta1 * input_value
new_b2 = b2 - learning_rate * delta2
new_b1 = b1 - learning_rate * delta1

print("First layer output:", a1)
print("Network output:", a2)
print("Error:", error)
print("Updated first weight:", new_w1)
print("Updated second weight:", new_w2)
print("Updated first bias:", new_b1)
print("Updated second bias:", new_b2)

"""Description: Demonstrates error backpropagation through a two-layer network using the tanh activation function."""
#Enter first network weight: 12
#Enter first network bias: 35
#Enter second network weight: 45
#Enter second network bias: 11
#Enter learning coefficient: 11
#First layer output: 1.0
#Network output: 1.0
#Error: -2.0
#Updated first weight: 12.0
#Updated second weight: 45.0
#Updated first bias: 35.0
#Updated second bias: 11.0
