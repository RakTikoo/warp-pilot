"""p669_sym2.py -- Phase 669 SS5 arm
(ii), run 2 (run 1 failed at the
first differentiation: sympy cannot
differentiate an undefined function
of sqrt(x^2+y^2+z^2); preserved in
results/p669_sym2_run1.log).

Formulation: r is an independent
symbol; spatial derivatives use the
chain-rule operator
  D_i E = (dE/dr)(x_i/r) + dE/dx_i|_r
which is exact for E built from
profile functions of r and explicit
(x, y, z). The supplied inverse is
verified after substituting
r -> sqrt(x^2+y^2+z^2) back.
Eulerian That extracted as formulas
in (x, y, z, beta, profile values +
1st/2nd r-derivatives); banked
(pickle) for SS4 and the float64
agreement check. Registration SS5(ii).
"""
import pickle
import sys
import time

import sympy as sp

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase669/work')
from p669_common import bank  # noqa: E402

t00 = time.time()
rec = {'stages': {}, 'run': 2}
x, y, z, beta = sp.symbols('x y z beta')
rs = sp.symbols('r', positive=True)
A = sp.Function('A')(rs)
S = sp.Function('S')(rs)
B = sp.Function('B')(rs)
coords = [x, y, z]

E_ = sp.exp(2 * A)
g = sp.zeros(4, 4)
g[0, 0] = -E_
g[0, 1] = g[1, 0] = -beta * S
for i in range(3):
    for j in range(3):
        g[i + 1, j + 1] = (1 if i == j else 0) \
            + (B - 1) * coords[i] * coords[j] / rs**2
gam_inv = sp.zeros(3, 3)
for i in range(3):
    for j in range(3):
        gam_inv[i, j] = (1 if i == j else 0) \
            - ((B - 1) / B) * coords[i] * coords[j] / rs**2
b_cov = [-beta * S, 0, 0]
b_up = [sum(gam_inv[i, j] * b_cov[j] for j in range(3))
        for i in range(3)]
alpha2 = E_ + sum(b_cov[i] * b_up[i] for i in range(3))
ginv = sp.zeros(4, 4)
ginv[0, 0] = -1 / alpha2
for i in range(3):
    ginv[0, i + 1] = ginv[i + 1, 0] = b_up[i] / alpha2
    for j in range(3):
        ginv[i + 1, j + 1] = gam_inv[i, j] \
            - b_up[i] * b_up[j] / alpha2
# inverse verification with r restored
rtrue = sp.sqrt(x**2 + y**2 + z**2)
prod = (g * ginv).subs(rs, rtrue)
bad = []
for i in range(4):
    for j in range(4):
        v = sp.simplify(prod[i, j] - (1 if i == j else 0))
        if v != 0:
            bad.append((i, j, str(v)[:120]))
rec['stages']['inverse_verified'] = (len(bad) == 0)
rec['stages']['inverse_bad'] = bad
print(f'[sym2] inverse verified: {len(bad) == 0} '
      f'({time.time()-t00:.0f} s)', flush=True)
if bad:
    bank('p669_r2_stage2.json', rec)
    sys.exit(2)


def Dop(expr, i):
    return sp.diff(expr, rs) * coords[i] / rs \
        + sp.diff(expr, coords[i])


def DG(mu, nu, sg):
    if sg == 0:
        return sp.Integer(0)
    return Dop(g[mu, nu], sg - 1)


Gam = {}
for aa in range(4):
    for bb in range(4):
        for cc in range(bb, 4):
            s = 0
            for dd in range(4):
                s += ginv[aa, dd] * (
                    DG(dd, cc, bb) + DG(dd, bb, cc)
                    - DG(bb, cc, dd)) / 2
            Gam[(aa, bb, cc)] = s
            Gam[(aa, cc, bb)] = s
print(f'[sym2] Gamma done ({time.time()-t00:.0f} s)',
      flush=True)


def DGam(aa, bb, cc, sg):
    if sg == 0:
        return sp.Integer(0)
    return Dop(Gam[(aa, bb, cc)], sg - 1)


Ric = {}
for bb in range(4):
    for dd in range(4):
        s = 0
        for aa in range(4):
            s += DGam(aa, bb, dd, aa)
            s -= DGam(aa, bb, aa, dd)
            for ee in range(4):
                s += Gam[(aa, aa, ee)] * Gam[(ee, bb, dd)]
                s -= Gam[(aa, dd, ee)] * Gam[(ee, bb, aa)]
        Ric[(bb, dd)] = s
print(f'[sym2] Ricci done ({time.time()-t00:.0f} s)',
      flush=True)
Rsc = sum(ginv[i, j] * Ric[(i, j)]
          for i in range(4) for j in range(4))
Tmn = {(i, j): (Ric[(i, j)]
                - Rsc * g[i, j] / 2) / (8 * sp.pi)
       for i in range(4) for j in range(4)}
print(f'[sym2] Einstein done ({time.time()-t00:.0f} s)',
      flush=True)

alpha = sp.sqrt(alpha2)
u = [1 / alpha] + [-b_up[i] / alpha for i in range(3)]
sqB = sp.sqrt(B)
er = [0] + [coords[i] / (rs * sqB) for i in range(3)]
h2 = sp.sqrt(x**2 + y**2)
e2 = [0, -y / h2, x / h2, 0]
e3 = [0,
      -z * x / (rs * h2),
      -z * y / (rs * h2),
      h2 / rs]
legs = [u, er, e2, e3]
That = {}
for a_ in range(4):
    for b_ in range(a_, 4):
        s = 0
        for mu in range(4):
            for nu in range(4):
                s += legs[a_][mu] * legs[b_][nu] \
                    * Tmn[(mu, nu)]
        That[(a_, b_)] = s
print(f'[sym2] That done ({time.time()-t00:.0f} s)',
      flush=True)

A0, A1, A2 = sp.symbols('A0 A1 A2')
S0, S1, S2 = sp.symbols('S0 S1 S2')
B0, B1, B2 = sp.symbols('B0 B1 B2')
repl = {sp.diff(A, rs, 2): A2, sp.diff(S, rs, 2): S2,
        sp.diff(B, rs, 2): B2,
        sp.diff(A, rs): A1, sp.diff(S, rs): S1,
        sp.diff(B, rs): B1,
        A: A0, S: S0, B: B0}
That_sym = {}
for k, v in That.items():
    That_sym[k] = v.xreplace(repl)
leftover = [str(k) for k, v in That_sym.items()
            if v.has(sp.Derivative)]
rec['stages']['leftover_derivatives'] = leftover
rec['stages']['wall_s'] = time.time() - t00
with open(f'{WP}/phase669/results/'
          'p669_r2_formulas.pkl', 'wb') as f:
    pickle.dump({'That': {str(k): v
                          for k, v in That_sym.items()},
                 'symbols': ['x', 'y', 'z', 'beta', 'r',
                             'A0', 'A1', 'A2',
                             'S0', 'S1', 'S2',
                             'B0', 'B1', 'B2']}, f)
bank('p669_r2_stage2.json', rec)
print(f'[sym2] banked; leftover derivatives: '
      f'{leftover}; wall {rec["stages"]["wall_s"]:.0f} s',
      flush=True)
