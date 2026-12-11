#!/usr/bin/env python3
"""
p793_panel.py -- Phase 793 Step 3 (i):
re-run the panel mp classification at
MP1/MP2/MP4 ONLY, under the REPAIRED
classifier (phase793/work/p663_mp.py,
pre-registered in sys.modules). The
per-point computation is p792_panel2's,
verbatim in form; the fresh float64
reads are checked against the banked
792 records at diff 0.0. The merged
panel (MP3/MP5..MP8 carried over
verbatim from p792_panel.json -- MP3's
banked mp record is equally the
repaired classifier's output, per
Step 2(c)(ii)) is banked as
phase793/results/p793_panel.json.
792's banked panel is NOT modified.
"""
import json
import os
import sys
import time
import traceback

import numpy as np
from mpmath import mp, mpf, matrix as mpmatrix

WP = '/home/hatch/workspace/warp-pilot'
HERE = os.path.dirname(os.path.abspath(__file__))
RES793 = os.path.join(WP, 'phase793', 'results')
RES792 = os.path.join(WP, 'phase792', 'results')
sys.path.insert(0, HERE)
sys.path.insert(0, f'{WP}/phase792/work')
sys.path.insert(0, f'{WP}/gate66/work')

import importlib.util as _ilu  # noqa: E402
_spec = _ilu.spec_from_file_location(
    'p663_mp', f'{WP}/phase793/work/p663_mp.py')
RM = _ilu.module_from_spec(_spec)
sys.modules['p663_mp'] = RM
_spec.loader.exec_module(RM)

from p792_common import (point_read, subject,  # noqa: E402
                         BETA, EPS, CH)
from p792_panel import root_classes  # noqa: E402
from p792_sym_eval import FormulaEval  # noqa: E402
import wa_auditor as wa  # noqa: E402
import g66_mp as GM  # noqa: E402

mp.dps = 50
RERUN = ('MP1', 'MP2', 'MP4')


def bank793(name, obj):
    path = os.path.join(RES793, name)
    tmp = path + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(obj, f, indent=1)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)
    return path


def projector_diagnostic(That_mp):
    """p792_panel2's evidence record,
    verbatim (expected unused: kept so a
    flag, if one survived, is evidenced
    in the same form)."""
    Mm = mpmatrix(4, 4)
    for i in range(4):
        for j in range(4):
            Mm[i, j] = (-That_mp[i][j] if i == 0
                        else That_mp[i][j])
    roots = GM._charpoly_roots(Mm)
    re_parts = sorted(mp.re(z) for z in roots)
    out = []
    for lam in re_parts:
        outside = [v for v in re_parts if v != lam]
        if len(outside) != 3:
            out.append({'root': str(lam),
                        'note': 'repeated root'})
            continue
        P = RM._riesz_projector(Mm, lam, outside)
        piv = RM._pivot_columns(P, RM.PROJ_TOL)
        cols = []
        for c in range(4):
            v = [P[i, c] for i in range(4)]
            nrm2 = sum(t * t for t in v)
            e2 = RM._eta2(v)
            cols.append({'col': c,
                         'norm': str(mp.sqrt(nrm2)),
                         'eta2_raw': str(e2),
                         'eta2_normalised': str(
                             e2 / nrm2 if nrm2 > 0
                             else None)})
        out.append({'root': str(lam), 'pivots': piv,
                    'pivot_eta2_raw': (
                        cols[piv[0]]['eta2_raw']
                        if piv else None),
                    'columns': cols})
    return out


