"""p669_sym2_eval.py -- Phase 669
SS5(ii) evaluation by per-point
substitution into the Ricci-stage
expressions (p669_r2_ricci.pkl):
the tetrad contraction and margin
reduction are done numerically
(numpy for the float64 check,
mpmath for the panel), so no
codegen over the ~1e7-node That
forms is needed (I-669-2).

Modes:
  check -- SS5(ii)(a): formulas vs wa
    at the 20 deepest SS2 band x
    channel argmin points (band 5e-9).
  panel -- SS4's mp arm at MP1..MP8:
    50-digit evaluation, margins ONLY
    by p663_mp.margins_mp_repaired.
"""
import json
import pickle
import sys
import time

import numpy as np
import sympy as sp

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase664/work')
sys.path.insert(0, f'{WP}/phase669/work')
sys.path.insert(0, f'{WP}/phase663/work')
sys.path.insert(0, f'{WP}/gate66/work')
import p417_lib as A  # noqa: E402
import p664_common as C  # noqa: E402
import wa_auditor as wa  # noqa: E402
from p669_common import bank, build_subject  # noqa: E402
import p669_formula as F  # noqa: E402

EC = ('nec', 'wec', 'sec', 'dec')
mode = sys.argv[1]
t0 = time.time()

x, y, z, beta_s = sp.symbols('x y z beta')
rs = sp.symbols('r', positive=True)
Af = sp.Function('A')(rs)
Sf = sp.Function('S')(rs)
Bf = sp.Function('B')(rs)

with open(f'{WP}/phase669/results/'
          'p669_r2_ricci.pkl', 'rb') as fh:
    PK = pickle.load(fh)


def _tuples(d):
    out = {}
    for k, v in d.items():
        a_, b_ = (int(t) for t in k.strip('()').split(','))
        out[(a_, b_)] = v
    return out


RIC = _tuples(PK['Ric'])
GM = _tuples(PK['g'])
GINV = _tuples(PK['ginv'])
ALPHA2 = PK['alpha2']
BUP = PK['b_up']


def eval_that(pt, beta_v, jets):
    """jets: 9 sympy numbers (A0,A1,A2,
    S0,S1,S2,B0,B1,B2); pt/beta_v sympy
    numbers. Returns That as a 4x4
    nested list of sympy numbers."""
    X, Y, Z = pt
    R = sp.sqrt(X**2 + Y**2 + Z**2)
    subs = {x: X, y: Y, z: Z, beta_s: beta_v, rs: R,
            Af: jets[0], sp.diff(Af, rs): jets[1],
            sp.diff(Af, rs, 2): jets[2],
            Sf: jets[3], sp.diff(Sf, rs): jets[4],
            sp.diff(Sf, rs, 2): jets[5],
            Bf: jets[6], sp.diff(Bf, rs): jets[7],
            sp.diff(Bf, rs, 2): jets[8]}
    Ric = {k: v.subs(subs) for k, v in RIC.items()}
    gv = {k: v.subs(subs) for k, v in GM.items()}
    giv = {k: v.subs(subs) for k, v in GINV.items()}
    a2 = ALPHA2.subs(subs)
    bup = [v.subs(subs) for v in BUP]
    Rsc = sum(giv[(i, j)] * Ric[(i, j)]
              for i in range(4) for j in range(4))
    Tmn = {(i, j): (Ric[(i, j)]
                    - Rsc * gv[(i, j)] / 2) / (8 * sp.pi)
           for i in range(4) for j in range(4)}
    alpha = sp.sqrt(a2)
    u = [1 / alpha] + [-bup[i] / alpha for i in range(3)]
    sqB = sp.sqrt(jets[6])
    er = [0, X / (R * sqB), Y / (R * sqB),
          Z / (R * sqB)]
    h2 = sp.sqrt(X**2 + Y**2)
    e2 = [0, -Y / h2, X / h2, 0]
    e3 = [0, -Z * X / (R * h2), -Z * Y / (R * h2),
          h2 / R]
    legs = [u, er, e2, e3]
    That = [[0] * 4 for _ in range(4)]
    for a_ in range(4):
        for b_ in range(4):
            s = 0
            for mu in range(4):
                for nu in range(4):
                    s += legs[a_][mu] * legs[b_][nu] \
                        * Tmn[(mu, nu)]
            That[a_][b_] = s
    return That


