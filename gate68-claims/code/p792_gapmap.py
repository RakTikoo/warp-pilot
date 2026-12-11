#!/usr/bin/env python3
"""
p792_gapmap.py -- Phase 792 SS3: the
fresh gap map on the member (669's
form via p669_gapmap; starts = band x
channel Type-I argmins + 656's added
seeds at this member's anatomy).
"""
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p792_common import bank, banked, load, subject, BETA  # noqa: E402
import p669_gapmap as GM         # noqa: E402

if banked('p792_gapmap.json'):
    print('[p792-gapmap] already banked', flush=True)
    sys.exit(0)
t0 = time.time()
scope = load('p792_gatescope.json')
dense = load('p792_dense.json')
cand, y, builder, shim = subject()

starts = GM.band_argmin_starts(scope)
outer_dec_pt = np.asarray(
    scope['by_h']['h0.0375']['bands']['outer']['dec']
    ['typeI_argmin_pt'], dtype=float)
dec_dir = (outer_dec_pt
           / np.linalg.norm(outer_dec_pt)).tolist()
starts += GM.added_seeds(scope, dec_dir,
                         dense['worst_point'])
assert len(starts) <= 64, len(starts)
thr = float(scope['by_h']['h0.0375']['summary']['thr'])
gm = GM.run_gapmap(shim, BETA, starts, thr=thr)
gm['thr'] = thr
gm['n_evals'] = sum(int(r.get('n_evals', 0)) for r in gm['starts'])
gm['spend'] = {'audits': 0, 'screens': gm['n_evals'],
               'refined': 2 * len(gm['starts'])}
gm['wall_s'] = time.time() - t0
bank('p792_gapmap.json', gm)
print(f"[p792-gapmap] starts={len(gm['starts'])} "
      f"evals={gm['n_evals']} map_bottom="
      f"{gm['map_bottom']} wall={gm['wall_s']:.1f}s",
      flush=True)
