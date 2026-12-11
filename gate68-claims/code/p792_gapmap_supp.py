#!/usr/bin/env python3
"""
p792_gapmap_supp.py -- Phase 792 SS3
supplement. The main map's band-argmin
seeding drew the outer band's Type-I
argmin at a NONSIGNIFICANT vacuum point
(r = 28.77, scale 4.8e-10 << thr), so no
polish started at the member's actual
binding anatomy (the all_sig DEC argmin
point, r = 27.104878048780503). This
supplement seeds there, within SS3's
64-start cap (38 + 11 = 49). Same H4
form, same significance rule. The
seeding correction is stated on the
memo's face.
"""
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p792_common import bank, banked, load, subject, BETA, CH  # noqa: E402
import p669_gapmap as GM         # noqa: E402

if banked('p792_gapmap_supp.json'):
    print('[gapmap-supp] already banked', flush=True)
    sys.exit(0)
t0 = time.time()
scope = load('p792_gatescope.json')
cand, y, builder, shim = subject()
s = scope['by_h']['h0.0375']['summary']['all_sig']
bind_pt = np.asarray(s['dec_pt'], dtype=float)
bind_dir = (bind_pt / np.linalg.norm(bind_pt)).tolist()
starts = []
for c in CH:
    starts.append({'kind': 'supp:binding_pt', 'channel': c,
                   'r0': float(np.linalg.norm(bind_pt)),
                   'dir': bind_dir})
for rr, c in ((27.0, 'dec'), (27.0, 'sec'),
              (27.25, 'dec'), (27.25, 'sec'),
              (27.5, 'dec'), (29.0, 'dec')):
    starts.append({'kind': 'supp:binding_dir',
                   'channel': c, 'r0': rr, 'dir': bind_dir})
thr = float(scope['by_h']['h0.0375']['summary']['thr'])
gm = GM.run_gapmap(shim, BETA, starts, thr=thr)
gm['thr'] = thr
gm['n_evals'] = sum(int(r.get('n_evals', 0))
                    for r in gm['starts'])
gm['note'] = ('supplementary seeding at the significant '
              'binding anatomy; see memo')
gm['spend'] = {'audits': 0, 'screens': gm['n_evals'],
               'refined': 2 * len(gm['starts'])}
gm['wall_s'] = time.time() - t0
bank('p792_gapmap_supp.json', gm)
print(f"[gapmap-supp] starts={len(gm['starts'])} "
      f"evals={gm['n_evals']} map_bottom="
      f"{gm['map_bottom']} wall={gm['wall_s']:.1f}s",
      flush=True)
