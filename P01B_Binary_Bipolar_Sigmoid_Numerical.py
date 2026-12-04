"""Required packages: None (Python standard library only)."""

import math

inputs = [0.3, 0.5, 0.6]
weights = [0.2, 0.1, -0.3]
bias = 0.0

print("Default manual example:")
print("Inputs:", inputs)
print("Weights:", weights)
print("Bias:", bias)

use_custom = input("Enter custom values? (y/n): ").strip().lower()
if use_custom == "y":
    count = int(input("Enter number of inputs: "))
    inputs = [float(input(f"Input x{i + 1}: ")) for i in range(count)]
    weights = [float(input(f"Weight w{i + 1}: ")) for i in range(count)]
    bias = float(input("Enter bias: "))

if len(inputs) != len(weights):
    raise ValueError("The number of inputs and weights must be equal.")

yin = sum(x * w for x, w in zip(inputs, weights)) + bias
binary = 1 / (1 + math.exp(-yin))
bipolar = 2 / (1 + math.exp(-yin)) - 1

print("Net input (Yin):", round(yin, 6))
print("Binary sigmoid output:", round(binary, 6))
print("Bipolar sigmoid output:", round(bipolar, 6))

print("\nBias numerical example from the manual:")
bias_yin = 0.45 + 0.2 * 0.3 + 0.6 * 0.7
print("Yin = 0.45 + (0.2 * 0.3) + (0.6 * 0.7) =", round(bias_yin, 3))

"""Description: Computes weighted net input and binary and bipolar sigmoid outputs, including the manual's numerical examples."""
