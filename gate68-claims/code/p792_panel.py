#!/usr/bin/env python3
"""
p792_panel.py -- Phase 792 SS4: the
8-point mp panel at gate precision
(dps = 50), margins only by the
repaired classifier; mp That from the
SS5(ii) symbolic formulas via the
factored Ricci-stage route (A-669-6).
Concurrence in 663's A3 form.
"""
import os
import sys
import time

import numpy as np
from mpmath import mp, mpf, matrix as mpmatrix

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p792_common import (bank, banked, load, point_read,  # noqa: E402
                         subject, BETA, EPS, CH)
import wa_auditor as wa          # noqa: E402
import p417_lib as A             # noqa: E402
import p663_mp as RM             # noqa: E402
from p792_sym_eval import FormulaEval  # noqa: E402

mp.dps = 50


def root_classes(diag):
    out = []
    for cl in diag.get('clusters', []):
        if 'per_root' in cl:
            out += [e['class'] for e in cl['per_root']]
        elif 'eta2' in cl:
            out.append(RM._classify_eta2(mpf(cl['eta2'])))
    return out


def assemble_points():
    scope = load('p792_gatescope.json')
    dense = load('p792_dense.json')
    gm = load('p792_gapmap.json')
    r1 = load('p792_r1.json')
    s37 = scope['by_h']['h0.0375']['summary']['all_sig']
    fa = scope['by_h']['h0.0375']['floor_anatomy']
    pts = {}
    pts['MP1'] = ('SS2 DEC Type-I argmin', s37['dec_pt'])
    pts['MP2'] = ('SS2 SEC Type-I argmin', s37['sec_pt'])
    outer_dec = scope['by_h']['h0.0375']['bands']['outer'][
        'dec']['typeI_argmin_pt']
    cand3 = (gm['named_bottoms'][0]['polished_point']
             if gm['named_bottoms'] else None)
    supp = load('p792_gapmap_supp.json')
    if supp['named_bottoms']:
        sp_pt = supp['named_bottoms'][0]['polished_point']
        sp_val = supp['named_bottoms'][0]['value_min_h']
        gm_val = (gm['named_bottoms'][0]['value_min_h']
                  if gm['named_bottoms'] else None)
        if gm_val is None or sp_val < gm_val:
            cand3 = sp_pt
    nec_pt = s37['nec_pt']
    if cand3 is not None and all(
            np.linalg.norm(np.asarray(cand3) - np.asarray(p))
            > 1e-9 for p in (pts['MP1'][1], pts['MP2'][1])):
        pts['MP3'] = ('SS3 deepest polished point', cand3)
    else:
        pts['MP3'] = ('SS2 NEC argmin (MP3 fallback)',
                      nec_pt)
    pts['MP4'] = ('SS2 dense worst point',
                  dense['worst_point'])
    d68 = A.DIRS162[68]
    pts['MP5'] = ('shell r=29 x DIRS162[68]',
                  [float(29.0 * v) for v in d68])
    pts['MP6'] = ('shell r=29 on +x', [29.0, 0.0, 0.0])
    fdir = np.asarray(fa['median_dir'], dtype=float)
    pts['MP7'] = ('inner shell r=3 at floor-argmin dir',
                  [float(3.0 * v) for v in fdir])
    deep = r1['deepest_endpoint']
    cand8 = deep['pt'] if deep else None
    used = [v[1] for v in pts.values()]
    if cand8 is not None and all(
            np.linalg.norm(np.asarray(cand8) - np.asarray(p))
            > 1e-9 for p in used):
        pts['MP8'] = ("SS6 deepest confirmed endpoint",
                      cand8)
    else:
        pts['MP8'] = ('SS2 outer-band DEC argmin '
                      '(MP8 fallback)', outer_dec)
    return pts