def main():
    t0 = time.time()
    with open(os.path.join(RES792, 'p792_panel.json')) \
            as f:
        banked_panel = json.load(f)
    cand, y, builder, shim = subject()
    gf = shim.metric_factory(BETA)
    fe = FormulaEval()
    recs = dict(banked_panel['points'])
    n_mp = 0
    f64_check = {}
    for name in RERUN:
        old = banked_panel['points'][name]
        why = old['why']
        pt = np.asarray(old['pt'], dtype=np.float64)
        r = float(np.linalg.norm(pt))
        pr = point_read(gf, pt)
        # float64 reproduction check vs banked
        d64 = 0.0
        for hk in ('h0.0375', 'h0.01875', 'audit4'):
            for c in CH:
                d64 = max(d64, abs(
                    float(pr[hk][c])
                    - float(old['float64'][hk][c])))
        f64_check[name] = d64
        jets64 = FormulaEval.jets_f64(builder, r)
        That64 = fe.that_f64(pt, BETA, EPS, jets64)
        fm = wa.margins_from_that(That64.reshape(1, 4, 4))
        formula64 = {c: float(fm[c][0]) for c in CH}
        jets, ctrl = FormulaEval.jets_mp(builder, r)
        That_mp = fe.that_mp(pt, BETA, EPS, jets)
        n_mp += 1
        raised = None
        try:
            mr = RM.margins_mp_repaired(mpmatrix(That_mp))
        except Exception:
            raised = traceback.format_exc(limit=3)
            mr = {'typeI': None, 'raised': raised}
        dmax = max(abs(float(That_mp[i][j])
                       - float(That64[i, j]))
                   for i in range(4) for j in range(4))
        m = wa.audit(gf, pt.reshape(1, 3), 0.0375)
        That_wa = m['That'][0]
        ana = float(m['nec'][0])
        samp = {f'n{n}': float(wa.sampled_nec_min(
            That_wa, n_dir=n)[0])
            for n in (162, 642, 2570)}
        wa37 = pr['h0.0375']
        diag = None
        if mr.get('typeI') is not True and raised is None:
            diag = projector_diagnostic(That_mp)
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
            'mp': {k: (str(v) if not isinstance(
                v, (bool, str)) else v)
                for k, v in mr.items()
                if k not in ('repair_diag', 'raised')},
            'mp_raised': raised,
            'mp_repair_diag': mr.get('repair_diag'),
            'root_classes': (root_classes(mr['repair_diag'])
                             if mr.get('repair_diag') else []),
            'projector_diagnostic': diag,
            'extraction_control_dev': ctrl,
            'formula_f64_vs_mp_max_abs': dmax,
            'mp_minus_f64': diffs,
            'discrepancy_scale': disc,
            'undecided_at_gate_precision': undecided,
            'concurs': concurs,
            'sampled_nec_refinement': {
                'sampled': samp, 'analytic_nec': ana}}
        print(f'[p793panel] {name} ({why}) r={r:.4f} '
              f"mp_typeI={mr.get('typeI')} "
              f"reason={mr.get('reason')} "
              f"raised={'Y' if raised else 'N'} "
              f'concurs={concurs} '
              f'f64_repro_diff={d64:.3e} '
              f'f64_vs_mp={dmax:.3e}', flush=True)
    deciding = [n for n, v in recs.items()
                if not v['undecided_at_gate_precision']]
    rec = {'points': recs,
           'driver': 'p793_panel.py (Step 3 re-run '
                     'of MP1/MP2/MP4 under the '
                     'repaired classifier, merged '
                     'over p792_panel.json)',
           'classifier': RM.__file__,
           'rerun_points': list(RERUN),
           'float64_reproduction_max_diff': f64_check,
           'all_deciding_concur': bool(
               deciding and all(recs[n]['concurs']
                                for n in deciding)),
           'deciding_points': deciding,
           'undecided_points': [n for n, v in recs.items()
                                if v[
                                    'undecided_at_gate_precision'
                                ]],
           'spend': {'audits': 0, 'screens': 0,
                     'refined': n_mp + len(RERUN)},
           'wall_s': time.time() - t0}
    bank793('p793_panel.json', rec)
    print(f"[p793panel] all_deciding_concur="
          f"{rec['all_deciding_concur']} "
          f"wall={rec['wall_s']:.1f}s", flush=True)


if __name__ == '__main__':
    main()
