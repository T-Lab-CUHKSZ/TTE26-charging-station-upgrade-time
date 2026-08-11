"""Plot optimal update time vs. distance cost c_d (duopoly).

Sensitivity analysis showing how the distance cost weight affects
optimal upgrade timing for both leader and follower.
"""
import config_duopoly as g
from solver_duopoly import cal_opt_t

import matplotlib.pyplot as plt

g.rho = g.rho_real

delta_P_1 = 0.5
delta_P_2 = 1
delta_P_3 = 1.5

Cd_values = []
t_a_values_price1 = []
t_b_values_price1 = []
t_a_values_price2 = []
t_b_values_price2 = []
t_a_values_price3 = []
t_b_values_price3 = []

c_d_temp = g.c_d

g.c_d = 0.7
while g.c_d <= 3:
    Cd_values.append(g.c_d)
    [t_a_1, t_b_1, pi_a_1, pi_b_1] = cal_opt_t(g.p, delta_P_1, g.t_f, g.t_s, g.x_1, g.x_2)
    t_a_values_price1.append(t_a_1)
    t_b_values_price1.append(t_b_1)

    [t_a_2, t_b_2, pi_a_2, pi_b_2] = cal_opt_t(g.p, delta_P_2, g.t_f, g.t_s, g.x_1, g.x_2)
    t_a_values_price2.append(t_a_2)
    t_b_values_price2.append(t_b_2)

    [t_a_3, t_b_3, pi_a_3, pi_b_3] = cal_opt_t(g.p, delta_P_3, g.t_f, g.t_s, g.x_1, g.x_2)
    t_a_values_price3.append(t_a_3)
    t_b_values_price3.append(t_b_3)

    g.c_d += 0.1

plt.rcParams.update({'font.size': 55})
plt.rcParams['lines.linewidth'] = 10
plt.rcParams['savefig.dpi'] = 600

# CS A
plt.figure(figsize=(30, 15))
plt.plot(Cd_values, t_a_values_price1, label=r'$\Delta P=0.5$', linestyle='-')
plt.plot(Cd_values, t_a_values_price2, label=r'$\Delta P=1$', linestyle='--')
plt.plot(Cd_values, t_a_values_price3, label=r'$\Delta P=1.5$', linestyle='-.')
plt.legend(loc='upper left')
plt.grid(True)
plt.ylim(0, 210)
plt.xlabel('Distance Cost Weight (CNY/km)')
plt.ylabel('Optimal Update Time (month)')
plt.savefig(g.path + 'duo_t_Cd_PF_CSA.jpg')
plt.savefig(g.path + 'duo_t_Cd_PF_CSA.pdf')
plt.show()

# CS B
plt.figure(figsize=(30, 15))
plt.plot(Cd_values, t_b_values_price1, label=r'$\Delta P=0.5$', linestyle='-')
plt.plot(Cd_values, t_b_values_price2, label=r'$\Delta P=1$', linestyle='--')
plt.plot(Cd_values, t_b_values_price3, label=r'$\Delta P=1.5$', linestyle='-.')
plt.legend(loc='lower right')
plt.grid(True)
plt.ylim(0, 210)
plt.xlabel('Distance Cost Weight (CNY/km)')
plt.ylabel('Optimal Update Time (month)')
plt.savefig(g.path + 'duo_t_Cd_PF_CSB.jpg')
plt.savefig(g.path + 'duo_t_Cd_PF_CSB.pdf')
plt.show()

g.c_d = c_d_temp
