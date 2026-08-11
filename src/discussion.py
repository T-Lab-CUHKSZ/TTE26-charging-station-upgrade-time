"""Extended discussion: sensitivity analysis and boundary conditions.

Computes optimal update times under the dynamic demand model with
varying adoption rates, and verifies the conditions under which
upgrading becomes suboptimal.
"""
import config_duopoly as g
from hotelling import EV_hotelling
import lambda_func as l

import numpy as np

# Precompute Nash Equilibria for each phase
S_S = EV_hotelling(g.x_1, g.p, g.t_s, g.x_2, g.p, g.t_s, g.L, g.eta)
F_S = EV_hotelling(g.x_1, g.p + g.delta_p, g.t_f, g.x_2, g.p, g.t_s, g.L, g.eta)
F_F = EV_hotelling(g.x_1, g.p, g.t_f, g.x_2, g.p, g.t_f, g.L, g.eta)


def cal_t_A(t_B=10, rho_l=g.rho_lam):
    """Calculate CS A's optimal update time given t_B and adoption rate.

    Parameters
    ----------
    t_B : float
        Follower CS B's update time (months).
    rho_l : float
        Adoption rate of fast-charging-only users.

    Returns
    -------
    float
        Optimal update time for CS A (months). Returns np.nan if the
        upgrade condition is not satisfied.
    """
    pi_F_S_0 = l.lambda_t(0, rho=rho_l) * g.eta * (g.p + g.delta_p) * 2 * g.L + \
               (1 - l.lambda_t(0, rho=rho_l)) * g.eta * (g.p + g.delta_p) * (g.L + F_S.x_ne)
    pi_S_S = g.eta * g.p * (g.L + S_S.x_ne)

    pi_F_S_t_B = l.lambda_t(t_B, rho=rho_l) * g.eta * (g.p + g.delta_p) * 2 * g.L + \
                 (1 - l.lambda_t(t_B, rho=rho_l)) * g.eta * (g.p + g.delta_p) * (g.L + F_S.x_ne)
    pi_F_F = g.eta * g.p * (g.L + F_F.x_ne)

    condition = pi_F_S_0 - pi_S_S - (pi_F_S_t_B - pi_F_F) / np.power(1 + g.rho, t_B)
    if condition <= 0:
        return np.nan

    numerator = np.log(g.K * np.log(1 + g.rho_k) / condition)
    denominator = np.log((1 + g.rho_k) / (1 + g.rho))

    t_A = numerator / denominator

    return t_A


def cal_condition(t_B=10):
    """Evaluate the upgrade condition (around Eq. 40).

    If the condition is negative, upgrading is not profitable for CS A.

    Returns
    -------
    float
        Condition value. Positive means upgrading is optimal.
    """
    pi_F_S_0 = l.lambda_t(0, rho=g.rho_lam) * g.eta * (g.p + g.delta_p) * 2 * g.L + \
               (1 - l.lambda_t(0, rho=g.rho_lam)) * g.eta * (g.p + g.delta_p) * (g.L + F_S.x_ne)
    pi_S_S = g.eta * g.p * (g.L + S_S.x_ne)

    pi_F_S_t_B = l.lambda_t(t_B, rho=g.rho_lam) * g.eta * (g.p + g.delta_p) * 2 * g.L + \
                 (1 - l.lambda_t(t_B, rho=g.rho_lam)) * g.eta * (g.p + g.delta_p) * (g.L + F_S.x_ne)
    pi_F_F = g.eta * g.p * (g.L + F_F.x_ne)

    condition = pi_F_S_0 - pi_S_S - (pi_F_S_t_B - pi_F_F) / np.power(1 + g.rho, t_B)

    return condition


def cal_t_B():
    """Calculate CS B's optimal update time via bisection.

    Returns
    -------
    float
        Optimal update time for CS B (months).
    """
    t_B_1 = 1
    t_B_2 = 1000

    t_B = cal_tb_value(t_B_1, t_B_2)

    return t_B


def cal_37_value(t_B):
    """Evaluate the residual of Eq. 37 (left - right).

    Returns
    -------
    float
        Residual. Zero crossing indicates the optimal t_B.
    """
    pi_F_F = g.eta * g.p * (g.L - F_F.x_ne)
    pi_F_S_t_B = (1 - l.lambda_t(t_B)) * g.eta * g.p * (g.L - F_S.x_ne)

    left = np.power((1 + g.rho_k) / (1 + g.rho), t_B) * (pi_F_F - pi_F_S_t_B)
    right = g.K * np.log(1 + g.rho_k)
    return left - right


def cal_tb_value(t_B_1, t_B_2):
    """Bisection search for t_B where cal_37_value crosses zero.

    Parameters
    ----------
    t_B_1, t_B_2 : float
        Search interval [t_B_1, t_B_2].
    """
    mid = (t_B_1 + t_B_2) / 2

    if (t_B_2 - t_B_1) < 0.01:
        return mid

    if cal_37_value(mid) > 0:
        t_B_2 = mid
    elif cal_37_value(mid) < 0:
        t_B_1 = mid
    else:
        return mid

    return cal_tb_value(t_B_1, t_B_2)
