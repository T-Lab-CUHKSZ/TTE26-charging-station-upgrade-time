"""Monopoly solver: optimal upgrade time under single-operator control.

When one operator owns both charging stations, the problem becomes a
bilevel optimization: the operator decides both stations' upgrade times
to maximize total profit, while EV users choose stations based on the
Hotelling model.

Market evolution phases:
  Phase 1 (Slow-Slow):  Both stations use slow charging.
  Phase 2 (Fast-Slow):  Station A upgrades first.
  Phase 3 (Fast-Fast):  Station B also upgrades.
"""
import config_monopoly as g
from hotelling import EV_hotelling

import numpy as np


def cal_t_profit(P_f=g.p_F, P_s=g.p_S, t_f=g.t_f, t_s=g.t_s,
                 x_1=g.x_1, x_2=g.x_2):
    """Calculate optimal update time and total profit for the monopolist.

    Returns
    -------
    tuple of (t_a, t_b, pi_m)
        t_a : float - CS A's optimal update time (months)
        t_b : float - CS B's optimal update time (months)
        pi_m : float - Total monopoly profit (CNY)
    """
    S_S = EV_hotelling(x_1, P_s, t_s, x_2, P_s, t_s)
    F_S = EV_hotelling(x_1, P_f, t_f, x_2, P_s, t_s)
    F_F = EV_hotelling(x_1, P_f, t_f, x_2, P_f, t_f)

    t_a = np.log((g.K * np.log(1 + g.rho_k)) / (g.eta * (g.p_F - g.p_S) * (g.L + F_S.x_ne)))
    t_b = np.log((g.K * np.log(1 + g.rho_k)) / (g.eta * (g.p_F - g.p_S) * (g.L - F_S.x_ne)))

    t_a = t_a / (np.log(1 + g.rho_k) - np.log(1 + g.rho))
    t_b = t_b / (np.log(1 + g.rho_k) - np.log(1 + g.rho))

    # Check boundary conditions
    if g.K <= (g.eta * (g.p_F - g.p_S) * (g.L - F_S.x_ne)) / np.log(1 + g.rho_k):
        t_a = 0
        t_b = 0
    elif g.K <= (g.eta * (g.p_F - g.p_S) * (g.L + F_S.x_ne)) / np.log(1 + g.rho_k):
        t_a = 0

    pi_m = cal_mo_profit(t_a, t_b)

    return t_a, t_b, pi_m


def cal_mo_profit(t_a, t_b):
    """Calculate monopoly total profit given update times.

    Parameters
    ----------
    t_a : float - CS A's update time
    t_b : float - CS B's update time

    Returns
    -------
    float
        Total discounted monopoly profit (CNY).
    """
    F_S = EV_hotelling(g.x_1, g.p_F, g.t_f, g.x_2, g.p_S, g.t_s)

    pi_m_s_s = g.p_S * 2 * g.L * g.eta / -np.log(1 + g.rho) * \
               (1 / np.power(1 + g.rho, t_a) - 1 / np.power(1 + g.rho, 0))
    pi_m_f_s = (F_S.profit_a + F_S.profit_b) / -np.log(1 + g.rho) * \
               (1 / np.power(1 + g.rho, t_b) - 1 / np.power(1 + g.rho, t_a))
    pi_m_f_f = g.p_F * 2 * g.L * g.eta / -np.log(1 + g.rho) * \
               (0 - 1 / np.power(1 + g.rho, t_b))

    pi_m = pi_m_s_s + pi_m_f_s + pi_m_f_f - \
           g.K * (1 / np.power(1 + g.rho_k, t_a) + 1 / np.power(1 + g.rho_k, t_b))

    return pi_m
