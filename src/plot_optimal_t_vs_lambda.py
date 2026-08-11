"""Plot optimal update time vs. adoption rate rho_lam (dynamic demand).

Shows how the leader and follower optimal update times change with the
adoption rate of fast-charging-only users, for different price premiums.

Key finding: when rho_lam exceeds the profit discount rate rho,
upgrading may become suboptimal (infinite optimal time).
"""
import config_duopoly as g
import numpy as np
import matplotlib.pyplot as plt
from solver_dynamic import cal_opt_t

rho_temp = g.rho_lam
delta_p_temp = g.delta_p

t_as_low_Pf = []
t_bs_low_Pf = []
t_as_high_Pf = []
t_bs_high_Pf = []
rho_lams = []
rho_lam = 0
while rho_lam <= 0.6:
    g.rho_lam = rho_lam

    t_a, t_b, pi_a, pi_b = cal_opt_t(g.p, g.delta_p, g.t_f, g.t_s, g.x_1, g.x_2)

    t_as_low_Pf.append(t_a)
    t_bs_low_Pf.append(t_b)

    g.delta_p = 3
    t_a, t_b, pi_a, pi_b = cal_opt_t(g.p, g.delta_p, g.t_f, g.t_s, g.x_1, g.x_2)

    t_as_high_Pf.append(t_a)
    t_bs_high_Pf.append(t_b)

    g.delta_p = delta_p_temp
    rho_lams.append(rho_lam)

    rho_lam += 0.02

plt.rcParams.update({'font.size': 55})
plt.rcParams['lines.linewidth'] = 10
plt.rcParams['savefig.dpi'] = 600

plt.figure(figsize=(30, 15))
plt.plot(rho_lams, t_as_low_Pf, label=r'$t_A,\Delta P=0.5$', linestyle='-')
plt.plot(rho_lams, t_bs_low_Pf, label=r'$t_B,\Delta P=0.5$', linestyle='--')
plt.plot(rho_lams, t_as_high_Pf, label=r'$t_A,\Delta P=3$', linestyle='-.')
plt.plot(rho_lams, t_bs_high_Pf, label=r'$t_B,\Delta P=3$', linestyle=':')

plt.xlabel(r'$\rho_{\lambda}$')
plt.ylabel("Optimal Update Time (month)")
plt.legend()
plt.grid(True)
plt.savefig(g.path + 'dis_opt_t_rhol.jpg')
plt.savefig(g.path + 'dis_opt_t_rhol.pdf')
plt.show()
