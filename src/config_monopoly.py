"""Global configuration for the monopoly (single-operator) market model.

All monetary values are in CNY. Distance in km. Time in months.
"""
import os

# --- Discounting factors ---
rho = 0.001       # Discounting factor for long-term reward (3D plot)
rho_real = 0.0079  # Real-world discounting factor
rho_k = 0.0341    # Discounting factor of decreasing update cost

# --- Update cost ---
K_real = 28e4
K = 30e4          # Initial update cost (CNY)

# --- Market geometry ---
L_real = 11 / 2
L = 10            # Half-length of 1-D linear market (km)
x_1 = -10         # Location of CS A
x_2 = 10          # Location of CS B

x_1_real = -L_real
x_2_real = L_real

# --- User cost parameters ---
c_d = 1           # Distance cost weight (CNY per km)
c_t = 30          # Time cost weight (CNY per hour)

# --- Pricing ---
p_F = 2           # Fast charging price (CNY per kWh)
p_S = 1.5         # Slow charging price (CNY per kWh)
p_S_real = 1.47   # Real-world slow charging price

# --- Charging time ---
t_f = 50 / 200    # Fast charging time: 50 kWh @ 200 kW
t_s = 50 / 80     # Slow charging time: 50 kWh @ 80 kW

# --- Demand density ---
# Shenzhen data: 13128767 * 30 / 2000 / 1000 ~ 197 kWh/(km*month)
eta = 197

# --- Switch to real-world parameters ---
run_real = True
if run_real:
    rho = rho_real
    K = K_real
    p_S = p_S_real
    L = L_real
    x_1 = x_1_real
    x_2 = x_2_real

# --- Figure output directory ---
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'figures') + os.sep
