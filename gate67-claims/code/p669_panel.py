"""p669_panel.py -- Phase 669 SS4
assembly + SS7(b)/(c) inputs: merges
the f64 reads (wa both h + audit4)
at the eight panel points with the
symbolic mp reads banked by
p669_sym2_eval.py (panel mode), the
A3 concurrence per point, the
repair_diag root classes, and the
sampled-NEC refinement reads."""
import json
import sys
import time

import numpy as np

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase664/work')
sys.path.insert(0, f'{WP}/phase669/work')
import p664_common as C  # noqa: E402
import wa_auditor as wa  # noqa: E402
from p669_common import bank, build_subject, point_read  # noqa: E402

EC = ('nec', 'wec', 'sec', 'dec')
t0 = time.time()
builder, cand = build_subject()
gf = builder.metric_factory(C.BETA)
sym = json.load(open(f'{WP}/phase669/results/'
                     'p669_r2_panel_symbolic.json'))
rows = []
for sp_ in sym['points']:
    pt = np.asarray(sp_['point'], dtype=float)
    pr37 = point_read(gf, pt, 0.0375)
    pr18 = point_read(gf, pt, 0.01875, audit4_h=False)
    f64 = {ch: float(pr37[ch]) for ch in EC}
    a4 = {ch: float(pr37['a4'][ch]) for ch in EC}
    mpm = sp_['mp_margins']
    if mpm is None:
        disc = None
        status = 'classifier_raised'
    else:
        disc = max(abs(mpm[ch] - f64[ch]) for ch in EC)
        sign_ok = all(
            (mpm[ch] == 0.0) or (f64[ch] == 0.0)
            or (np.sign(mpm[ch]) == np.sign(f64[ch]))
            for ch in EC if abs(f64[ch]) > 1e-9)
        if all(abs(mpm[ch]) <= disc for ch in EC) \
                and disc > 0:
            status = 'undecided_at_gate_precision'
        elif sp_['mp_typeI'] and all(
                mpm[ch] >= 0 for ch in EC) and sign_ok:
            status = 'concurs'
        else:
            status = 'discordant'
    That1 = pr37['That'][None, :, :]
    samp = {}
    for nd in (162, 642, 2570):
        samp[f'n{nd}'] = float(
            wa.sampled_nec_min(That1, n_dir=nd)[0])
    rows.append({
        'name': sp_['name'], 'point': sp_['point'],
        'r': sp_['r'],
        'f64_wa_h0.0375': f64,
        'f64_wa_h0.01875': {ch: float(pr18[ch])
                            for ch in EC},
        'f64_a4': a4,
        'f64_typeI': bool(pr37['typeI']),
        'mp_margins': mpm,
        'mp_typeI': sp_['mp_typeI'],
        'mp_repair_diag': sp_['mp_repair_diag'],
        'mp_raise': sp_.get('mp_raise'),
        'profile_extraction_dev':
            sp_['profile_extraction_dev'],
        'pair_discrepancy': disc,
        'concurrence': status,
        'sampled_nec': samp,
        'analytic_nec': f64['nec']})
    print(f"  [panel] {sp_['name']} status {status} "
          f"disc {disc if disc is None else format(disc, '.3e')}",
          flush=True)
rec = {'points': rows,
       'all_concur': all(r_['concurrence'] == 'concurs'
                         for r_ in rows),
       'wall_s': time.time() - t0}
bank('p669_panel.json', rec)
print(f'[panel] all_concur={rec["all_concur"]}',
      flush=True)
