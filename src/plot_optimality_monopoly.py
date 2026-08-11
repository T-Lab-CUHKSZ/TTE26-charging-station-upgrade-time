"""Plot 3D profit surface for the monopoly model.

Visualizes the monopoly profit as a function of both stations' update
times (t_A, t_B), demonstrating the existence of a unique global optimum.
"""
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import config_monopoly as g
from mpl_toolkits.mplot3d import Axes3D
from solver_monopoly import cal_t_profit, cal_mo_profit

rho_temp = g.rho

t_a_opt, t_b_opt, profit_opt = cal_t_profit(g.p_F, g.p_S, g.t_f, g.t_s, g.x_1, g.x_2)

# Create t_A axis and selected t_B values
t_a = np.linspace(0, 200, 200)
t_b_values = [0, 20, round(t_b_opt), 500, 1000]
t_b = np.linspace(0, 1000, 200)

plt.rcParams.update({'font.size': 15})
plt.rcParams['lines.linewidth'] = 2
plt.rcParams['savefig.dpi'] = 600

fig = plt.figure(figsize=(14, 14))
ax = fig.add_subplot(111, projection='3d')

# Plot profit curves for each t_B
for tb in t_b_values:
    Z = cal_mo_profit(t_a, tb)
    if tb == round(t_b_opt):
        ax.plot(t_a, [tb] * len(t_a), Z, label=r'$t_B^*$ = ' + str(tb), linestyle='-.')
    elif tb == 0:
        ax.plot(t_a, [tb] * len(t_a), Z, label=r'$t_B$ = ' + str(tb))
    else:
        ax.plot(t_a, [tb] * len(t_a), Z, label=r'$t_B$ = ' + str(tb))

# Plot profit curve at optimal t_A
Z = cal_mo_profit(round(t_a_opt), t_b)
ax.plot(round(t_a_opt), t_b, Z, linestyle='--',
        label=r'$t_A^*$ = ' + str(round(t_a_opt)), color='blue')

ax.set_xlabel('CS A\'s Update Time (month)', labelpad=20)
ax.set_ylabel('CS B\'s Update Time (month)', labelpad=20)
ax.set_zlabel('Profit (CNY)', labelpad=20)

fig_width, fig_height = fig.get_size_inches()
ax.legend(loc='upper right', ncol=2,
          bbox_to_anchor=(1 - 3 / 1.24 / fig_width, 1 - 8 / 1.24 / fig_height))

ax.grid(True)

ax.zaxis._axinfo['juggled'] = (1, 2, 0)
ax.zaxis.set_major_formatter(matplotlib.ticker.ScalarFormatter(useMathText=True))
ax.zaxis.get_major_formatter().set_scientific(True)
ax.zaxis.get_major_formatter().set_powerlimits((0, 3))
ax.view_init(elev=10, azim=-70)
plt.tight_layout()

plt.savefig(g.path + 'mo_pi_ta_tb1.jpg', bbox_inches='tight', pad_inches=0.01)
plt.savefig(g.path + 'mo_pi_ta_tb1.pdf', bbox_inches='tight', pad_inches=0.01)
plt.show()

g.rho = rho_temp
