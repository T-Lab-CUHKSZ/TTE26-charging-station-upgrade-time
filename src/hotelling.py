"""Hotelling spatial competition model for EV charging stations.

Models a 1-D linear market where two charging stations (CS A and CS B)
compete for EV users. Each user chooses the station that minimizes their
total cost (price + distance cost + charging time cost).

The Nash Equilibrium determines the market boundary x_ne and each
station's profit.
"""
import config_duopoly as g


class EV_hotelling:
    """Hotelling game between two charging stations.

    Parameters
    ----------
    x_a, x_b : float
        Locations of CS A and CS B on the linear market.
    p_a, p_b : float
        Charging prices at CS A and CS B (CNY per kWh).
    t_a, t_b : float
        Charging times at CS A and CS B (hours).
    L : float
        Half-length of the market (market spans [-L, L]).
    eta : float
        User demand density (kWh per km per month).
    c_t : float
        Time cost weight (CNY per hour).
    c_d : float
        Distance cost weight (CNY per km).

    Attributes
    ----------
    x_ne : float
        Nash Equilibrium market boundary. Users in [-L, x_ne] go to CS A;
        users in [x_ne, L] go to CS B.
    profit_a, profit_b : float
        Monthly profits of CS A and CS B.
    isDominant : int
        1 if CS A captures the entire market (dominant), 0 otherwise.
    """

    # Station parameters
    x_a = 0.0
    x_b = 0.0
    p_a = 0.0
    p_b = 0.0
    t_a = 0.0
    t_b = 0.0

    # Environment parameters
    eta = g.eta
    L = g.L
    c_t = g.c_t
    c_d = g.c_d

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
        """Compute the Nash Equilibrium.

        If the price/time advantage is large enough relative to the
        spatial separation, CS A dominates the entire market.
        Otherwise, the market splits at x_ne.
        """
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
