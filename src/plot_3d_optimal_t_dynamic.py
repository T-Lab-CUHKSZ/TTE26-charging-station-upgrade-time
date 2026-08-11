"""Plot 3D surface of CS A's optimal update time vs. (t_B, rho_lam).

Shows how the leader's optimal update time varies with the follower's
update time and the adoption rate of fast-charging-only users.
"""
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import config_duopoly as g
from discussion import cal_t_A

tb = np.linspace(0, 100, 100)
rhol = np.linspace(0, 0.2, 100)

X, Y = np.meshgrid(tb, rhol)

Z = np.zeros_like(X)

for i in range(len(tb)):
    for j in range(len(rhol)):
        result = cal_t_A(X[i, j], Y[i, j])
        Z[i, j] = result

# Clip Z values for visualization
zmin = 0
zmax = 700
Z[Z < zmin] = np.nan
Z[Z > zmax] = np.nan

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

wire = ax.plot_wireframe(X, Y, Z, rstride=5, cstride=5)

ax.grid(True)

ax.set_xlabel('CS B\'s Update Time')
ax.set_ylabel(r'$\rho_l$')
ax.set_zlabel('Optimal Update Time for CS A')
ax.set_title('Optimal Update Time for CS A')

plt.show()
