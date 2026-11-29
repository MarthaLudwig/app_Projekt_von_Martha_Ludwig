# Imprtiere Funktionen aus den Untermoduln in den Paket-Nsamensraum
from .formatting import*
from .basis import*
from .timer import*

# Instanz erstellen
formatting = Formatting()
basis =  Basis("")
timer = Timer()

alpha = formatting.alpha
beta = formatting.beta
gamma = formatting.gamma
delta = formatting.delta
epsilon = formatting.epilon
zeta = formatting.zeta
eta = formatting.eta
theta = formatting.theta
iota = formatting.iota
kappa = formatting.kappa
my = formatting.my
ny = formatting.ny
xi = formatting.xi
omikron = formatting.omikron
rho = formatting.rho
tau = formatting.tau
ypsilon = formatting.ypsilon
phi = formatting.phi
chi = formatting.chi
psi = formatting.psi
omega = formatting.omega

a = formatting.a
b = formatting.b
c = formatting.c
d = formatting.d
f = formatting.f
g = formatting.g
h = formatting.h
l = formatting.l
m = formatting.m
o = formatting.o
p = formatting.p
q = formatting.q
r = formatting.r
s = formatting.s
t = formatting.t
u = formatting.u
v = formatting.v
w = formatting.w
x = formatting.x
y = formatting.y
z = formatting.z

k = formatting.k
n = formatting.n

print = formatting.print

get_wert = basis.get_wert
set_wert = basis.set_wert

my_timer = timer.my_timer
m_t = timer.m_t

__all__griechische_buchstaben_eins = ['alpha', 'beta', 'gamma', 'delta', 'epsilon','zeta', 'eta', 'theta', 'iota']

__all__griechische_buchstaben_zwei = ['kappa', 'my', 'ny', 'xi', 'omikron', 'rho', 'tau', 'ypsilon', 'phi']

__all__griechische_buchstaben_drei = ['chi', 'psi', 'omega']

__all__griechische_buchstaben = __all__griechische_buchstaben_eins + __all__griechische_buchstaben_zwei + __all__griechische_buchstaben_drei

__all__variablen_eins = ['a', 'b', 'c', 'd', 'f', 'g', 'h', 'l', 'm']

__all__variablen_zwei = ['o', 'p', 'q', 'r', 's', 't', 'u', 'v']

__all__variablen_drei = ['x', 'y', 'z']

__all__variablen = __all__variablen_eins + __all__variablen_zwei + __all__variablen_drei

__all__laufvariablen = ['k', 'n']

__all__formatting_funktionen = ['formatting', 'print']

__all__basis_funktionen = ['basis', 'get_wert', 'set_wert']

__all__timer_funktionen = ['timer', 'my_timer', 'm_t']

__all__funktionen = __all__formatting_funktionen + __all__basis_funktionen + __all__timer_funktionen

__all__ = __all__funktionen + __all__griechische_buchstaben +  __all__variablen + __all__laufvariablen