"""Required packages: None (Python standard library only)."""

def art1(patterns, vigilance=0.8, learning_rate=1.0):
    if not 0 < vigilance <= 1:
        raise ValueError("Vigilance must be in the interval (0, 1].")
    categories = []
    top_down = []
    bottom_up = []

    for pattern in patterns:
        if any(value not in (0, 1) for value in pattern):
            raise ValueError("ART-1 accepts binary input patterns only.")

        candidates = []
        for index, template in enumerate(top_down):
            intersection = [a * b for a, b in zip(pattern, template)]
            match = sum(intersection) / max(1, sum(pattern))
            choice = sum(intersection) / (0.001 + sum(template))
            candidates.append((choice, match, index, intersection))

        candidates.sort(reverse=True)
        assigned = False
        for _, match, index, intersection in candidates:
            if match >= vigilance:
                top_down[index] = [
                    int(learning_rate * old + (1 - learning_rate) * new)
                    for old, new in zip(top_down[index], intersection)
                ]
                categories[index].append(pattern)
                assigned = True
                break

        if not assigned:
            top_down.append(pattern[:])
            bottom_up.append(pattern[:])
            categories.append([pattern])

    return categories, top_down

samples = [
    [1, 1, 0, 0],
    [1, 1, 0, 1],
    [0, 0, 1, 1],
    [0, 0, 1, 0],
]

groups, templates = art1(samples, vigilance=0.75)
for number, (group, template) in enumerate(zip(groups, templates), start=1):
    print(f"Category {number}:")
    print("Template:", template)
    print("Patterns:", group)

"""Description: Demonstrates a basic ART-1 binary pattern clustering model. The manual lists this practical but does not provide its program in the supplied pages."""
