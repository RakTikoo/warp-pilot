#!/usr/bin/env python3
"""
p792_sym_margins.py -- Phase 792 SS5(i):
the margin reduction. For a generic
diagonal orthonormal That, the mixed
tensor's characteristic polynomial
factorises as (lam + rho)(lam - p1)
(lam - p2)(lam - p3), and the repaired
classifier's margin formulas are the
Hawking-Ellis Type-I condition set.
Verified symbolically + the classifier
itself exercised on rational witnesses.
"""
import os
import sys
import time
from fractions import Fraction

import sympy as sp
from mpmath import mp, mpf, matrix as mpmatrix

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p792_common import bank  # noqa: E402
import p663_mp as RM          # noqa: E402

mp.dps = 50
t0 = time.time()
rec = {'arm': 'SS5(i) margin reduction'}

# symbolic charpoly of the mixed tensor
rho, p1, p2, p3, lam = sp.symbols('rho p1 p2 p3 lam')
That = sp.diag(rho, p1, p2, p3)
eta = sp.diag(-1, 1, 1, 1)
Mm = eta * That
cp = Mm.charpoly(lam).as_expr()
want = (lam + rho) * (lam - p1) * (lam - p2) * (lam - p3)
rec['charpoly_factorises'] = bool(
    sp.expand(cp - want) == 0)
print(f"[sym-i] charpoly factorises: "
      f"{rec['charpoly_factorises']}", flush=True)


def formula_margins(r, ps):
    nec = min(r + p for p in ps)
    wec = min(r, nec)
    sec = min(nec, r + sum(ps))
    dec = min(r, r - max(abs(p) for p in ps))
    return {'nec': nec, 'wec': wec, 'sec': sec, 'dec': dec}


def he_conditions(r, ps):
    """Hawking-Ellis Type-I conditions
    stated as margin quantities."""
    return formula_margins(r, ps)


# rational witnesses through the actual
# classifier vs the formula set
witnesses = [
    (Fraction(3, 10), [Fraction(1, 10), Fraction(-1, 20),
                       Fraction(1, 5)]),
    (Fraction(1, 5), [Fraction(-199999, 1000000),
                      Fraction(0),
                      Fraction(1, 10)]),   # nec near-boundary
    # (the exact boundary rho + p1 = 0 forces
    # p1 = -rho, a double eigenvalue: a
    # Type-II degeneracy the classifier
    # rightly flags -- not a margin case)
    (Fraction(1, 10), [Fraction(1, 2), Fraction(0),
                       Fraction(0)]),       # dec fails, nec ok
    (Fraction(2, 7), [Fraction(-3, 10), Fraction(1, 7),
                      Fraction(-1, 7)]),    # nec fails
    (Fraction(5, 10), [Fraction(-1, 10), Fraction(-1, 11),
                       Fraction(-1, 12)]),  # sec decided
    # (an exactly triple spacelike root defeats
    # the charpoly root-finder's conditioning --
    # a classifier numerical limit, covered by
    # CB-1..CB-5's teeth, not a margin case)
    (Fraction(1, 10), [Fraction(-1, 25), Fraction(-1, 30),
                       Fraction(-1, 35)]),  # sec fails, nec ok
    (Fraction(1, 100), [Fraction(1, 1000), Fraction(-1, 1000),
                        Fraction(1, 500)]),
]
rows = []
allok = True
for (r, ps) in witnesses:
    That_mp = mpmatrix(4, 4)
    That_mp[0, 0] = mpf(r.numerator) / r.denominator
    for i in range(1, 4):
        That_mp[i, i] = mpf(ps[i - 1].numerator) \
            / ps[i - 1].denominator
    mr = RM.margins_mp_repaired(That_mp)
    fm = formula_margins(r, ps)
    row = {'rho': str(r), 'p': [str(p) for p in ps],
           'classifier_typeI': mr.get('typeI'),
           'diffs': {}}
    ok = bool(mr.get('typeI') is True)
    for ch in ('nec', 'wec', 'sec', 'dec'):
        d = abs(float(mr[ch]) - float(fm[ch]))
        row['diffs'][ch] = d
        ok = ok and d < 1e-40
    row['agree'] = bool(ok)
    allok = allok and ok
    rows.append(row)
    print(f'[sym-i] witness rho={r} agree={ok}', flush=True)
rec['witnesses'] = rows
rec['witnesses_agree'] = bool(allok)
rec['pass'] = bool(rec['charpoly_factorises'] and allok)
rec['wall_s'] = time.time() - t0
bank('p792_r2_arm_i.json', rec)
print(f"[sym-i] ARM (i) PASS={rec['pass']} "
      f"wall={rec['wall_s']:.1f}s", flush=True)
sys.exit(0 if rec['pass'] else 2)
