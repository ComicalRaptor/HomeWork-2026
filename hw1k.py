import numpy as np
#I added Prints after each step to show what was happening in program, helped with debugging too
A = np.loadtxt("compl.in", skiprows=1)
max = A.shape[0]
print(max)

xs = np.array([A[n,0] for n in range(0, max)])
ys = np.array([A[n,1] for n in range(0, max)])
print(xs, ys)

xs = xs.reshape(-1, 1)
ys= ys.reshape(-1, 1)
print(xs, ys)

B = np.append(xs, ys, axis=1)
print(B)

np.savetxt("compl.out", B, fmt="%.1f")
