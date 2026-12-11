#!/usr/bin/env python3
"""
p792_sym_static.py -- Phase 792
SS5(iii): the static identities, by an
independent spherical-coordinate
computation. Metric diag(-exp(2A(r)),
1/(1 - 2 m(r)/r), r^2, r^2 sin^2 th).
Checks: G^t_t = -2 m'/r^2 identically;
G^r_r = 0 under A' = m/(r (r - 2m));
the That spectrum {-rho, 0,
r rho A'/2, r rho A'/2}, rho =
m'/(4 pi r^2).
"""
import os
import sys
import time

import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p792_common import bank  # noqa: E402

t0 = time.time()
t, r, th, ph = sp.symbols('t r th ph')
m = sp.Function('m')
A = sp.Function('A')
coords = [t, r, th, ph]
g = sp.diag(-sp.exp(2 * A(r)),
            1 / (1 - 2 * m(r) / r),
            r**2, r**2 * sp.sin(th)**2)
ginv = g.inv()
# Christoffel
dg = [[[sp.diff(g[mu, nu], coords[sg])
        for sg in range(4)] for nu in range(4)]
      for mu in range(4)]
Gam = [[[sum(ginv[lam, sg] * (dg[nu][sg][mu]
                              + dg[mu][sg][nu]
                              - dg[mu][nu][sg])
             for sg in range(4)) / 2
         for nu in range(4)] for mu in range(4)]
       for lam in range(4)]
# Ricci (same convention as p792_sym)
Ric = sp.zeros(4, 4)
for mu in range(4):
    for nu in range(4):
        e = 0
        for lam in range(4):
            e += sp.diff(Gam[lam][nu][mu], coords[lam])
            e -= sp.diff(Gam[lam][lam][mu], coords[nu])
            for sg in range(4):
                e += Gam[lam][lam][sg] * Gam[sg][nu][mu]
                e -= Gam[lam][nu][sg] * Gam[sg][lam][mu]
        Ric[mu, nu] = e
R = sum(ginv[i, j] * Ric[i, j]
        for i in range(4) for j in range(4))
G = Ric - sp.Rational(1, 2) * R * g
Gm = ginv * G          # mixed G^mu_nu
mp_ = sp.diff(m(r), r)
rec = {'arm': 'SS5(iii) static identities'}
# (1) G^t_t = -2 m'/r^2
d1 = sp.simplify(Gm[0, 0] + 2 * mp_ / r**2)
rec['Gtt_identity_zero'] = bool(d1 == 0)
print(f'[sym-iii] G^t_t + 2m\'/r^2 simplifies to '
      f'{d1}', flush=True)
# (2) G^r_r = 0 under the a' relation
Aprime = m(r) / (r * (r - 2 * m(r)))
Grr = Gm[1, 1].subs(sp.diff(A(r), r), Aprime)
d2 = sp.simplify(Grr)
rec['Grr_zero_under_relation'] = bool(d2 == 0)
print(f'[sym-iii] G^r_r under relation simplifies '
      f'to {d2}', flush=True)
# (3) theta component: T^th_th =
# r rho A'/2 with rho = m'/(4 pi r^2),
# under the relation and its derivative
rho = mp_ / (4 * sp.pi * r**2)
A2 = sp.diff(Aprime, r)   # A'' under the relation
Gth = Gm[2, 2].subs(sp.diff(A(r), (r, 2)), A2)
Gth = Gth.subs(sp.diff(A(r), r), Aprime)
target = 8 * sp.pi * (r * rho * Aprime / 2)
d3 = sp.simplify(Gth - target)
rec['Gthth_identity_zero'] = bool(d3 == 0)
print(f'[sym-iii] G^th_th - 8pi*(r rho A\'/2) '
      f'simplifies to {d3}', flush=True)
# phi = theta by symmetry
Gph = Gm[3, 3].subs(sp.diff(A(r), (r, 2)), A2)
Gph = Gph.subs(sp.diff(A(r), r), Aprime)
d4 = sp.simplify(Gph - Gth)
rec['Gphiphi_equals_Gthth'] = bool(d4 == 0)
rec['spectrum'] = ('{-rho, 0, r rho A\'/2, '
                   'r rho A\'/2} for the mixed '
                   'Eulerian That under the '
                   'a\' relation')
rec['pass'] = bool(rec['Gtt_identity_zero']
                   and rec['Grr_zero_under_relation']
                   and rec['Gthth_identity_zero']
                   and rec['Gphiphi_equals_Gthth'])
rec['wall_s'] = time.time() - t0
bank('p792_r2_arm_iii.json', rec)
print(f"[sym-iii] ARM (iii) PASS={rec['pass']} "
      f"wall={rec['wall_s']:.1f}s", flush=True)
sys.exit(0 if rec['pass'] else 2)
