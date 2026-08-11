"""Plot the adoption function lambda(t) for different adoption rates.

Visualizes how the fraction of fast-charging-only users grows over time
for different values of the adoption rate parameter rho_lam.
"""
import matplotlib.pyplot as plt
import config_duopoly as g
import lambda_func as l
import numpy as np

time_points = np.linspace(0, 500, 100)

rho_lam_1 = 0.09
rho_lam_2 = 0.05
rho_lam_3 = 0.01

lambda_values_1 = [l.lambda_t(t, rho=rho_lam_1) for t in time_points]
lambda_values_2 = [l.lambda_t(t, rho=rho_lam_2) for t in time_points]
lambda_values_3 = [l.lambda_t(t, rho=rho_lam_3) for t in time_points]

plt.rcParams.update({'font.size': 12})
plt.rcParams['lines.linewidth'] = 2
plt.rcParams['savefig.dpi'] = 1000

plt.plot(time_points, lambda_values_1, label=r"$\rho_l$=0.09")
plt.plot(time_points, lambda_values_2, label=r"$\rho_l$=0.05")
plt.plot(time_points, lambda_values_3, label=r"$\rho_l$=0.01")
plt.xlabel("Time (month)")
plt.ylabel("Lambda")
plt.title("Lambda at Different Times")
plt.legend()
plt.grid(True)
plt.savefig(g.path + 'dis_lambda_t.jpg')
plt.show()
