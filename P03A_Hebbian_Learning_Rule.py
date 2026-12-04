"""Required packages: None (Python standard library only)."""

patterns = [
    [1, 1, 1, -1, 1, -1, 1, 1, 1],
    [1, 1, 1, 1, -1, 1, 1, 1, 1],
]
targets = [1, -1]
weights = [0] * len(patterns[0])
bias = 0

for number, (pattern, target) in enumerate(zip(patterns, targets), start=1):
    weights = [w + x * target for w, x in zip(weights, pattern)]
    bias += target
    print(f"After pattern {number} (target {target}):")
    print("Weights:", weights)
    print("Bias:", bias)

"""Description: Applies Hebb's learning rule to the two 3-by-3 bipolar patterns shown in the manual."""
