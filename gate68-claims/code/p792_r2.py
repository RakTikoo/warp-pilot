#!/usr/bin/env python3
"""
p792_r2.py -- Phase 792 SS5 (G3) R2
assembly: arms (i) + (iii) records,
stageA verifications, arm (ii)(a) the
float64 agreement check at 20
significant gate-scope points under
the A-669-7 recalibrated band, the
eps = 0 reduction addendum, the
symbolic-vs-factory metric control,
and the panel's formula provenance
(float64 formula vs mp <= 1e-9).
"""
import os
import pickle
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p792_common import (bank, load, subject, BETA, EPS,  # noqa: E402
                         CH)
import wa_auditor as wa          # noqa: E402
import p503_lib as p503          # noqa: E402
from p792_sym_eval import FormulaEval  # noqa: E402

t0 = time.time()
cand, y, builder, shim = subject()
gf = shim.metric_factory(BETA)
gf0 = builder.metric_factory(BETA)
fe = FormulaEval()
rec = {'arm': 'SS5 R2 (all arms)'}

arm_i = load('p792_r2_arm_i.json')
arm_iii = load('p792_r2_arm_iii.json')
rec['arm_i_pass'] = bool(arm_i['pass'])
rec['arm_iii_pass'] = bool(arm_iii['pass'])
with open(os.path.join(os.path.dirname(
        os.path.abspath(__file__)),
        'p792_sym_stages.pkl'), 'rb') as f:
    stages = pickle.load(f)
rec['stageA'] = stages['stageA']
rec['stage_walls_s'] = {
    k: stages.get(k) for k in
    ('stageA_wall_s', 'stageB_wall_s', 'stageC_wall_s')}
rec['stageA_pass'] = bool(
    all(stages['stageA'].values()))

# symbolic metric vs factory metric
rng = np.random.default_rng(792002)
worst_g = 0.0
for _ in range(12):
    pt = rng.uniform(-1, 1, 3)
    pt = pt / np.linalg.norm(pt) * rng.uniform(2.0, 28.0)
    r = float(np.linalg.norm(pt))
    jets = FormulaEval.jets_f64(builder, r)
    args = [pt[0], pt[1], pt[2], BETA, EPS, r, *jets]
    gs = np.array(fe.f_g(*args), dtype=np.float64
                  ).reshape(4, 4)
    gfac = gf(pt.reshape(1, 3))[0]
    worst_g = max(worst_g, float(np.max(np.abs(gs - gfac))))
rec['metric_control_max_abs'] = worst_g
rec['metric_control_pass'] = bool(worst_g < 1e-12)
print(f'[r2] metric control max|dg|={worst_g:.3e}',
      flush=True)

# 20 significant points from the gate scope.
# SELECTION CORRECTION (stated on the
# record): the first run drew from band
# argmins unfiltered and included one
# NONSIGNIFICANT cavity point (scale
# ~1e-14 << thr), at which audit4 returns
# NaN margins on the noise tensor and the
# band test failed on the NaN. The
# registration's set is significant
# points; the draw is now filtered by a
# fresh wa scale read (scale > thr).
scope = load('p792_gatescope.json')
thr_scope = float(
    scope['by_h']['h0.0375']['summary']['thr'])
cands = []
seen = []
for hk in ('h0.0375', 'h0.01875'):
    bands = scope['by_h'][hk]['bands']
    for nm, e in bands.items():
        for c in CH:
            p = e[c].get('typeI_argmin_pt')
            if p is not None and all(
                    np.linalg.norm(np.asarray(p)
                                   - np.asarray(q)) > 1e-9
                    for q in seen):
                seen.append(p)
                cands.append({'band': nm, 'channel': c,
                              'pt': p})
    s = scope['by_h'][hk]['summary']['all_sig']
    for c in CH:
        p = s[c + '_pt']
        if all(np.linalg.norm(np.asarray(p)
                              - np.asarray(q)) > 1e-9
               for q in seen):
            seen.append(p)
            cands.append({'band': 'all_sig', 'channel': c,
                          'pt': p})
pts20 = []
for ent in cands:
    pt = np.asarray(ent['pt'], dtype=np.float64)
    m = wa.audit(gf, pt.reshape(1, 3), 0.0375)
    scale = float(np.max(np.abs(m['That'][0])))
    if scale > thr_scope:
        pts20.append({**ent, 'scale': scale})
    if len(pts20) >= 20:
        break
rec['selection_note'] = (
    'agreement points filtered to '
    'significant points (fresh wa scale '
    '> thr); the first run\'s unfiltered '
    'draw included one nonsignificant '
    'cavity point where audit4 is NaN '
    '(recorded in the run log)')
rec['n_agreement_points'] = len(pts20)


def agreement(eps_val, gfunc, label):
    rows = []
    ok = True
    for ent in pts20:
        pt = np.asarray(ent['pt'], dtype=np.float64)
        r = float(np.linalg.norm(pt))
        jets = FormulaEval.jets_f64(builder, r)
        That = fe.that_f64(pt, BETA, eps_val, jets)
        fm = wa.margins_from_that(That.reshape(1, 4, 4))
        mw = wa.audit(gfunc, pt.reshape(1, 3), 0.0375)
        m4 = p503.audit4(gfunc, pt.reshape(1, 3), 0.0375)
        row = {'band': ent['band'],
               'channel': ent['channel'],
               'pt': ent['pt'], 'channels': {}}
        for c in CH:
            fv, wv, av = (float(fm[c][0]),
                          float(mw[c][0]), float(m4[c][0]))
            band = max(5e-9, 2.0 * abs(wv - av))
            good = bool(abs(fv - wv) <= band
                        and abs(fv - av) <= 5e-9)
            row['channels'][c] = {
                'formula': fv, 'wa': wv, 'audit4': av,
                'band': band, 'pass': good}
            ok = ok and good
        rows.append(row)
    rec[label] = {'points': rows, 'pass': bool(ok)}
    print(f'[r2] {label}: pass={ok}', flush=True)
    return ok


ok_a = agreement(EPS, gf, 'arm_ii_a_eps2em03')
ok_0 = agreement(0.0, gf0, 'arm_ii_eps0_addendum')
rec['arm_ii_pass'] = bool(rec['stageA_pass']
                          and rec['metric_control_pass']
                          and ok_a and ok_0)
panel = load('p792_panel.json')
dmax = max(v['formula_f64_vs_mp_max_abs']
           for v in panel['points'].values())
rec['panel_formula_f64_vs_mp_max'] = dmax
rec['panel_formula_provenance_pass'] = bool(dmax <= 1e-9)
rec['pass'] = bool(rec['arm_i_pass'] and rec['arm_iii_pass']
                   and rec['arm_ii_pass']
                   and rec['panel_formula_provenance_pass'])
rec['spend'] = {'audits': 0, 'screens': 40, 'refined': 20}
rec['wall_s'] = time.time() - t0
bank('p792_r2.json', rec)
print(f"[r2] R2 PASS={rec['pass']} "
      f"wall={rec['wall_s']:.1f}s", flush=True)
sys.exit(0 if rec['pass'] else 2)
