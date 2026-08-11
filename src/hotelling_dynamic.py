"""Dynamic Hotelling model with time-varying demand.

Extends the static Hotelling model to account for the gradual adoption
of fast-charging-only users over time. The adoption fraction lambda(t)
grows over time, shifting demand toward fast-charging stations.
"""
import config_duopoly as g
import numpy as np


class EV_hotelling_dynamic:
    """Hotelling game with dynamic demand adoption.

    Same interface as EV_hotelling, but intended for use in the dynamic
    demand solver where lambda(t) modulates the effective market share.
    """

    # Station parameters
    x_a = 0
    x_b = 0
    p_a = 0
    p_b = 0
    t_a = 0
    t_b = 0

    # Environment parameters
    eta = g.eta
    L = g.L
    c_t = g.c_t
    c_d = g.c_d
    t = 0

    # Game results
    x_ne = 0
    profit_a = 0
    profit_b = 0

    isDominant = 0

    def __init__(self, x_a, p_a, t_a, x_b, p_b, t_b,
                 L=g.L, eta=g.eta, c_t=g.c_t, c_d=g.c_d):
        self.x_a = x_a
        self.x_b = x_b
        self.p_a = p_a
        self.p_b = p_b
        self.t_a = t_a
        self.t_b = t_b

        self.L = L
        self.eta = eta
        self.c_t = c_t
        self.c_d = c_d

        self.cal_ne()

    def cal_ne(self):
        """Compute the Nash Equilibrium (same as static model)."""
        if (self.x_b - self.x_a < (self.p_b - self.p_a + self.c_t * (self.t_b - self.t_a)) / self.c_d):
            self.isDominant = 1
            self.x_ne = self.L
            self.profit_a = self.eta * self.p_a * 2 * self.L
        else:
            self.isDominant = 0
            self.x_ne = (self.x_a + self.x_b) / 2 + \
                        (self.p_b - self.p_a + self.c_t * (self.t_b - self.t_a)) / self.c_d / 2
            self.profit_a = self.eta * self.p_a * (self.x_ne + self.L)
            self.profit_b = self.eta * self.p_b * (self.L - self.x_ne)
