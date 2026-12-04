"""Required packages: None (Python standard library only)."""

patterns = [
    [1, -1, 1, -1],
    [-1, 1, -1, 1],
]

size = len(patterns[0])
weights = [[0.0 for _ in range(size)] for _ in range(size)]

for pattern in patterns:
    for i in range(size):
        for j in range(size):
            if i != j:
                weights[i][j] += pattern[i] * pattern[j]

def recall(state, max_steps=20):
    state = state[:]
    for _ in range(max_steps):
        changed = False
        for i in range(size):
            net = sum(weights[i][j] * state[j] for j in range(size))
            updated = 1 if net >= 0 else -1
            if updated != state[i]:
                state[i] = updated
                changed = True
        if not changed:
            break
    return state

print("Stored patterns:", patterns)
noisy = [1, -1, -1, -1]
print("Input pattern:", noisy)
print("Recalled pattern:", recall(noisy))

"""Description: Stores bipolar patterns in a Hopfield network using Hebbian weights and recalls a noisy input pattern."""
