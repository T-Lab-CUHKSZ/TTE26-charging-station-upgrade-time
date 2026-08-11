"""Plot first-order derivative of CS B's profit (duopoly, dynamic demand).

Verifies optimality: the derivative should cross zero at the computed
optimal update time t_B.
"""
import config_duopoly as g
import numpy as np
import matplotlib.pyplot as plt
import derivatives as d

time_points = np.linspace(0, 1000, 500)
diff_values = [d.diff_profit_B(t) for t in time_points]

plt.figure(figsize=(10, 6))
plt.plot(time_points, diff_values, label="Differentiation of CS B Profit")
plt.xlabel("Time (month)")
plt.ylabel("Differentiation (CNY/month)")
plt.title("Differentiation at Different Times")
plt.legend()
plt.grid(True)
plt.ylim(-1000, 1000)
plt.savefig(g.path + 'dis_diff_t_CSB.jpg')
plt.show()