def main():
    if banked('p792_panel.json'):
        print('[panel] already banked', flush=True)
        return
    t0 = time.time()
    cand, y, builder, shim = subject()
    gf = shim.metric_factory(BETA)
    fe = FormulaEval()
    pts = assemble_points()
    recs = {}
    n_mp = 0
    for name, (why, pt) in pts.items():
        pt = np.asarray(pt, dtype=np.float64)
        r = float(np.linalg.norm(pt))
        pr = point_read(gf, pt)
        jets64 = FormulaEval.jets_f64(builder, r)
        That64 = fe.that_f64(pt, BETA, EPS, jets64)
        fm = wa.margins_from_that(That64.reshape(1, 4, 4))
        formula64 = {c: float(fm[c][0]) for c in CH}
        jets, ctrl = FormulaEval.jets_mp(builder, r)
        That_mp = fe.that_mp(pt, BETA, EPS, jets)
        mr = RM.margins_mp_repaired(mpmatrix(That_mp))
        n_mp += 1
        # f64 formula That vs mp That (same algebra)
        dmax = max(abs(float(That_mp[i][j])
                       - float(That64[i, j]))
                   for i in range(4) for j in range(4))
        # sampled NEC refinement (R3(c) record)
        m = wa.audit(gf, pt.reshape(1, 3), 0.0375)
        That_wa = m['That'][0]
        ana = float(m['nec'][0])
        samp = {f'n{n}': float(wa.sampled_nec_min(
            That_wa, n_dir=n)[0]) for n in (162, 642, 2570)}
        # concurrence (A3 form)
        wa37 = pr['h0.0375']
        mp_m = {c: float(mr[c]) for c in CH} \
            if mr.get('typeI') else {}
        diffs = {c: (abs(mp_m[c] - wa37[c])
                     if c in mp_m else None) for c in CH}
        disc = max((d for d in diffs.values()
                    if d is not None), default=None)
        undecided = bool(
            disc is not None and mp_m
            and all(abs(mp_m[c]) <= disc
                    and abs(wa37[c]) <= disc for c in CH))
        concurs = bool(
            mr.get('typeI') is True and mp_m
            and all(mp_m[c] >= 0.0 for c in CH)
            and all((mp_m[c] < 0.0) == (wa37[c] < 0.0)
                    for c in CH if abs(wa37[c]) > 1e-9))
        recs[name] = {
            'why': why, 'pt': [float(v) for v in pt],
            'r': r, 'float64': pr,
            'formula_float64_margins': formula64,
            'mp': {k: (str(v) if not isinstance(v, (bool, str))
                       else v) for k, v in mr.items()
                   if k != 'repair_diag'},
            'mp_repair_diag': mr.get('repair_diag'),
            'root_classes': (root_classes(mr['repair_diag'])
                             if mr.get('repair_diag') else []),
            'extraction_control_dev': ctrl,
            'formula_f64_vs_mp_max_abs': dmax,
            'mp_minus_f64': diffs,
            'discrepancy_scale': disc,
            'undecided_at_gate_precision': undecided,
            'concurs': concurs,
            'sampled_nec_refinement': {
                'sampled': samp, 'analytic_nec': ana}}
        print(f'[panel] {name} ({why}) r={r:.4f} '
              f"mp_typeI={mr.get('typeI')} concurs="
              f'{concurs} undecided={undecided} '
              f'f64_vs_mp={dmax:.3e}', flush=True)
    deciding = [n for n, v in recs.items()
                if not v['undecided_at_gate_precision']]
    rec = {'points': recs,
           'all_deciding_concur': bool(
               deciding and all(recs[n]['concurs']
                                for n in deciding)),
           'deciding_points': deciding,
           'undecided_points': [n for n, v in recs.items()
                                if v[
                                    'undecided_at_gate_precision'
                                ]],
           'spend': {'audits': 0, 'screens': 0,
                     'refined': n_mp + len(recs)},
           'wall_s': time.time() - t0}
    bank('p792_panel.json', rec)
    print(f"[panel] all_deciding_concur="
          f"{rec['all_deciding_concur']} "
          f"wall={rec['wall_s']:.1f}s", flush=True)


if __name__ == '__main__':
    main()
