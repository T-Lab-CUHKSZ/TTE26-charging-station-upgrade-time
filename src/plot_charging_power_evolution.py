"""Plot the evolution of charging power and equipment cost over time.

Background figure showing the technology trend from Level 1 AC charging
to liquid-cooled supercharging, motivating the upgrade timing problem.
"""
import matplotlib.pyplot as plt
import numpy as np

charging_power = [1.9, 19.2, 120, 480, 600]
average_cost = [(640 - 100) / 2, (686 - 268) / 2, (140000 - 1180) / 2, 245000, 600000]
labels = ['Level 1 AC \n(2011)', 'Level 2 AC \n(2013)', 'DC (400V) \n(2015)',
          'DC (800V) \n(2019)', 'Liquid-cooled \nSupercharge \n(2024)']
years = [2011, 2013, 2015, 2019, 2024]

plt.rcParams.update({'font.size': 55})
plt.rcParams['lines.linewidth'] = 10
plt.rcParams['savefig.dpi'] = 600

x = np.arange(len(years))
width = 0.6

fig, ax1 = plt.subplots(figsize=(30, 15))

bars = ax1.bar(x, charging_power, width, color='C0', alpha=1, label='Charging Power (kW)')

ax1.set_ylabel('Charging power (kW)')
ax1.set_xticks(x)
ax1.set_xticklabels(labels, fontsize=35)

ax1.tick_params(axis='y', colors='#1f77b4')
ax1.yaxis.label.set_color('#1f77b4')

ax2 = ax1.twinx()
line, = ax2.plot(x, average_cost, color='red', alpha=0.7, marker='o', label='Average Cost')
ax2.set_ylabel('Average Cost (CNY)', fontsize=55)
ax2.ticklabel_format(axis='y', style='sci', scilimits=(0, 0))

ax2.tick_params(axis='y', colors='red')
ax2.yaxis.label.set_color('red')

plt.tight_layout()

from config_duopoly import path
plt.savefig(path + 'power.jpg')
plt.savefig(path + 'power.pdf')
plt.show()
