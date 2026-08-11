"""Plot profit vs. update time for the duopoly model.

Demonstrates that the computed optimal update times are global maxima
of the profit functions, for different demand densities (eta).
"""
import config_duopoly as g
from solver_duopoly import cal_profit, cal_opt_t
import numpy as np
import matplotlib.pyplot as plt

eta_1 = 100
eta_2 = 150
eta_3 = 200

profit_a_1 = []
profit_b_1 = []
profit_a_2 = []
profit_b_2 = []
profit_a_3 = []
profit_b_3 = []

temp = g.eta

rho_temp = g.rho
g.rho = g.rho_real

run_real = True
if run_real:
    g.rho = g.rho_real
    g.K = g.K_real
    g.p = g.p_real
    g.L = g.L_real
    g.x_1 = g.x_1_real
    g.x_2 = g.x_2_real

# Compute optimal update times
g.eta = eta_1
[t_a_1, t_b_1, pi_1, pi_2] = cal_opt_t(g.p, g.delta_p, g.t_f, g.t_s, g.x_1, g.x_2)

g.eta = eta_2
[t_a_2, t_b_2, pi_1, pi_2] = cal_opt_t(g.p, g.delta_p, g.t_f, g.t_s, g.x_1, g.x_2)

g.eta = eta_3
[t_a_3, t_b_3, pi_1, pi_2] = cal_opt_t(g.p, g.delta_p, g.t_f, g.t_s, g.x_1, g.x_2)

# Generate profit curves
time_points = np.linspace(0, 300, 1000)
for t in time_points:
    g.eta = eta_1
    [pi_a, pi_b] = cal_profit(t)
    profit_a_1.append(pi_a)
    profit_b_1.append(pi_b)

    g.eta = eta_2
    [pi_a, pi_b] = cal_profit(t)
    profit_a_2.append(pi_a)
    profit_b_2.append(pi_b)

    g.eta = eta_3
    [pi_a, pi_b] = cal_profit(t)
    profit_a_3.append(pi_a)
    profit_b_3.append(pi_b)

plt.rcParams.update({'font.size': 55})
plt.rcParams['lines.linewidth'] = 10
plt.rcParams['savefig.dpi'] = 600

# CS A
plt.figure(figsize=(30, 15))
plt.plot(time_points, profit_a_1, label=r'$\eta=100$', linestyle='-')
plt.axvline(t_a_1, linestyle=':')
print(t_a_1)

plt.plot(time_points, profit_a_2, label=r'$\eta=150$', color='orange', linestyle='--')
plt.axvline(t_a_2, linestyle=':', color='orange')
print(t_a_2)

plt.plot(time_points, profit_a_3, label=r'$\eta=200$', color='green', linestyle='-.')
plt.axvline(t_a_3, linestyle=':', color='green')
print(t_a_3)

plt.xlabel("Update Time (month)")
plt.ylabel("Profit (CNY)")
plt.ylim(0, 5e5)
plt.ticklabel_format(axis='y', style='sci', scilimits=(0, 0))
plt.legend(loc='lower right')
plt.grid(True)
plt.savefig(g.path + 'duo_pi_t_eta_CSA.jpg')
plt.savefig(g.path + 'duo_pi_t_eta_CSA.pdf')
plt.show()

# CS B
plt.figure(figsize=(30, 15))
plt.plot(time_points, profit_b_1, label=r'$\eta=100$', linestyle='-')
plt.axvline(t_b_1 - t_a_1, linestyle=':')
print(t_b_1 - t_a_1)

plt.plot(time_points, profit_b_2, label=r'$\eta=150$', color='orange', linestyle='--')
plt.axvline(t_b_2 - t_a_2, linestyle=':', color='orange')
print(t_b_2 - t_a_2)

plt.plot(time_points, profit_b_3, label=r'$\eta=200$', color='green', linestyle='-.')
plt.axvline(t_b_3 - t_a_3, linestyle=':', color='green')
print(t_b_3 - t_a_3)

plt.xlabel("Update Time after Leader CS Updated (month)")
plt.ylabel("Profit (CNY)")
plt.ylim(0, 5e5)
plt.ticklabel_format(axis='y', style='sci', scilimits=(0, 0))
plt.legend()
plt.grid(True)
plt.savefig(g.path + 'duo_pi_t_eta_CSB.jpg')
plt.savefig(g.path + 'duo_pi_t_eta_CSB.pdf')
plt.show()

g.eta = temp
g.rho = rho_temp
