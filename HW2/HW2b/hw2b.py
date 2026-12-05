import numpy as np
import matplotlib.pyplot as plt

# Methane van der Waals constants (bar·L^2/mol and L/mol)
a = 2.253
b = 0.04278

# Gas constant in bar·L/(mol·K)
R = 0.08314

# Volume range
v = np.linspace(1.5*b, 9*b, 600)

# Temperature range: 40 isotherms from 162 to 210 K
T_values = np.linspace(162, 210, 40)

# Colormap
cmap = plt.cm.viridis
colors = cmap(np.linspace(0, 1, len(T_values)))

plt.figure(figsize=(10, 7))

for T, color in zip(T_values, colors):
    P = (R*T)/(v - b) - a/(v**2)
    plt.plot(v, P, color=color, linewidth=1)

plt.xlabel("Molar Volume v (L/mol)")
plt.ylabel("Pressure P (bar)")
plt.title("Methane Van der Waals Isotherms (162–210 K)")
plt.grid(True)

# Add colorbar to show temperature mapping
sm = plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(vmin=T_values.min(), vmax=T_values.max()))
sm.set_array([])
cbar = plt.colorbar(sm)
cbar.set_label("Temperature (K)")

plt.show()