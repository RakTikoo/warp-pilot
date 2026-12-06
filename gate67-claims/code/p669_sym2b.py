"""p669_sym2b.py -- Phase 669 SS5
arm (ii) evaluation route: re-run
the sym2 derivation to the Ricci
stage and bank the Ricci tensor +
metric + inverse + ADM quantities
(pickle), BEFORE the tetrad
contraction (the stage where the
banked That expressions grew to
~1e7+ nodes and defeated lambdify /
cse / together evaluation on this
VM). Per-point numeric substitution
into the Ricci expressions keeps
every intermediate small.
Derivation identical to p669_sym2
run 2 (chain-rule operator form)."""
import pickle
import sys
import time

import sympy as sp

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase669/work')
from p669_common import bank  # noqa: E402

t00 = time.time()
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
rtrue = sp.sqrt(x**2 + y**2 + z**2)
prod = (g * ginv).subs(rs, rtrue)
bad = []
for i in range(4):
    for j in range(4):
        v = sp.simplify(prod[i, j] - (1 if i == j else 0))
        if v != 0:
            bad.append((i, j))
print(f'[sym2b] inverse verified: {len(bad) == 0} '
      f'({time.time()-t00:.0f} s)', flush=True)
assert not bad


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
print(f'[sym2b] Gamma done ({time.time()-t00:.0f} s)',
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
print(f'[sym2b] Ricci done ({time.time()-t00:.0f} s)',
      flush=True)
with open(f'{WP}/phase669/results/'
          'p669_r2_ricci.pkl', 'wb') as f:
    pickle.dump({
        'Ric': {str(k): v for k, v in Ric.items()},
        'g': {str((i, j)): g[i, j]
              for i in range(4) for j in range(4)},
        'ginv': {str((i, j)): ginv[i, j]
                 for i in range(4) for j in range(4)},
        'alpha2': alpha2,
        'b_up': b_up}, f)
bank('p669_r2_stage2b.json',
     {'inverse_verified': True,
      'wall_s': time.time() - t00,
      'note': 'Ricci-stage bank for the '
              'substitution evaluation route '
              '(I-669-2)'})
print(f'[sym2b] banked wall {time.time()-t00:.0f} s',
      flush=True)
