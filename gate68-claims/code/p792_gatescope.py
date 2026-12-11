#!/usr/bin/env python3
"""
p792_gatescope.py -- Phase 792 SS2 (G1)
driver + EC-792-4 dry run.
Usage: p792_gatescope.py [gate|dryrun]
gate:   the deciding gate-scope read on
        the member -> p792_gatescope.json
dryrun: SS2 + reduced SS3 (<= 8 starts)
        on the same y at eps = 5e-3
        (non-deciding) -> p792_dryrun.json
"""
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p792_common import bank, banked, subject, BETA  # noqa: E402
import p417_lib as A             # noqa: E402
import p669_scope as S           # noqa: E402
import p669_gapmap as GM         # noqa: E402

mode = sys.argv[1] if len(sys.argv) > 1 else 'gate'
t0 = time.time()
if mode == 'dryrun':
    if banked('p792_dryrun.json'):
        print('[p792-scope] dry run already banked', flush=True)
        sys.exit(0)
    cand, y, builder, shim = subject(eps=5e-3)
    subject_name = 'same y at eps=5e-3 (non-deciding)'
else:
    cand, y, builder, shim = subject()
    subject_name = 'carried member eps=2e-3 (deciding)'

radii, band_of = S.gate_radii()
print(f'[p792-scope] {mode}: {len(radii)} radii x '
      f'{len(A.DIRS162)} dirs = '
      f'{len(radii) * len(A.DIRS162)} points per h',
      flush=True)
out, _raw = S.read_scope(shim, BETA, radii, A.DIRS162,
                         band_of)
del _raw
worst = {}
for hk, entry in out['by_h'].items():
    s = entry['summary']['all_sig']
    worst[hk] = min(float(s[k]) for k in
                    ('nec', 'wec', 'sec', 'dec'))
    print(f"  [{hk}] all_sig worst "
          f"{worst[hk]:+.17e} typeI_frac "
          f"{s['typeI_frac']} floor "
          f"{entry['summary']['floor_proxy_nonsig_median_abs_nec']}",
          flush=True)
out['gate_scope_worst_f64'] = float(min(worst.values()))
out['subject'] = subject_name
out['wall_s'] = time.time() - t0

if mode == 'dryrun':
    starts = GM.band_argmin_starts(out)[:8]
    thr = float(out['by_h']['h0.0375']['summary']['thr'])
    gm = GM.run_gapmap(shim, BETA, starts, thr=thr)
    n_evals = sum(int(r.get('n_evals', 0)) for r in gm['starts'])
    rec = {'subject': subject_name, 'scope': out,
           'gapmap_reduced': gm,
           'schema_present': bool(
               out['legality'] and gm['starts']),
           'spend': {'audits': 8, 'screens': n_evals,
                     'refined': 2 * len(gm['starts'])},
           'wall_s': time.time() - t0}
    bank('p792_dryrun.json', rec)
    print(f'[p792-scope] dry run banked; '
          f"legal={out['legal_full_common_bars']} "
          f"map_bottom={gm['map_bottom']}", flush=True)
else:
    out['spend'] = {'audits': 4, 'screens': 0, 'refined': 0}
    bank('p792_gatescope.json', out)
    print(f'[p792-scope] gate read banked; '
          f"legal_full_common_bars="
          f"{out['legal_full_common_bars']} "
          f"worst={out['gate_scope_worst_f64']:+.17e} "
          f'wall {out["wall_s"]:.1f} s', flush=True)