builder, cand = build_subject()

if mode == 'check':
    gf = builder.metric_factory(C.BETA)
    scope = json.load(open(f'{WP}/phase669/results/'
                           'p669_gatescope.json'))
    cands = []
    for band, chans in scope['by_h']['h0.0375']['bands'].items():
        for ch in EC:
            e = chans[ch]
            cands.append({'band': band, 'channel': ch,
                          'value': e['typeI_min'],
                          'point': e['typeI_argmin_pt']})
    cands.sort(key=lambda d: d['value'])
    cands = cands[:20]
    rows = []
    try:
        part = json.load(open(f'{WP}/phase669/results/'
                              'p669_r2_float64_check_partial.json'))
        rows = part['rows']
        print(f'[sym2eval] resuming with {len(rows)} '
              'banked rows', flush=True)
    except (FileNotFoundError, KeyError):
        pass
    worst = max([max(r['diffs'].values()) for r in rows],
                default=0.0)
    for c in cands[len(rows):]:
        pt = np.asarray(c['point'], dtype=float)
        r = float(np.linalg.norm(pt))
        jets = [sp.Float(v) for v in
                F.profiles_f64(builder, r)]
        That = eval_that(
            [sp.Float(v) for v in pt],
            sp.Float(float(C.BETA)), jets)
        That_np = np.array(
            [[float(That[i][j]) for j in range(4)]
             for i in range(4)])
        mf = wa.margins_from_that(That_np[None, :, :])
        mw = wa.audit(gf, pt[None, :], 0.0375)
        row = {'band': c['band'], 'channel': c['channel'],
               'point': c['point'], 'r': r, 'diffs': {}}
        for ch in EC:
            d = abs(float(mf[ch][0]) - float(mw[ch][0]))
            row['diffs'][ch] = d
            worst = max(worst, d)
        row['typeI_formula'] = bool(mf['typeI'][0])
        row['typeI_wa'] = bool(mw['typeI'][0])
        rows.append(row)
        bank('p669_r2_float64_check_partial.json',
             {'rows': rows, 'complete': False})
        print(f"  [sym2eval] {c['band']}/{c['channel']} "
              f"r={r:.3f} maxdiff "
              f"{max(row['diffs'].values()):.3e}",
              flush=True)
    rec = {'rows': rows, 'worst_abs_diff': worst,
           'band': 5e-9, 'pass': bool(worst <= 5e-9),
           'route': 'ricci-substitution (I-669-2)',
           'wall_s': time.time() - t0}
    bank('p669_r2_float64_check.json', rec)
    print(f'[sym2eval] check worst {worst:.3e} '
          f'pass={rec["pass"]}', flush=True)

