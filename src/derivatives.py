"""Profit derivatives for optimality verification (duopoly).

Computes first-order derivatives of CS A and CS B profits with respect
to their update times, used to verify that the computed optimal times
are indeed stationary points.
"""
import config_duopoly as g
from hotelling import EV_hotelling
import lambda_func as l
import numpy as np


def diff_profit_B(t_B):
    """First-order derivative of CS B's profit w.r.t. update time t_B.

    Parameters
    ----------
    t_B : float
        Follower CS B's update time (months).

    Returns
    -------
    float
        d(pi_B)/d(t_B).
    """
    F_S = EV_hotelling(g.x_1, g.p + g.delta_p, g.t_f, g.x_2, g.p, g.t_s, g.L, g.eta)
    F_F = EV_hotelling(g.x_1, g.p, g.t_f, g.x_2, g.p, g.t_f, g.L, g.eta)

    lam = l.lambda_t(t_B)

    pi_F_S_tb = (1 - lam) * g.eta * g.p * (g.L - F_S.x_ne)
    pi_F_F = g.eta * g.p * (g.L - F_F.x_ne)

    first = (pi_F_S_tb - pi_F_F) / np.power(1 + g.rho, t_B)
    second = g.K * np.log(1 + g.rho_k) / np.power(1 + g.rho_k, t_B)
    diff = first + second

    return diff


def diff_profit_A(t_A, t_B=10):
    """First-order derivative of CS A's profit w.r.t. update time t_A.

    Parameters
    ----------
    t_A : float
        Leader CS A's update time (months).
    t_B : float
        Follower CS B's update time (months).

    Returns
    -------
    float
        d(pi_A)/d(t_A).
    """
    S_S = EV_hotelling(g.x_1, g.p, g.t_s, g.x_2, g.p, g.t_s, g.L, g.eta)
    F_S = EV_hotelling(g.x_1, g.p + g.delta_p, g.t_f, g.x_2, g.p, g.t_s, g.L, g.eta)
    F_F = EV_hotelling(g.x_1, g.p, g.t_f, g.x_2, g.p, g.t_f, g.L, g.eta)

    pi_F_S_0 = l.lambda_t(0, g.rho_lam) * g.eta * (g.p + g.delta_p) * 2 * g.L + \
               (1 - l.lambda_t(0, g.rho_lam)) * g.eta * (g.p + g.delta_p) * (g.L + F_S.x_ne)
    pi_S_S = g.eta * g.p * (g.L + S_S.x_ne)

    pi_F_S_tb = l.lambda_t(t_B, g.rho_lam) * g.eta * (g.p + g.delta_p) * 2 * g.L + \
                (1 - l.lambda_t(t_B, g.rho_lam)) * g.eta * (g.p + g.delta_p) * (g.L + F_S.x_ne)
    pi_F_F = g.eta * (g.p + g.delta_p) * (g.L + F_F.x_ne)

    first = -(pi_F_S_0 - pi_S_S) / np.power(1 + g.rho, t_A)
    second = (pi_F_S_tb - pi_F_F) / np.power(1 + g.rho, t_A + t_B)
    third = g.K * np.log(1 + g.rho_k) / np.power(1 + g.rho_k, t_A)
    diff = first + second + third
    return diff
