
import numpy as np
import builtins

print("McCulloch-Pitts Network for XOR Function")

x1 = np.array([0, 0, 1, 1])
x2 = np.array([0, 1, 0, 1])
z = np.array([0, 1, 1, 0])

while True:

    print("\nEnter weights")

    w11 = int(builtins.input("Weight w11 = "))
    w21 = int(builtins.input("Weight w21 = "))

    w12 = int(builtins.input("Weight w12 = "))
    w22 = int(builtins.input("Weight w22 = "))

    v1 = int(builtins.input("Weight v1 = "))
    v2 = int(builtins.input("Weight v2 = "))

    print("\nEnter Threshold Value")
    theta = int(builtins.input("Theta = "))

    zin1 = x1 * w11 + x2 * w21
    zin2 = x1 * w12 + x2 * w22

    print("\nNet input of hidden neuron Z1:")
    print(zin1)

    print("Net input of hidden neuron Z2:")
    print(zin2)

    y1 = np.where(zin1 >= theta, 1, 0)
    y2 = np.where(zin2 >= theta, 1, 0)

    yin = y1 * v1 + y2 * v2

    print("\nNet input of output neuron:")
    print(yin)

    y = np.where(yin >= theta, 1, 0)

    print("\nOutput of Network:")
    print(y)

    print("Expected XOR Output:")
    print(z)

    if np.array_equal(y, z):
        print("\nNetwork has learned the XOR function!")
        break
    else:
        print("\nNetwork is not learning.")
        print("Please enter another set of weights and threshold.")

print("\nMcCulloch-Pitts Net for XOR Function")

print("\nWeights of Neuron Z1:")
print("w11 =", w11)
print("w21 =", w21)

print("\nWeights of Neuron Z2:")
print("w12 =", w12)
print("w22 =", w22)

print("\nWeights of Neuron Y:")
print("v1 =", v1)
print("v2 =", v2)

print("\nThreshold Value:")
print("theta =", theta)



#input
#1
#-1
#-1
#1
#1
#1
#1
