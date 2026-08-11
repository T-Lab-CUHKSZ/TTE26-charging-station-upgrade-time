"""Plot optimal update time vs. price premium delta_P (duopoly).

Sensitivity analysis showing how the fast-charging price premium
affects optimal upgrade timing, for different update costs.
"""
import config_duopoly as g
from solver_duopoly import cal_opt_t

import matplotlib.pyplot as plt

K_1 = 30e4
K_2 = 50e4
K_3 = 80e4

pf_values = []
t_a_values_cost1 = []
t_b_values_cost1 = []
t_a_values_cost2 = []
t_b_values_cost2 = []
t_a_values_cost3 = []
t_b_values_cost3 = []

delta_p_temp = g.delta_p
K_temp = g.K

g.rho = g.rho_real

g.delta_p = 0.5

while g.delta_p <= 5 - g.p:
    pf_values.append(g.delta_p)

    g.K = K_1
    [t_a_1, t_b_1, pi_a_1, pi_b_1] = cal_opt_t(g.p, g.delta_p, g.t_f, g.t_s, g.x_1, g.x_2)
    t_a_values_cost1.append(t_a_1)
    t_b_values_cost1.append(t_b_1)

    g.K = K_2
    [t_a_2, t_b_2, pi_a_2, pi_b_2] = cal_opt_t(g.p, g.delta_p, g.t_f, g.t_s, g.x_1, g.x_2)
    t_a_values_cost2.append(t_a_2)
    t_b_values_cost2.append(t_b_2)

    g.K = K_3
    [t_a_3, t_b_3, pi_a_3, pi_b_3] = cal_opt_t(g.p, g.delta_p, g.t_f, g.t_s, g.x_1, g.x_2)
    t_a_values_cost3.append(t_a_3)
    t_b_values_cost3.append(t_b_3)

    g.delta_p += 0.05

plt.rcParams.update({'font.size': 55})
plt.rcParams['lines.linewidth'] = 10
plt.rcParams['savefig.dpi'] = 600

# CS A
plt.figure(figsize=(30, 15))
plt.plot(pf_values, t_a_values_cost1, label=r'K=30e4', linestyle='-')
plt.plot(pf_values, t_a_values_cost2, label=r'K=50e4', linestyle='--')
plt.plot(pf_values, t_a_values_cost3, label=r'K=80e4', linestyle='-.')
plt.legend()
plt.grid(True)
plt.ylim(0, 250)
plt.xlabel('$\Delta P$ (CNY/kWh)')
plt.ylabel('Optimal Update Time (month)')
plt.savefig(g.path + 'duo_t_pf_K_CSA.jpg')
plt.savefig(g.path + 'duo_t_pf_K_CSA.pdf')
plt.show()

# CS B
plt.figure(figsize=(30, 15))
plt.plot(pf_values, t_b_values_cost1, label=r'K=30e4', linestyle='-')
plt.plot(pf_values, t_b_values_cost2, label=r'K=50e4', linestyle='--')
plt.plot(pf_values, t_b_values_cost3, label=r'K=80e4', linestyle='-.')
plt.legend()
plt.grid(True)
plt.ylim(0, 250)
plt.xlabel('$\Delta P$ (CNY/kWh)')
plt.ylabel('Optimal Update Time (month)')
plt.savefig(g.path + 'duo_t_pf_K_CSB.jpg')
plt.savefig(g.path + 'duo_t_pf_K_CSB.pdf')
plt.show()

g.delta_p = delta_p_temp
g.K = K_temp
