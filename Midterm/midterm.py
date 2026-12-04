import numpy as np
import math as eq
import matplotlib.pyplot as plt

# This helps to simplify the code! Although I only ended up using it once...
pi = eq.pi

# Explain program to user
print("Hello User, this program helps you graph the rate of change of Luminosity of a pulsating star")
print("\nThe program does this by finding the forward, backward, and central derivatives of:")
print("L(t) = L\u2080sin((2πt)/P)")
print("\nNow that you know everything please answer the following questions\n")

# Variables
L0 = float(input("What is the peak Luminostiy for your star in Solar Lumins?\n"))
P = float(input("What is the Pulsation Period for your star in Days?\n"))
h = 0.01
# Kept getting weird error so settled on this form sense it worked
times = []
for num in np.arange(1, P + h, h):
    times.append(num)

# Define the function so the derivative calculation knows what to use
def L(t):
    return L0 * eq.sin((2 * pi * t) / P)

# This will allow for the graphing of the original function
Ls = []
for num in times:
    t = num
    Ls.append(L(t))

# The First Derivative Methods
F = []
B = []
C = []
for num in times:
    # Makes arrays for each derivative method for plotting purposes
    t = num
    forward = (L(t + h) - L(t)) / h
    backward = (L(t) - L(t - h)) / h
    central = (L(t + h) - L(t - h)) / (2 * h)
    F.append(forward)
    B.append(backward)
    C.append(central)
    
# Graphing the derivatives as a function of time
# Seperate Graphs since when each line is on one graph only one line is visable since they differ minusculely
# But in case the lines defer enough there is also the combined graph at end
# Graphs should show up as files you can open
# The Original Function
plt.plot(times, Ls, color='purple')
plt.xlabel('Time (Days)')
plt.ylabel(' L / Solar L')
plt.title('Luminosity Over Time')
plt.grid(True)
plt.savefig("LOT.png")
# The Forward Derivative
plt.figure()
plt.plot(times, F)
plt.xlabel('Time (Days)')
plt.ylabel('ΔL')
plt.title('Forward')
plt.grid(True)
plt.savefig("forward.png")
# The Backward Derivative
plt.figure()
plt.plot(times, B, color='orange')
plt.xlabel('Time (Days)')
plt.ylabel('ΔL')
plt.title('Backward')
plt.grid(True)
plt.savefig("backward.png")
# The Central Derivative
plt.figure()
plt.plot(times, C, color='green')
plt.xlabel('Time (Days)')
plt.ylabel('ΔL')
plt.title('Central')
plt.grid(True)
plt.savefig("central.png")
# And Finally, The Combined Graph
plt.figure()
plt.plot(times, F, label="Forward")
plt.plot(times, B, label="Backward")
plt.plot(times, C, label="Central")
plt.legend()
plt.xlabel('Time (Days)')
plt.ylabel('ΔL')
plt.title('Combined')
plt.grid(True)
plt.savefig("combined.png")