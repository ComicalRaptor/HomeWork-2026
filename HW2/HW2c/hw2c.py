import numpy as np
import matplotlib.pyplot as plt
q = 0.4
m0 = q / (1 + q)
m1 = 1 / (1 + q)
def fwd(f, x, h):
    return (f(x + h) - f(x)) / h
def phi(x, y):
    return (m0 / np.sqrt((x - m1)**2 + y**2)) + (m1 / np.sqrt((x - m0)**2 + y**2)) + ((x**2 + y**2) / 2)
xg = np.linspace(-2.4, 2.4, 500)
X, Y = np.meshgrid(xg, xg)
fig, ax = plt.subplots(figsize=(5, 5))
ax.contour(X, Y, phi(X,Y), levels=34)
plt.plot(fwd(phi(X,Y)))
plt.savefig("testing.png")