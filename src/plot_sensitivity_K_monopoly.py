"""Plot optimal update time vs. update cost K (monopoly).

Shows how both stations' optimal update times change with the initial
update cost, for different fast-charging prices.
"""
import config_monopoly as g
from solver_monopoly import cal_t_profit

import matplotlib.pyplot as plt

K_values = []
t_a_values = []
t_b_values = []
t_a_values_high_PF = []
t_b_values_high_PF = []

k_temp = g.K
p_F_temp = g.p_F

g.K = 0
while g.K <= 100e4:
    K_values.append(g.K)
    [t_a_i, t_b_i, pi_mo] = cal_t_profit(g.p_F, g.p_S, g.t_f, g.t_s, g.x_1, g.x_2)
    t_a_values.append(t_a_i)
    t_b_values.append(t_b_i)

    g.p_F = 3.5
    [t_a_i, t_b_i, pi_mo] = cal_t_profit(g.p_F, g.p_S, g.t_f, g.t_s, g.x_1, g.x_2)
    t_a_values_high_PF.append(t_a_i)
    t_b_values_high_PF.append(t_b_i)
    g.p_F = p_F_temp

    g.K += 1e4

plt.rcParams.update({'font.size': 55})
plt.rcParams['lines.linewidth'] = 10
plt.rcParams['savefig.dpi'] = 600

plt.figure(figsize=(30, 15))
plt.plot(K_values, t_a_values, label=r'$t_A^*,P_F=2$', linestyle='-')
plt.plot(K_values, t_b_values, label=r'$t_B^*,P_F=2$', linestyle='--')
plt.plot(K_values, t_a_values_high_PF, label=r'$t_A^*,P_F=3.5$', linestyle='-.')
plt.plot(K_values, t_b_values_high_PF, label=r'$t_B^*,P_F=3.5$', linestyle=':')
plt.legend(loc='upper left')
plt.grid(True)
plt.ylim(0, 250)
plt.xlabel('Update Cost (CNY)')
plt.ylabel('Optimal Update Time (month)')
plt.savefig(g.path + 'mo_t_K_PF.jpg')
plt.savefig(g.path + 'mo_t_K_PF.pdf')
plt.show()

g.K = k_temp
