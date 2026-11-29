import sympy as sp

class Formatting:
    def __init__(self):

        self.alpha, self.beta, self.gamma, self.delta, self.epilon = sp.symbols('alpha beta gamma delta epsilon')
        self.zeta, self.eta, self.theta,self.iota, self.kappa = sp.symbols('zeta eta theta iota kappa')
        self.my, self.ny, self.xi, self.omikron, self.rho = sp.symbols('my ny xi omikron rho')
        self.tau, self.ypsilon, self.phi, self.chi, self.psi = sp.symbols('tau ypsilon phi chi psi')
        self.omega = sp.symbols('omega')

        self.a, self.b, self.c, self.d, self.f = sp.symbols('a b c d f')
        self.g, self.h, self.l, self.m, self.o = sp.symbols('g h l m o')
        self.p, self.q, self.r, self.s, self.t = sp.symbols('p q r s t')
        self.u, self.v, self.w, self.x, self.y = sp.symbols('u v w x y')
        self.z = sp.symbols('z')

        self.k, self.n = sp.symbols('k n',integer = True)

        self.pi = sp.pi
        self.i = sp.I
        self.e = sp.E

        self.unendlich = sp.oo

        self._setup()

    def _setup(self):

        sp.init_printing(use_unicode = True, wrap_line = False)

    def print(self, *obj):

        schoener_text = " ".join(sp.pretty(x) for x in obj)
        sp.pprint(schoener_text)