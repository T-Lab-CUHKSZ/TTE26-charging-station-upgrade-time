"""Plot 3D profit surface for the dynamic demand model (CS A).

Visualizes CS A's profit as a function of both (t_A, t_B-t_A),
demonstrating the non-concave landscape and the global optimum.
"""
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import config_duopoly as g
from solver_dynamic import cal_profit

ta = np.linspace(0, 1000, 100)
tb = np.linspace(0, 40, 100)

X, Y = np.meshgrid(ta, tb)

Z = np.zeros_like(X)

for i in range(len(ta)):
    for j in range(len(tb)):
        result, b = cal_profit(X[i, j], X[i, j] + Y[i, j])
        Z[i, j] = result

# Clip Z values for visualization
zmin = 25e4
zmax = 35e4
Z[Z < zmin] = np.nan
Z[Z > zmax] = np.nan

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

wire = ax.plot_wireframe(X, Y, Z, rstride=10, cstride=10)

ax.set_zlim(zmin, zmax)
ax.grid(True)
ax.zaxis._axinfo['juggled'] = (1, 2, 0)

ax.set_xlabel('t_A')
ax.set_ylabel('t_B - t_A')
ax.set_zlabel('CS A Profit')

plt.show()
