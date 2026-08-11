"""Duopoly solver: optimal charging station upgrade time under competition.

Computes the optimal upgrade times (t_A, t_B) and profits (pi_A, pi_B)
for two competing charging stations in a Stackelberg game.

Market evolution phases:
  Phase 1 (Slow-Slow):  Both stations use slow charging.
  Phase 2 (Fast-Slow):  Leader (CS A) upgrades; follower (CS B) waits.
  Phase 3 (Fast-Fast):  Follower (CS B) also upgrades.
"""
import config_duopoly as g
from hotelling import EV_hotelling

import numpy as np


def cal_opt_t(P=g.p, delta_P=g.delta_p, t_f=g.t_f, t_s=g.t_s,
              x_1=g.x_1, x_2=g.x_2):
    """Calculate both CSs' optimal update time and profits.

    Returns
    -------
    tuple of (t_a, t_b, pi_a, pi_b)
        t_a : float - Leader CS A's optimal update time (months)
        t_b : float - Follower CS B's optimal update time (months, relative to t_a)
        pi_a : float - Leader CS A's total discounted profit (CNY)
        pi_b : float - Follower CS B's total discounted profit (CNY)
    """
    # Compute Nash Equilibrium profits for each phase
    S_S = EV_hotelling(x_1, P, t_s, x_2, P, t_s, g.L, g.eta, g.c_t, g.c_d)
    F_S = EV_hotelling(x_1, P + delta_P, t_f, x_2, P, t_s, g.L, g.eta, g.c_t, g.c_d)
    F_F = EV_hotelling(x_1, P, t_f, x_2, P, t_f, g.L, g.eta, g.c_t, g.c_d)

    # Calculate t_b (follower's optimal update time)
    A_tb = (F_F.profit_b - F_S.profit_b) / np.log(1 + g.rho)

    t_b = g.K * np.log(1 + g.rho_k) / A_tb / np.log(1 + g.rho)
    t_b = np.log(t_b)
    t_b = t_b / (np.log(1 + g.rho_k) - np.log(1 + g.rho))

    # Calculate pi_b
    pi_b = F_S.profit_b / np.log(1 + g.rho) + \
           (F_F.profit_b - F_S.profit_b) / np.log(1 + g.rho) / np.power(1 + g.rho, t_b) - \
           g.K / np.power(1 + g.rho_k, t_b)

    # Calculate t_a (leader's optimal update time)
    A_ta = (F_S.profit_a - S_S.profit_a) / np.log(1 + g.rho)
    B_ta = (F_S.profit_a - F_F.profit_a) / np.log(1 + g.rho)

    t_a = g.K * np.log(1 + g.rho_k) / (A_ta - B_ta / np.power(1 + g.rho, t_b)) / np.log(1 + g.rho)
    t_a = np.log(t_a)
    t_a = t_a / (np.log(1 + g.rho_k) - np.log(1 + g.rho))

    pi_a = (F_S.profit_a - S_S.profit_a) / np.log(1 + g.rho) / np.power(1 + g.rho, t_a) - \
           (F_S.profit_a - F_F.profit_a) / np.log(1 + g.rho) / np.power(1 + g.rho, t_a + t_b) + \
           S_S.profit_a / np.log(1 + g.rho) - \
           g.K / np.power(1 + g.rho_k, t_a)

    t_b = t_b + t_a  # t_b is defined as time after CS A upgrades

    return t_a, t_b, pi_a, pi_b


def cal_profit_duo(t_a, t_b, P=g.p, delta_P=g.delta_p, t_f=g.t_f, t_s=g.t_s,
                   x_1=g.x_1, x_2=g.x_2):
    """Calculate profits pi_a, pi_b given update times.

    Parameters
    ----------
    t_a : float - CS A's update time
    t_b : float - CS B's update time (must be > t_a)

    Returns
    -------
    tuple of (pi_a, pi_b)
    """
    S_S = EV_hotelling(x_1, P, t_s, x_2, P, t_s, g.L, g.eta, g.c_t, g.c_d)
    F_S = EV_hotelling(x_1, P + delta_P, t_f, x_2, P, t_s, g.L, g.eta, g.c_t, g.c_d)
    F_F = EV_hotelling(x_1, P, t_f, x_2, P, t_f, g.L, g.eta, g.c_t, g.c_d)

    pi_b = F_S.profit_b / np.log(1 + g.rho) + \
           (F_F.profit_b - F_S.profit_b) / np.log(1 + g.rho) / np.power(1 + g.rho, t_b) - \
           g.K / np.power(1 + g.rho_k, t_b)

    t_b = t_b - t_a  # convert to relative time

    pi_a = (F_S.profit_a - S_S.profit_a) / np.log(1 + g.rho) / np.power(1 + g.rho, t_a) - \
           (F_S.profit_a - F_F.profit_a) / np.log(1 + g.rho) / np.power(1 + g.rho, t_a + t_b) + \
           S_S.profit_a / np.log(1 + g.rho) - \
           g.K / np.power(1 + g.rho_k, t_a)

    return pi_a, pi_b


def cal_profit(t, P=g.p, delta_P=g.delta_p, t_f=g.t_f, t_s=g.t_s,
               x_1=g.x_1, x_2=g.x_2):
    """Calculate pi_a(t) and pi_b(t) for a given update time t.

    Combines: pi_a(t_a=t, t_b=t_b*) and pi_b(t=t_a+t).
    Used for plotting profit vs. update time.

    Returns
    -------
    tuple of (pi_a, pi_b)
    """
    S_S = EV_hotelling(x_1, P, t_s, x_2, P, t_s, g.L, g.eta)
    F_S = EV_hotelling(x_1, P + delta_P, t_f, x_2, P, t_s, g.L, g.eta)
    F_F = EV_hotelling(x_1, P, t_f, x_2, P, t_f, g.L, g.eta)

    # Calculate pi_b
    pi_b = F_S.profit_b / np.log(1 + g.rho) + \
           (F_F.profit_b - F_S.profit_b) / np.log(1 + g.rho) / np.power(1 + g.rho, t) - \
           g.K / np.power(1 + g.rho_k, t)

    # Calculate t_b (optimal follower time)
    A_tb = (F_F.profit_b - F_S.profit_b) / np.log(1 + g.rho)
    t_b = g.K * np.log(1 + g.rho_k) / A_tb / np.log(1 + g.rho)
    t_b = np.log(t_b)
    t_b = t_b / (np.log(1 + g.rho_k) - np.log(1 + g.rho))

    # Calculate pi_a
    pi_a = (F_S.profit_a - S_S.profit_a) / np.log(1 + g.rho) / np.power(1 + g.rho, t) - \
           (F_S.profit_a - F_F.profit_a) / np.log(1 + g.rho) / np.power(1 + g.rho, t + t_b) + \
           S_S.profit_a / np.log(1 + g.rho) - \
           g.K / np.power(1 + g.rho_k, t)

    return pi_a, pi_b
