"""Required packages: numpy, matplotlib. Install with: python -m pip install numpy matplotlib"""

import numpy as np
import matplotlib.pyplot as plt

def distance_from_line(a, b, c, x, y):
    value = a * x + b * y + c
    if b == 0:
        position = 0 if value == 0 else (1 if value > 0 else -1)
    else:
        position = 0 if value == 0 else (-1 if (value < 0 and b < 0) or (value > 0 and b > 0) else 1)
    distance = abs(value) / np.sqrt(a ** 2 + b ** 2)
    return distance, position

points = [(3.5, 1.8), (1.1, 3.9)]
x_values = np.arange(-0.5, 5, 0.1)

fig, ax = plt.subplots()
ax.set_xlabel("Sweetness")
ax.set_ylabel("Sourness")
ax.set_xlim(-1, 6)
ax.set_ylim(-1, 8)
ax.plot(points[0][0], points[0][1], "o", color="darkorange", label="Orange")
ax.plot(points[1][0], points[1][1], "oy", label="Lemon")

step = 0.05
for value in np.arange(0, 1 + step, step):
    slope = np.tan(np.arccos(value))
    line_y = slope * x_values
    positions = [distance_from_line(slope, -1, 0, *point)[1] for point in points]
    ax.plot(x_values, line_y, "g-" if positions[0] != positions[1] else "r-", alpha=0.7)

ax.legend()
ax.set_title("Linear Separation of Two Classes")
plt.show()

"""Description: Plots candidate dividing lines for the orange and lemon samples and highlights lines that separate the two classes."""
