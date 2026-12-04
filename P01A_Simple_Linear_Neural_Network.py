"""Required packages: None (Python standard library only)."""

x = float(input("Enter value of x: "))
weight = float(input("Enter weight w: "))
bias = float(input("Enter bias b: "))

net = weight * x + bias

if net < 0:
    output = 0.0
elif net <= 1:
    output = net
else:
    output = 1.0

print("Net input:", net)
print("Output:", output)

"""Description: Calculates the net input and applies the piecewise linear activation used in the manual."""
