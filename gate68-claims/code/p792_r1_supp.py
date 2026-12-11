#!/usr/bin/env python3
"""
p792_r1_supp.py -- Phase 792 SS6
supplement: the eval budget stopped
the main attack before the
sampled_nec objective's polishes ran
(0 of 16). This supplement runs that
objective's polishes (8 deepest LHS
points + 4 anatomy seeds), hard cap
1,300 evaluations, so the phase stays
inside the brief's 25,000 screens.
Same H4 form and confirmation rule.
"""
import os
import sys
import time

import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p792_common import (bank, banked, load, point_read,  # noqa: E402
                         pt_to_sph, sph_to_pt, subject, BETA)
import wa_auditor as wa          # noqa: E402
import p417_lib as A             # noqa: E402

CAP = 1300

if banked('p792_r1_supp.json'):
    print('[r1-supp] already banked', flush=True)
    sys.exit(0)
t0 = time.time()
state = load('p792_r1_state.json')
scope = load('p792_gatescope.json')
thr = float(scope['by_h']['h0.0375']['summary']['thr'])
cand, y, builder, shim = subject()
gf = shim.metric_factory(BETA)
evals = [0]


def f(x):
    evals[0] += 1
    r, th, ph = float(x[0]), float(x[1]), float(x[2])
    if not (1.0 <= r <= 30.0) or not np.isfinite(r):
        return 1.0
    pt = sph_to_pt(r, th, ph)
    m = wa.audit(gf, pt.reshape(1, 3), 0.0375)
    v = float(m['sampled_nec'][0])
    return v if np.isfinite(v) else 1.0


rows = state['lhs']
deep = sorted(rows, key=lambda rw: rw['sampled_nec'])[:8]
starts = []
for rw in deep:
    starts.append({'kind': 'lhs_deep',
                   'x0': list(pt_to_sph(rw['pt']))})
odec = np.asarray(
    scope['by_h']['h0.0375']['summary']['all_sig']
    ['dec_pt'], dtype=float)
for rr, d in ((27.0, odec), (27.25, odec),
              (29.0, A.DIRS162[68]), (3.0, odec)):
    pt = rr * np.asarray(d, dtype=float) \
        / np.linalg.norm(d)
    starts.append({'kind': 'anatomy',
                   'x0': list(pt_to_sph(pt))})
ends = []
for st in starts:
    if evals[0] >= CAP - 150:
        break
    res = minimize(f, np.array(st['x0']),
                   method='Nelder-Mead',
                   options={'maxiter': 400, 'xatol': 1e-5,
                            'fatol': 1e-10})
    r, th, ph = (float(res.x[0]), float(res.x[1]),
                 float(res.x[2]))
    ends.append({'kind': st['kind'], 'start': st['x0'],
                 'r': r,
                 'pt': [float(v) for v in sph_to_pt(r, th, ph)],
                 'fun': float(res.fun),
                 'nfev': int(res.nfev)})
# confirmations for negative endpoints
confirmed = []
for e in ends:
    if e['fun'] < 0.0:
        pr = point_read(gf, np.asarray(e['pt'], dtype=float))
        scale = pr['h0.0375']['scale']
        confirmed.append({
            'pt': e['pt'], 'fun': e['fun'], 'reread': pr,
            'significant': bool(scale > thr),
            'confirmed_break': bool(
                pr['h0.0375']['sampled_nec'] < 0.0
                and scale > thr)})
rec = {'objective': 'sampled_nec', 'evals': evals[0],
       'ends': ends, 'confirmed': confirmed,
       'confirmed_breaks': [c for c in confirmed
                            if c['confirmed_break']],
       'lhs_min_sampled_nec': min(rw['sampled_nec']
                                  for rw in rows),
       'spend': {'audits': 0, 'screens': evals[0],
                 'refined': len(confirmed)},
       'wall_s': time.time() - t0}
bank('p792_r1_supp.json', rec)
print(f"[r1-supp] evals={evals[0]} ends={len(ends)} "
      f"breaks={len(rec['confirmed_breaks'])} "
      f"wall={rec['wall_s']:.1f}s", flush=True)
