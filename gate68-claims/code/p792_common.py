#!/usr/bin/env python3
"""
p792_common.py -- Phase 792 (GATE-68)
shared code: subject loading (via
p789_lib, the banked path of record),
banking, single-point reads and the
H4 polish form. float64 exact.
"""
import json
import os
import sys
import time

import numpy as np
from scipy.optimize import minimize

WP = '/home/hatch/workspace/warp-pilot'
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(WP, 'phase792', 'results')
for p in (f'{WP}/phase789/work', f'{WP}/phase788/work',
          f'{WP}/phase664/work', f'{WP}/phase663/work',
          f'{WP}/phase669/work', f'{WP}/gate66/work',
          f'{WP}/gate6', f'{WP}/phase50'):
    if p not in sys.path:
        sys.path.insert(0, p)

import wa_auditor as wa          # noqa: E402
import p417_lib as A             # noqa: E402
import p503_lib as p503          # noqa: E402
import p789_lib as L             # noqa: E402

BETA = 0.1363
EPS = 2e-3
HS = (0.0375, 0.01875)
CH = ('nec', 'wec', 'sec', 'dec')


def bank(name, obj):
    path = os.path.join(RES, name)
    tmp = path + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(obj, f, indent=1)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)
    return path


def load(name):
    with open(os.path.join(RES, name)) as f:
        return json.load(f)


def banked(name):
    return os.path.exists(os.path.join(RES, name))


def fence_stamp():
    """Write (once) and return the unix
    stamp of the first deciding read."""
    p = os.path.join(RES, 'p792_wall_start.txt')
    if os.path.exists(p):
        return float(open(p).read().strip())
    t = time.time()
    with open(p, 'w') as f:
        f.write(repr(t))
    return t


def subject(eps=EPS):
    """The member's (builder, shim) at
    the given rotation dose."""
    cand = json.load(open(
        f'{WP}/phase668/results/'
        'p668_defended_candidate.json'))
    y = cand['y']
    builder = L.C.build(y, 1.0)
    shim = L.RotShim(builder, float(eps))
    return cand, y, builder, shim


def point_read(gf, pt):
    """wa margins at both h + audit4 at
    h = 0.0375 + sampled_nec at one
    point (pt a length-3 array)."""
    pt = np.asarray(pt, dtype=np.float64).reshape(1, 3)
    out = {}
    for h in HS:
        m = wa.audit(gf, pt, h)
        hk = f'h{h}'
        out[hk] = {c: float(m[c][0]) for c in CH}
        out[hk]['typeI'] = bool(m['typeI'][0])
        out[hk]['sampled_nec'] = float(m['sampled_nec'][0])
        out[hk]['scale'] = float(
            np.max(np.abs(m['That'][0])))
    m4 = p503.audit4(gf, pt, 0.0375)
    out['audit4'] = {c: float(m4[c][0]) for c in CH}
    out['audit4']['typeI'] = bool(m4['typeI'][0])
    return out


def sph_to_pt(r, th, ph):
    return np.array([r * np.sin(th) * np.cos(ph),
                     r * np.sin(th) * np.sin(ph),
                     r * np.cos(th)])


def polish_generic(objective, starts, maxiter=400):
    """H4-form Nelder-Mead polishes over
    (r, theta, phi). starts: list of
    (r, theta, phi). Returns endpoint
    dicts (unread)."""
    ends = []
    for (r0, t0, p0) in starts:
        x0 = np.array([r0, t0, p0])
        res = minimize(objective, x0, method='Nelder-Mead',
                       options={'maxiter': maxiter,
                                'xatol': 1e-5, 'fatol': 1e-10})
        r, th, ph = (float(res.x[0]), float(res.x[1]),
                     float(res.x[2]))
        ends.append({'r': r, 'theta': th, 'phi': ph,
                     'pt': [float(v) for v in sph_to_pt(r, th, ph)],
                     'fun': float(res.fun),
                     'nit': int(res.nit), 'nfev': int(res.nfev)})
    return ends


def pt_to_sph(pt):
    pt = np.asarray(pt, dtype=np.float64)
    r = float(np.linalg.norm(pt))
    th = float(np.arccos(np.clip(pt[2] / r, -1.0, 1.0)))
    ph = float(np.arctan2(pt[1], pt[0]))
    return r, th, ph
