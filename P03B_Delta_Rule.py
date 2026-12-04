
import builtins

inputs = [
    float(builtins.input(f"Input x{i + 1}: "))
    for i in range(3)
]

weights = [
    float(builtins.input(f"Initial weight w{i + 1}: "))
    for i in range(3)
]

desired = [
    float(builtins.input(f"Desired output d{i + 1}: "))
    for i in range(3)
]

learning_rate = float(builtins.input("Enter learning rate: "))

# Sample inputs:
# Input x1 = 1, x2 = 2, x3 = 3
# Initial weights w1 = 0.1, w2 = 0.2, w3 = 0.3
# Desired outputs d1 = 1, d2 = 2, d3 = 3
# Learning rate = 0.5

if not 0 < learning_rate <= 1:
    raise ValueError("Learning rate must be greater than 0 and at most 1.")

actual = [x * w for x, w in zip(inputs, weights)]

print("\nInitial actual outputs:", actual)
print("Desired outputs:", desired)

max_epochs = 10000
tolerance = 1e-9

for epoch in range(1, max_epochs + 1):

    errors = [
        d - a for d, a in zip(desired, actual)
    ]

    if all(abs(error) < tolerance for error in errors):
        break

    weights = [
        w + learning_rate * error
        for w, error in zip(weights, errors)
    ]

    actual = [
        x * w for x, w in zip(inputs, weights)
    ]

else:
    print("Maximum training iterations reached.")

print("\nEpochs:", epoch)
print("Corrected weights:", weights)
print("Actual outputs:", actual)
print("Desired outputs:", desired)

# Description: Implements the Delta Learning Rule to
# iteratively update weights and minimize output errors.

#Input x1: 1
#Input x2: 2
#Input x3: 3

#Initial weight w1: 0.1
#Initial weight w2: 0.2
#Initial weight w3: 0.3

#Desired output d1: 1
#Desired output d2: 2
#Desired output d3: 3

#Enter learning rate: 0.5
