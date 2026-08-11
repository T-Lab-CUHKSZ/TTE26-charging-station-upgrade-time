"""Dynamic demand solver: optimal upgrade time under evolving user preferences.

Extends the duopoly model to account for the gradual adoption of
fast-charging-only users. As lambda(t) grows, an increasing fraction of
users refuse slow charging, shifting the competitive dynamics.

Key insight: if the adoption rate rho_lam exceeds the profit discount
rate rho, upgrading may become suboptimal — the market evolves faster
than the payoff can be captured.
"""
import config_duopoly as g
from hotelling_dynamic import EV_hotelling_dynamic

import numpy as np


def cal_opt_t(p=g.p, delta_p=g.delta_p, t_f=g.t_f, t_s=g.t_s,
              x_1=g.x_1, x_2=g.x_2):
    """Calculate both CSs' optimal update time and profits under dynamic demand.

    Returns
    -------
    tuple of (t_a, t_b, pi_a, pi_b)
        t_a : float - Leader CS A's optimal update time (months)
        t_b : float - Follower CS B's optimal update time (months, relative to t_a)
        pi_a : float - Leader CS A's total discounted profit (CNY)
        pi_b : float - Follower CS B's total discounted profit (CNY)
    """
    # Compute Nash Equilibrium for each phase
    S_S = EV_hotelling_dynamic(x_1, p, t_s, x_2, p, t_s, g.L, g.eta)
    F_S = EV_hotelling_dynamic(x_1, p + delta_p, t_f, x_2, p, t_s, g.L, g.eta)
    F_F = EV_hotelling_dynamic(x_1, p, t_f, x_2, p, t_f, g.L, g.eta)

    # Calculate t_b via binary search
    t_b = bin_search_tb(0, 1e6, F_S, F_F, p, delta_p)

    t_a = cal_opt_ta(t_b, S_S, F_S, F_F, p, delta_p)

    t_b = t_b + t_a  # t_b is defined as time after CS A upgrades

    pi_a, pi_b = cal_profit(t_a, t_b, p, delta_p, t_f, t_s, x_1, x_2)

    return t_a, t_b, pi_a, pi_b


def cal_profit(t_a, t_b, p=g.p, delta_p=g.delta_p, t_f=g.t_f, t_s=g.t_s,
               x_1=g.x_1, x_2=g.x_2):
    """Calculate profits pi_a, pi_b given update times under dynamic demand.

    Parameters
    ----------
    t_a : float - CS A's update time
    t_b : float - CS B's update time (must be > t_a)

    Returns
    -------
    tuple of (pi_a, pi_b)
    """
    if t_b < t_a:
        raise ValueError("t_b cannot be smaller than t_a!", t_a, t_b)

    S_S = EV_hotelling_dynamic(x_1, p, t_s, x_2, p, t_s, g.L, g.eta)
    F_S = EV_hotelling_dynamic(x_1, p + delta_p, t_f, x_2, p, t_s, g.L, g.eta)
    F_F = EV_hotelling_dynamic(x_1, p, t_f, x_2, p, t_f, g.L, g.eta)

    from scipy.integrate import quad

    # --- CS B profit ---
    pi_b_s_s = g.eta * p * g.L / -np.log(1 + g.rho) * \
               (1 / np.power(1 + g.rho, t_a) - 1 / np.power(1 + g.rho, 0))
    pi_b_f_f = g.eta * p * g.L / -np.log(1 + g.rho) * \
               (0 - 1 / np.power(1 + g.rho, t_b))

    def cal_pi_b_f_s(t_a, F_S, F_F):
        def Pi_b_f_s(t):
            return (1 - g.cal_lambda_t(t - t_a)) * g.eta * p * (g.L - F_S.x_ne)

        def integrand_b(t):
            return Pi_b_f_s(t) * np.power(1 / (1 + g.rho), t)

        pi_b_f_s, err = quad(integrand_b, 0, t_b)
        return pi_b_f_s

    pi_b_f_s = cal_pi_b_f_s(t_a, F_S, F_F)
    pi_b = pi_b_s_s + pi_b_f_f + pi_b_f_s - g.K / np.power(1 + g.rho_k, t_b)

    # --- CS A profit ---
    pi_a_s_s = g.eta * p * g.L / -np.log(1 + g.rho) * \
               (1 / np.power(1 + g.rho, t_a) - 1 / np.power(1 + g.rho, 0))
    pi_a_f_f = g.eta * p * g.L / -np.log(1 + g.rho) * \
               (0 - 1 / np.power(1 + g.rho, t_b))

    def cal_pi_a_f_s(t_a, S_S, F_S, F_F):
        def Pi_a_f_s(t):
            return (1 - g.cal_lambda_t(t - t_a)) * g.eta * (p + delta_p) * (g.L + F_S.x_ne) + \
                   g.cal_lambda_t(t - t_a) * g.eta * (p + delta_p) * 2 * g.L

        def integrand_a(t):
            return Pi_a_f_s(t) * np.power(1 / (1 + g.rho), t)

        pi_a_f_s, err = quad(integrand_a, t_a, t_b)
        return pi_a_f_s

    pi_a_f_s = cal_pi_a_f_s(t_a, S_S, F_S, F_F)
    pi_a = pi_a_s_s + pi_a_f_f + pi_a_f_s - g.K / np.power(1 + g.rho_k, t_a)

    return pi_a, pi_b