elif mode == 'panel':
    import mpmath as mp
    mp.mp.dps = 50
    from p663_mp import margins_mp_repaired
    scope = json.load(open(f'{WP}/phase669/results/'
                           'p669_gatescope.json'))
    gm = json.load(open(f'{WP}/phase669/results/'
                        'p669_gapmap.json'))
    ec1 = json.load(open(f'{WP}/phase669/results/'
                         'p669_ec1.json'))
    aud668 = json.load(open(f'{WP}/phase668/results/'
                            'p668_audit_idx98.json'))
    s37 = scope['by_h']['h0.0375']['summary']['all_sig']
    pts = {}
    pts['MP1_ss2_dec_argmin'] = s37['dec_pt']
    pts['MP2_ss2_sec_argmin'] = s37['sec_pt']
    others = [np.asarray(v, dtype=float)
              for v in pts.values()]

    def distinct(pt, pool, tol=1e-6):
        return all(np.linalg.norm(
            np.asarray(pt, dtype=float) - q) > tol
            for q in pool)

    mp3 = None
    if gm['named_bottoms']:
        cand3 = gm['named_bottoms'][0]['polished_point']
        if distinct(cand3, others):
            mp3 = cand3
    pts['MP3_gapmap_deepest_or_nec'] = (
        mp3 if mp3 is not None else s37['nec_pt'])
    others.append(np.asarray(
        pts['MP3_gapmap_deepest_or_nec'], dtype=float))
    pts['MP4_dense_worst'] = ec1['dense']['worst_point']
    others.append(np.asarray(pts['MP4_dense_worst'],
                             dtype=float))
    pts['MP5_r29_dir162_68'] = (29.0 * A.DIRS162[68]).tolist()
    pts['MP6_r29_plusx'] = [29.0, 0.0, 0.0]
    med_dir = np.asarray(
        scope['by_h']['h0.0375']['floor_anatomy']
        ['median_dir'], dtype=float)
    pts['MP7_r3_floor_dir'] = (3.0 * med_dir).tolist()
    mp8 = None
    try:
        r1 = json.load(open(f'{WP}/phase669/results/'
                            'p669_r1.json'))
        best = None
        for name, o in r1['objectives'].items():
            for e in o['endpoints']:
                if best is None or e['value_h0.0375'] \
                        < best['value_h0.0375']:
                    best = e
        if best is not None and distinct(
                best['polished_point'], others):
            mp8 = best['polished_point']
    except FileNotFoundError:
        pass
    pts['MP8_r1_deepest_or_668dec'] = (
        mp8 if mp8 is not None else
        aud668['by_h']['h0.0375']['summary']['all_sig']
        ['dec_pt'])

    rows = []
    try:
        part = json.load(open(f'{WP}/phase669/results/'
                              'p669_r2_panel_symbolic.json'))
        rows = part['points']
        print(f'[sym2eval] panel resuming with '
              f'{len(rows)} banked points', flush=True)
    except (FileNotFoundError, KeyError):
        pass
    done = {r_['name'] for r_ in rows}
    for name, ptv in pts.items():
        if name in done:
            continue
        pt = np.asarray(ptv, dtype=float)
        r = float(np.linalg.norm(pt))
        prof, dev = F.profiles_mp(builder, r)
        jets = [sp.Float(str(v), 55) for v in prof]
        # inputs as Float(55): a float64
        # value is represented exactly at
        # 55 digits; exact Rational
        # coordinates caused coefficient
        # swell in the substitution
        # (run 1: no point in 16 min).
        That = eval_that(
            [sp.Float(float(v), 55) for v in pt],
            sp.Float(float(C.BETA), 55), jets)
        That_mp = mp.matrix(4, 4)
        for i in range(4):
            for j in range(4):
                That_mp[i, j] = mp.mpf(
                    str(That[i][j].evalf(55)))
        try:
            mm = margins_mp_repaired(That_mp)
            mm_out = {
                'mp_margins': {ch: float(mm[ch])
                               for ch in EC},
                'mp_typeI': bool(mm['typeI']),
                'mp_repair_diag': mm['repair_diag'],
                'mp_raise': None}
        except Exception as exc:  # classifier
            # raise: recorded, never hidden
            mm_out = {
                'mp_margins': None,
                'mp_typeI': None,
                'mp_repair_diag': None,
                'mp_raise': f'{type(exc).__name__}: {exc}'}
            mm = {'dec': float('nan'), 'typeI': False}
        rows.append({
            'name': name, 'point': pt.tolist(), 'r': r,
            **mm_out,
            'profile_extraction_dev': dev})
        bank('p669_r2_panel_symbolic.json',
             {'points': rows,
              'route': 'ricci-substitution (I-669-2)',
              'complete': False})
        print(f'  [sym2eval-panel] {name} r={r:.3f} '
              f"mp dec {float(mm['dec']):+.6e} "
              f"typeI {bool(mm['typeI'])}", flush=True)
    rec = {'points': rows,
           'route': 'ricci-substitution (I-669-2)',
           'complete': True,
           'wall_s': time.time() - t0}
    bank('p669_r2_panel_symbolic.json', rec)
    print(f'[sym2eval] panel banked '
          f'{len(rows)} points', flush=True)
else:
    raise SystemExit(f'unknown mode {mode}')
