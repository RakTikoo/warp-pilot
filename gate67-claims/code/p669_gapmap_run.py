"""p669_gapmap_run.py -- Phase 669
SS3 driver: the fresh gap map on the
candidate, from the banked SS2 record.
-> results/p669_gapmap.json"""
import json
import sys
import time

import numpy as np

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase664/work')
sys.path.insert(0, f'{WP}/phase669/work')
import p664_common as C  # noqa: E402
from p669_common import bank, build_subject  # noqa: E402
import p669_gapmap as GM  # noqa: E402

t0 = time.time()
builder, cand = build_subject()
scope = json.load(open(f'{WP}/phase669/results/'
                       'p669_gatescope.json'))
aud668 = json.load(open(f'{WP}/phase668/results/'
                        'p668_audit_idx98.json'))
dec_pt = np.asarray(
    aud668['by_h']['h0.0375']['summary']['all_sig']
    ['dec_pt'], dtype=float)
dec_dir = (dec_pt / np.linalg.norm(dec_pt)).tolist()
ec1 = json.load(open(f'{WP}/phase669/results/'
                     'p669_ec1.json'))
dense_worst_pt = ec1['dense']['worst_point']

starts = GM.band_argmin_starts(scope)
starts += GM.added_seeds(scope, dec_dir,
                         dense_worst_pt)
print(f'[p669-gapmap] {len(starts)} starts '
      f'(cap 64)', flush=True)
assert len(starts) <= 64
thr = float(scope['by_h']['h0.0375']['summary']['thr'])
gm = GM.run_gapmap(builder, C.BETA, starts, thr=thr)
gm['wall_s'] = time.time() - t0
gm['n_starts'] = len(starts)
bank('p669_gapmap.json', gm)
print(f"[p669-gapmap] map_bottom={gm['map_bottom']} "
      f"wall {gm['wall_s']:.1f} s", flush=True)
