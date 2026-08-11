"""Lambda(t): adoption fraction of fast-charging-only users.

Models the dynamic demand shift where an increasing fraction of EV users
become "fast-charging-only" (refuse slow charging) over time.

    lambda(t) = 1 - 1/(1+rho_lam)^t

where rho_lam is the adoption rate parameter.
"""
import numpy as np
import config_duopoly as g


def lambda_t(t, rho=g.rho_lam):
    """Adoption fraction of fast-charging-only users at time t.

    Parameters
    ----------
    t : float
        Time point (months).
    rho : float
        Adoption rate parameter.

    Returns
    -------
    float
        Fraction of users who only accept fast charging.
    """
    lam = 1 - 1 / np.power(1 + rho, t)
    return lam


def diff_lambda(t, rho=g.rho_lam):
    """First derivative of lambda(t) with respect to t.

    Parameters
    ----------
    t : float
        Time point (months).
    rho : float
        Adoption rate parameter.

    Returns
    -------
    float
        d(lambda)/dt.
    """
    diff = np.log(1 + rho) / np.power(1 + rho, t)
    return diff
