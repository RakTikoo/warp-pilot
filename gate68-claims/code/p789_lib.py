"""p789_lib.py -- Phase 789 shared instruments
(registration E-789-1..4). The closed rotating
factory is 788's, imported unchanged; the auditor
is the standing stack (p417_lib + wa_auditor),
imported read-only. The phase supplies only
factories, a general-beta shim, the screen, and
the deciding quote.
"""
import json
import os
import sys
import time

import numpy as np

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase788/work')
sys.path.insert(0, f'{WP}/phase664/work')
sys.path.insert(0, f'{WP}/gate6')
import p417_lib as A          # noqa: E402
import wa_auditor as wa       # noqa: E402
import p664_common as C       # noqa: E402
import p788_rot as R          # noqa: E402

DTYPE = np.float64
GATE = R.GATE_BETA            # 0.1363
HS = (0.0375, 0.01875)
HK = ('h0.0375', 'h0.01875')
EC = ('nec', 'wec', 'sec', 'dec')
FAIL = -1e30
RES = os.path.join(WP, 'phase789', 'results')
os.makedirs(RES, exist_ok=True)

EPS_SEED = 1e-3
W_MIN = float(np.log2(DTYPE(1e-4) / DTYPE(EPS_SEED)))
W_MAX = float(np.log2(DTYPE(3e-2) / DTYPE(EPS_SEED)))

_cand = json.load(open(f'{WP}/phase668/results/'
                       'p668_defended_candidate.json'))
Y_SUBJ = np.asarray(_cand['y'], dtype=DTYPE)
PTS, RADP = A.pts_1020_control()


def eps_of_w(w):
    return float(DTYPE(EPS_SEED) * (DTYPE(2.0) ** DTYPE(w)))


def w_of_eps(eps):
    return float(np.log2(DTYPE(eps) / DTYPE(EPS_SEED)))


def z_seed():
    return np.concatenate([Y_SUBJ, [DTYPE(0.0)]])


def z_of(y, eps):
    return np.concatenate([np.asarray(y, dtype=DTYPE),
                           [DTYPE(w_of_eps(eps))]])


def build(y):
    return C.build(np.asarray(y, dtype=DTYPE), 1.0)


class RotShim:
    """Builder shim for p417_lib.full_audit at any
    beta: metric_factory(beta) returns 788's closed
    factory for (builder, eps, beta). At beta =
    0.1363 this is 788's ClosedBuilderShim without
    the assert."""

    def __init__(self, builder, eps):
        self._builder = builder
        self._eps = DTYPE(eps)

    def metric_factory(self, beta):
        return R.closed_factory(self._builder, self._eps,
                                DTYPE(beta))


def dump(path, obj):
    with open(path, 'w') as f:
        json.dump(obj, f, indent=1, sort_keys=True,
                  default=lambda o: float(o)
                  if isinstance(o, (np.floating,))
                  else bool(o)
                  if isinstance(o, (np.bool_,))
                  else int(o)
                  if isinstance(o, (np.integer,))
                  else str(o))
        f.flush()
        os.fsync(f.fileno())


def banked(name):
    p = os.path.join(RES, name)
    return json.load(open(p)) if os.path.exists(p) else None


def sec_slice(m):
    """SEC-at-7.0 slice from one raw wa.audit result:
    the exact-radius slice (|radp - 7| < 1e-9) and
    the context band (|radp - 7| <= 0.5)."""
    sec = np.asarray(m['sec'], dtype=DTYPE)
    out = {}
    for tag, mask in (
            ('r7_exact', np.abs(RADP - 7.0) < 1e-9),
            ('r7_band', np.abs(RADP - 7.0) <= 0.5 + 1e-9)):
        v = sec[mask]
        v = v[np.isfinite(v)]
        out[tag] = {'n': int(mask.sum()),
                    'sec_min': (float(v.min())
                                if v.size else None)}
    return out


