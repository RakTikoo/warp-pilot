"""p669_common.py -- Phase 669 shared
definitions: subject loading, banking,
single-point reads, the polish form.
Registration SS1-SS3."""
import json
import sys

import numpy as np
from scipy.optimize import minimize

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase664/work')
import p417_lib as A  # noqa: E402
import p664_common as C  # noqa: E402
import wa_auditor as wa  # noqa: E402
import p503_lib as p503  # noqa: E402

RES = f'{WP}/phase669/results'
DATA = f'{WP}/phase669/data'
DTYPE = np.float64
EC = ('nec', 'wec', 'sec', 'dec')
BETA = C.BETA  # 0.1363
HS = (0.0375, 0.01875)


def js(o):
    if isinstance(o, dict):
        return {k: js(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [js(v) for v in o]
    if isinstance(o, (np.bool_, bool)):
        return bool(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating, float)):
        return float(o)
    return o


def bank(name, obj, res=RES):
    with open(f'{res}/{name}', 'w') as f:
        json.dump(js(obj), f, indent=1, sort_keys=True)


def load_candidate():
    cand = json.load(open(f'{DATA}/p668_defended_candidate.json'))
    return cand


def build_subject(cand=None):
    if cand is None:
        cand = load_candidate()
    y = np.asarray(cand['y'], dtype=DTYPE)
    builder = C.build(y, 1.0)
    return builder, cand


def point_read(gf, pt, h=0.0375, audit4_h=True):
    """Single-point read: wa margins at h
    (+ audit4 at the same h). Returns a
    flat dict of floats/bools + That."""
    P = np.asarray(pt, dtype=DTYPE)[None, :]
    m = wa.audit(gf, P, h)
    out = {k: float(m[k][0]) for k in
           ('nec', 'wec', 'sec', 'dec', 'rho',
            'sampled_nec')}
    out['typeI'] = bool(m['typeI'][0])
    out['That'] = m['That'][0]
    out['r'] = float(np.linalg.norm(P[0]))
    if audit4_h:
        m4 = p503.audit4(gf, P, h)
        out['a4'] = {k: float(m4[k][0]) for k in
                     ('nec', 'wec', 'sec', 'dec',
                      'sampled_nec')}
        out['a4']['typeI'] = bool(m4['typeI'][0])
    return out


def margin_obj(gf, ch, h=0.0375):
    """The H4-form objective: channel
    margin at (r, theta, phi); NaN or
    out-of-domain -> 1.0."""
    def obj(x):
        r, th, ph = x
        if r < 1.0 or r > 30.0:
            return 1.0
        pt = r * np.array([np.sin(th) * np.cos(ph),
                           np.sin(th) * np.sin(ph),
                           np.cos(th)])
        m = wa.audit(gf, pt[None, :], h)
        v = float(m[ch][0])
        if not np.isfinite(v):
            return 1.0
        return v
    return obj


def polish_generic(gf, obj, r0, dir0):
    """Gate-form (H4) Nelder-Mead polish
    of a point objective from radius r0
    along unit vector dir0."""
    dir0 = np.asarray(dir0, dtype=DTYPE)
    dir0 = dir0 / np.linalg.norm(dir0)
    x0 = np.array([r0,
                   np.arccos(np.clip(dir0[2], -1, 1)),
                   np.arctan2(dir0[1], dir0[0])])
    res = minimize(obj, x0, method='Nelder-Mead',
                   options={'maxiter': 400,
                            'xatol': 1e-5,
                            'fatol': 1e-10})
    r, th, ph = res.x
    pt = r * np.array([np.sin(th) * np.cos(ph),
                       np.sin(th) * np.sin(ph),
                       np.cos(th)])
    return {'start_r': float(r0),
            'start_dir': dir0.tolist(),
            'start_value': float(obj(x0)),
            'polished_r': float(r),
            'polished_point': pt.tolist(),
            'polished_value': float(obj(res.x)),
            'n_evals': int(res.nfev)}


def polish(gf, ch, r0, dir0, h=0.0375):
    """Channel-margin polish (H4 form);
    endpoint re-read by the caller."""
    rec = polish_generic(gf, margin_obj(gf, ch, h),
                         r0, dir0)
    rec['channel'] = ch
    return rec
