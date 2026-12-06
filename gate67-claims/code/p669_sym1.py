"""p669_sym1.py -- Phase 669 SS5 arms
(i) and (iii): the margin reduction
and the static identities, with
SymPy. Registration SS5."""
import json
import sys
import time

import sympy as sp

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase669/work')
from p669_common import bank  # noqa: E402

out = {'arms': {}}
t0 = time.time()

# ---------- arm (i): margin reduction
rho, p1, p2, p3, lam = sp.symbols('rho p1 p2 p3 lam')
That = sp.diag(rho, p1, p2, p3)
eta = sp.diag(-1, 1, 1, 1)
Mm = eta * That
cp = sp.factor(Mm.charpoly(lam).as_expr())
expect = (lam + rho) * (lam - p1) * (lam - p2) * (lam - p3)
arm_i = {'charpoly': str(cp),
         'charpoly_matches': bool(sp.expand(cp - expect) == 0)}
nec = sp.Min(rho + p1, rho + p2, rho + p3)
sec = sp.Min(nec, rho + p1 + p2 + p3)
dec = sp.Min(rho, rho - sp.Max(sp.Abs(p1), sp.Abs(p2),
                               sp.Abs(p3)))
wec = sp.Min(rho, nec)
arm_i['conditions'] = {
    'nec_slack': 'min_i(rho + p_i)',
    'wec_slack': 'min(rho, nec)',
    'sec_slack': 'min(nec, rho + p1 + p2 + p3)',
    'dec_slack': 'min(rho, rho - max_i|p_i|)'}
import random  # noqa: E402
random.seed(669)
ok = True
for _ in range(400):
    vals = [random.randint(-6, 6) for _ in range(4)]
    sub = {rho: vals[0], p1: vals[1], p2: vals[2],
           p3: vals[3]}
    mvals = {k: float(v.subs(sub)) for k, v in
             (('nec', nec), ('wec', wec), ('sec', sec),
              ('dec', dec))}
    he = (vals[0] >= 0
          and all(vals[0] + v >= 0 for v in vals[1:])
          and vals[0] + sum(vals[1:]) >= 0
          and all(vals[0] >= abs(v) for v in vals[1:]))
    margins_nonneg = all(v >= 0 for v in mvals.values())
    if he != margins_nonneg:
        ok = False
        arm_i['counterexample'] = {'vals': vals, 'm': mvals}
        break
arm_i['he_iff_margins_nonneg_400_witnesses'] = bool(ok)
arm_i['pass'] = bool(arm_i['charpoly_matches'] and ok)
out['arms']['i_margin_reduction'] = arm_i
print(f"[sym1] arm (i) pass={arm_i['pass']}", flush=True)

# ---------- arm (iii): static identities
r, th = sp.symbols('r th', positive=True)
t_s, ph = sp.symbols('t ph')
m = sp.Function('m')(r)
a = sp.Function('a')(r)
B = 1 / (1 - 2 * m / r)
g = sp.zeros(4, 4)
g[0, 0] = -sp.exp(2 * a)
g[1, 1] = B
g[2, 2] = r**2
g[3, 3] = r**2 * sp.sin(th)**2
ginv = g.inv()
X = [t_s, r, th, ph]
# dg[mu][nu][sigma]
dg = [[[sp.diff(g[mu, nu], X[sg]) for sg in range(4)]
       for nu in range(4)] for mu in range(4)]
Gam = [[[0] * 4 for _ in range(4)] for _ in range(4)]
for aa in range(4):
    for bb in range(4):
        for cc in range(4):
            s = 0
            for dd in range(4):
                s += ginv[aa, dd] * (
                    dg[dd][cc][bb] + dg[dd][bb][cc]
                    - dg[bb][cc][dd]) / 2
            Gam[aa][bb][cc] = sp.simplify(s)
Ric = [[0] * 4 for _ in range(4)]
for bb in range(4):
    for dd in range(4):
        s = 0
        for aa in range(4):
            s += sp.diff(Gam[aa][bb][dd], X[aa])
            s -= sp.diff(Gam[aa][bb][aa], X[dd])
            for ee in range(4):
                s += Gam[aa][aa][ee] * Gam[ee][bb][dd]
                s -= Gam[aa][dd][ee] * Gam[ee][bb][aa]
        Ric[bb][dd] = sp.simplify(s)
Rsc = sum(ginv[i, j] * Ric[i][j]
          for i in range(4) for j in range(4))
Gmn = [[sp.simplify(Ric[i][j] - Rsc * g[i, j] / 2)
        for j in range(4)] for i in range(4)]
Gmix = [[sp.simplify(sum(ginv[i, k] * Gmn[k][j]
                         for k in range(4)))
         for j in range(4)] for i in range(4)]
mp_ = sp.diff(m, r)
rho_expr = mp_ / (4 * sp.pi * r**2)
checks = {}
checks['Gtt_eq_-2mp/r2'] = bool(sp.simplify(
    Gmix[0][0] - (-2 * mp_ / r**2)) == 0)
ap = m / (r * (r - 2 * m))
app = sp.diff(ap, r)
# G^r_r = 8 pi p_r; the construction's
# a' relation is the TOV relation at
# p_r = 0, so G^r_r must vanish under
# a' = ap, a'' = ap' (the a'' terms
# cancel between R_rr and the trace).
Grr_sub = Gmix[1][1].subs(
    sp.diff(a, r, 2), app).subs(sp.diff(a, r), ap)
checks['Grr_eq_0_under_ap'] = bool(
    sp.simplify(Grr_sub) == 0)
checks['Grr_value'] = str(sp.simplify(Grr_sub))
Gth = Gmix[2][2].subs(sp.diff(a, r, 2), app).subs(
    sp.diff(a, r), ap)
Gth = sp.simplify(Gth)
target = 8 * sp.pi * (r * rho_expr * ap / 2)
checks['Gth_eq_8pi*r*rho*ap/2'] = bool(
    sp.simplify(Gth - target) == 0)
checks['Gth_value'] = str(Gth)
checks['target'] = str(target)
arm_iii = {'checks': checks,
           'Gtt': str(Gmix[0][0]),
           'pass': bool(all(v for k, v in checks.items()
                            if isinstance(v, bool)))}
out['arms']['iii_static_identities'] = arm_iii
print(f"[sym1] arm (iii) pass={arm_iii['pass']} "
      f"checks="
      f"{ {k: v for k, v in checks.items() if isinstance(v, bool)} }",
      flush=True)
out['wall_s'] = time.time() - t0
bank('p669_r2_stage1.json', out)
print(f'[sym1] banked wall {out["wall_s"]:.1f} s',
      flush=True)
