"""Global configuration for the duopoly (two-player competitive) market model.

All monetary values are in CNY. Distance in km. Time in months.
"""
import os

# --- Discounting factors ---
rho = 0.01        # Discounting factor for long-term reward
rho_real = 0.0079  # Real-world discounting factor (calibrated)

rho_k = 0.0341    # Discounting factor of decreasing update cost
                  # (from ~$100 to ~$20 per unit in 48 months)

# --- Update cost ---
K = 30e4          # Initial update cost (CNY)
K_real = 28e4     # Real-world update cost

# --- Market geometry ---
L = 10            # Half-length of 1-D linear market (km)
L_real = 11 / 2   # Real-world half-length

x_1 = -10         # Location of CS A
x_2 = 10          # Location of CS B

x_1_real = -L_real
x_2_real = L_real

# --- User cost parameters ---
c_d = 1           # Distance cost weight (CNY per km)
c_t = 30          # Time cost weight (CNY per hour)

# --- Pricing ---
p = 1.5           # Slow charging price (CNY per kWh)
p_real = 1.47     # Real-world slow charging price
delta_p = 0.5     # Price premium for fast charging (CNY per kWh)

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
    p = p_real
    L = L_real
    x_1 = x_1_real
    x_2 = x_2_real

# --- Figure output directory ---
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'figures') + os.sep

# --- Dynamic demand parameter (for discussion / dynamic model) ---
rho_lam = 0.2     # Adoption rate of fast-charging-only users


def cal_lambda_t(t):
    """Adoption fraction of fast-charging-only users at time t.

    lambda(t) = 1 - 1/(1+rho_lam)^t
    """
    import numpy as np
    return 1 - 1 / np.power(1 + rho_lam, t)
