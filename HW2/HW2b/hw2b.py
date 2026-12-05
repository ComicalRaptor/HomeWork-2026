import numpy as np
import matplotlib.pyplot as plt
from matplotlib.cm import ScalarMappable
from matplotlib.colors import Normalize

# Methane's van der Waals constants
a = 2.253 # bar·L^2/mol
b = 0.04278 # L/mol

# Gas constant
R = 0.08314 # bar·L/(mol·K)

# Volume range
v = np.linspace(1.5*b, 9*b, 600)

# Temperature range: 40 isotherms from 162 to 210 K
Temperatures = np.linspace(162, 210, 40)

# Create the figure and axis
fig, ax = plt.subplots(figsize=(10, 7))

# Normalize the temperature range for colormap
norm = Normalize(vmin=min(Temperatures), vmax=max(Temperatures))
cmap = plt.cm.hot

# Plotting the isotherms
for T in Temperatures:
    P = (R*T)/(v - b) - a/(v**2)
    ax.plot(v, P, color=cmap(norm(T)), label=f"T={T} K")

# Finishing touches on the graph
ax.grid(True)
sm = ScalarMappable(norm=norm, cmap=cmap)
sm.set_array([])
cbar = plt.colorbar(sm, ax=ax)
cbar.set_label("Temperature (K)")
ax.set_xlabel("Volume (m³/mol)")
ax.set_ylabel("Pressure (Pa)")
ax.set_title("Methane Isotherms (van der Waals EOS)")

plt.savefig("MethaneIsotherms.png")