def screen_eval(z):
    """E-789-3's screen. Returns (score, parts).
    parts carries the full screen record incl. the
    SEC-at-7.0 slice. Construction failures spend
    no audit and are tagged fail_kind
    'construction'; audit failures 'audit'."""
    z = np.asarray(z, dtype=DTYPE)
    y = z[:30]
    w = float(z[30])
    eps = eps_of_w(w)
    if not (W_MIN - 1e-12 <= w <= W_MAX + 1e-12):
        return FAIL, {'fail_kind': 'construction',
                      'error': f'eps {eps:.6e} out of bounds',
                      'eps': eps}
    try:
        b = build(y)
    except Exception as e:
        return FAIL, {'fail_kind': 'construction',
                      'error': f'{type(e).__name__}: {e}',
                      'eps': eps}
    try:
        gf = R.closed_factory(b, eps, GATE)
        m = A.audit_chunked(gf, PTS, 0.0375, wa.audit)
        s = A.summarise(m, PTS, RADP)
        a = s['all_sig']
        floor = s['floor_proxy_nonsig_median_abs_nec']
        vals = [a.get(k) for k in EC]
        if any(v is None for v in vals) \
                or a.get('typeI_frac') is None \
                or floor is None or not floor > 0:
            return FAIL, {'fail_kind': 'audit',
                          'error': 'screen block None',
                          'eps': eps}
        worst = float(a['worst'])
        typeI = float(a['typeI_frac'])
        n_non = int(round((1.0 - typeI) * int(a['n'])))
        ratio = worst / float(floor)
        if not all(np.isfinite([worst, typeI, ratio])):
            return FAIL, {'fail_kind': 'audit',
                          'error': 'non-finite screen',
                          'eps': eps}
        score = worst - 1e-2 * (1.0 - typeI) \
            - 1e-2 * n_non \
            - 1e-4 * max(0.0, 3.0 - ratio)
        parts = {
            'fail_kind': None, 'eps': eps,
            'worst': worst,
            'worst_kind': a['worst_kind'],
            'per_ec': {k: float(a[k]) for k in EC},
            'per_ec_r': {k: float(a[k + '_r']) for k in EC},
            'typeI_frac': typeI,
            'n_sig': int(a['n']),
            'n_non_typeI_sig': n_non,
            'floor': float(floor),
            'worst_over_floor': float(ratio),
            'sampled_nec_min': float(a['sampled_nec_min']),
            'sec_slice': sec_slice(m)}
        return float(score), parts
    except Exception as e:
        return FAIL, {'fail_kind': 'audit',
                      'error': f'{type(e).__name__}: {e}',
                      'eps': eps}


def quote_record(z):
    """E-789-4's deciding quote: the screen (for
    the SEC-at-7.0 slice; 1 screen) + full_audit
    at gate scope (4 audits, 2 refined evals).
    Returns the quote record dict."""
    z = np.asarray(z, dtype=DTYPE)
    y = z[:30]
    w = float(z[30])
    eps = eps_of_w(w)
    t0 = time.time()
    score, sparts = screen_eval(z)
    b = build(y)
    audit = A.full_audit(RotShim(b, eps), GATE)
    per_h = {}
    bad = 0
    tier = None
    for hk in HK:
        s = audit['by_h'][hk]['summary']
        a = s['all_sig']
        leg = audit['legality'][hk]
        n_non = int(round((1.0 - float(a['typeI_frac']))
                          * int(a['n'])))
        bad += n_non
        wv = float(a['worst'])
        tier = wv if tier is None else min(tier, wv)
        per_h[hk] = {
            'all_sig': {
                'worst': wv, 'worst_kind': a['worst_kind'],
                'per_ec': {k: float(a[k]) for k in EC},
                'per_ec_r': {k: float(a[k + '_r'])
                             for k in EC},
                'typeI_frac': float(a['typeI_frac']),
                'n_sig': int(a['n']),
                'n_non_typeI_sig': n_non,
                'sampled_nec_min':
                    float(a['sampled_nec_min'])},
            'floor': float(
                s['floor_proxy_nonsig_median_abs_nec']),
            'second_path': {
                k: audit['by_h'][hk]['second_path'].get(k)
                for k in EC + ('worst', 'n_sig',
                               'typeI_frac_sig',
                               'sampled_nec_min_sig')},
            'legality': {k: leg[k] for k in
                         ('pass', 'worst', 'worst_kind',
                          'worst_r', 'floor',
                          'worst_over_floor',
                          'core_sampled_nec_min',
                          'typeI_frac')}}
    rec = {
        'z': [float(v) for v in z],
        'y': [float(v) for v in y],
        'w': w, 'eps': eps, 'beta': float(GATE),
        'tier_M': float(tier), 'bad': int(bad),
        'pareto': [float(tier), int(bad)],
        'defended': bool(audit['legal_full_common_bars']),
        'legal_full_common_bars':
            bool(audit['legal_full_common_bars']),
        'second_path_sign_agreement':
            bool(audit['second_path_sign_agreement']),
        'legality_legal': bool(audit['legality']['legal']),
        'per_h': per_h,
        'screen': {'score': score, **sparts},
        'sec_slice': sparts.get('sec_slice'),
        'spend': {'audits': 4, 'screens': 1, 'refined': 2},
        'wall_s': time.time() - t0}
    return rec


def signature_of(rec):
    """E-789-7's round signature: the plain-JSON
    reduction of a deciding quote, compared ONLY
    as a canonical JSON serialisation (the
    entry-1756 standing fix, 744's form)."""
    per_h = {}
    for hk in HK:
        a = rec['per_h'][hk]['all_sig']
        per_h[hk] = {
            'typeI_frac': float(a['typeI_frac']),
            'n_non_typeI_sig': int(a['n_non_typeI_sig']),
            'per_ec': {k: float(a['per_ec'][k]) for k in EC},
            'worst_over_floor': float(
                rec['per_h'][hk]['legality']
                ['worst_over_floor'])}
    return {'tier_M': float(rec['tier_M']),
            'bad': int(rec['bad']),
            'eps': float(rec['eps']),
            'per_h': per_h}


def canonical(sig):
    return json.dumps(sig, sort_keys=True)


def signatures_equal(sig_a, sig_b):
    return canonical(sig_a) == canonical(sig_b)
