"""Plot first-order derivative of CS A's profit (duopoly, dynamic demand).

Verifies optimality: the derivative should cross zero at the computed
optimal update time t_A.
"""
import config_duopoly as g
import numpy as np
import matplotlib.pyplot as plt
import derivatives as d

time_points = np.linspace(1, 1000, 500)
diff_values = [d.diff_profit_A(t) for t in time_points]

plt.figure(figsize=(10, 6))
plt.plot(time_points, diff_values, label="Differentiation of CS A Profit")
plt.xlabel("Time (month)")
plt.ylabel("Differentiation (CNY/month)")
plt.title("Differentiation at Different Times")
plt.legend()
plt.grid(True)
plt.ylim(-100, 100)
plt.savefig(g.path + 'dis_diff_t_CSA.jpg')
plt.show()
