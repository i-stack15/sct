
import matplotlib.pyplot as plt

patterns = [
    [1, -1, 1, -1],
    [-1, 1, -1, 1]
]

n = len(patterns[0])

weights = [[0.0 for _ in range(n)] for _ in range(n)]

for pattern in patterns:
    for i in range(n):
        for j in range(n):
            if i != j:
                weights[i][j] += pattern[i] * pattern[j]

def recall(noisy_pattern, steps=20):
    state = noisy_pattern[:]

    for _ in range(steps):
        previous = state[:]

        for i in range(n):
            net = sum(
                weights[i][j] * state[j]
                for j in range(n)
            )

            if net > 0:
                state[i] = 1
            elif net < 0:
                state[i] = -1

        if state == previous:
            break

    return state

noisy_patterns = [
    [1, -1, -1, -1],
    [-1, 1, 1, 1]
]

recovered_patterns = []

print("HOPFIELD NEURAL NETWORK")
print("-----------------------")

print("\nStored Patterns:")
for i, pattern in enumerate(patterns):
    print(f"Pattern {i + 1}:", pattern)

print("\nWeight Matrix:")
for row in weights:
    print(row)

print("\nPattern Recovery:")

for i, noisy in enumerate(noisy_patterns):
    recovered = recall(noisy)
    recovered_patterns.append(recovered)

    print(f"\nNoisy Input {i + 1}:", noisy)
    print(f"Recovered Pattern {i + 1}:", recovered)

print("\nTraining and Recall Completed.")

fig, axes = plt.subplots(3, 2, figsize=(8, 7))

titles = [
    "Stored Pattern",
    "Noisy Input",
    "Recovered Pattern"
]

for i in range(2):

    data = [
        patterns[i],
        noisy_patterns[i],
        recovered_patterns[i]
    ]

    for j in range(3):

        pattern = [
            data[j][0:2],
            data[j][2:4]
        ]

        axes[j, i].imshow(
            pattern,
            cmap="gray",
            vmin=-1,
            vmax=1
        )

        axes[j, i].set_title(f"{titles[j]} {i + 1}")

        axes[j, i].set_xticks([])
        axes[j, i].set_yticks([])

        for row in range(2):
            for col in range(2):
                value = pattern[row][col]

                axes[j, i].text(
                    col,
                    row,
                    str(value),
                    ha="center",
                    va="center",
                    color="red",
                    fontsize=12
                )

plt.suptitle("Hopfield Neural Network Pattern Recovery")
plt.tight_layout()
plt.show()

# Description: Implements a Hopfield Neural Network
# using Hebbian learning to store bipolar patterns
# and recover original patterns from noisy inputs.
