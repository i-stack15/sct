
num_ip = int(input("Enter the number of inputs: "))

w1 = 1
w2 = -1

print("Calculate net input using Yin = x1*w1 + x2*w2")

x1 = []
x2 = []

for j in range(num_ip):
    ele1 = int(input("x1 = "))
    ele2 = int(input("x2 = "))

    x1.append(ele1)
    x2.append(ele2)

print("x1 =", x1)
print("x2 =", x2)

n = [x * w1 for x in x1]
m = [x * abs(w2) for x in x2]

Yin = []

for i in range(num_ip):
    Yin.append(n[i] - m[i])

print("Yin =", Yin)

Y = []

for i in range(num_ip):
    if Yin[i] >= 1:
        Y.append(1)
    else:
        Y.append(0)

print("Y =", Y)


# Description: Implements a McCulloch-Pitts neuron with
# one excitatory and one inhibitory input.
Enter the number of inputs: 4

#x1 = 0 x2 = 0 x1 = 0 x2 = 1 x1 = 1 x2 = 0 x1 = 1 x2 = 1