def cal_opt_ta(t_B, S_S, F_S, F_F, p, delta_p):
    """Calculate leader CS A's optimal update time given t_B.

    Returns float('inf') if the upgrade condition is not satisfied.
    """
    pi_F_S_0 = g.cal_lambda_t(0) * g.eta * (p + delta_p) * 2 * g.L + \
               (1 - g.cal_lambda_t(0)) * g.eta * (p + delta_p) * (g.L + F_S.x_ne)
    pi_S_S = g.eta * p * (g.L + S_S.x_ne)
    A_ta_d = pi_F_S_0 - pi_S_S

    pi_F_S_t_B = g.cal_lambda_t(t_B) * g.eta * (p + delta_p) * 2 * g.L + \
                 (1 - g.cal_lambda_t(t_B)) * g.eta * (p + delta_p) * (g.L + F_S.x_ne)
    pi_F_F = g.eta * p * (g.L + F_F.x_ne)
    B_ta_d = pi_F_S_t_B - pi_F_F

    condition = A_ta_d - B_ta_d / np.power(1 + g.rho, t_B)
    if condition <= 0:
        return float('inf')

    numerator = np.log(g.K * np.log(1 + g.rho_k) / condition)
    denominator = np.log((1 + g.rho_k) / (1 + g.rho))

    t_A = numerator / denominator

    return t_A


def cal_L_minus_R(t_B, F_S, F_F, p, delta_p):
    """Evaluate the residual of the follower's optimality equation (Eq. 37).

    Returns (left - right). Zero crossing indicates the optimal t_B.
    """
    pi_F_F = g.eta * p * (g.L - F_F.x_ne)
    pi_F_S_tb = (1 - g.cal_lambda_t(t_B)) * g.eta * p * (g.L - F_S.x_ne)

    left = np.power((1 + g.rho_k) / (1 + g.rho), t_B) * (pi_F_F - pi_F_S_tb)
    right = g.K * np.log(1 + g.rho_k)
    return left - right


def bin_search_tb(left, right, F_S, F_F, p, delta_p):
    """Binary search for the follower's optimal update time t_B.

    Solves cal_L_minus_R(t_B) = 0 by bisection.
    """
    if left > right:
        raise ValueError("Binary search error! %d, %d", left, right)

    mid = (left + right) / 2

    if abs(cal_L_minus_R(mid, F_S, F_F, p, delta_p)) < 1e-4:
        return mid

    if cal_L_minus_R(mid, F_S, F_F, p, delta_p) > 0:
        right = mid
    elif cal_L_minus_R(mid, F_S, F_F, p, delta_p) < 0:
        left = mid
    else:
        return mid

    return bin_search_tb(left, right, F_S, F_F, p, delta_p)
