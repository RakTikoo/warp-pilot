#!/usr/bin/env python3
"""
p792_ec_reader.py -- EC-792-2: the
gate-scope reader (p669_scope.
read_points), fed the control set's
EXACT point array in the instrument's
own order at chunk 200 (A-669-2),
reproduces full_audit's per-h all_sig
per-channel minima at diff 0.0.
"""
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p792_common import bank, subject, BETA, CH  # noqa: E402
import p417_lib as A             # noqa: E402
import p669_scope as S           # noqa: E402

t0 = time.time()
cand, y, builder, shim = subject()
audit = A.full_audit(shim, np.float64(BETA))
pts, radp = A.pts_1020_control()
band_of = np.zeros(len(pts), dtype=int)
rp, _raw = S.read_points(shim, BETA, pts, radp, band_of, 26,
                         hs=(0.0375, 0.01875), chunk=200)
del _raw
checks = {}
ok = True
for h in (0.0375, 0.01875):
    hk = f'h{h}'
    want = audit['by_h'][hk]['summary']['all_sig']
    got = rp['by_h'][hk]['summary']['all_sig']
    for k in CH + ('worst', 'typeI_frac'):
        dd = abs(float(got[k]) - float(want[k]))
        checks[f'{hk}.{k}'] = {'got': float(got[k]),
                               'want': float(want[k]),
                               'diff': float(dd),
                               'pass': bool(dd == 0.0)}
        ok = ok and dd == 0.0
rec = {'control': 'EC-792-2', 'pass': bool(ok),
       'checks': checks,
       'spend': {'audits': 8, 'screens': 0, 'refined': 0},
       'wall_s': time.time() - t0}
bank('p792_ec_reader.json', rec)
print(f"[ec-reader] EC-792-2 PASS={ok} "
      f"wall={rec['wall_s']:.1f}s", flush=True)
sys.exit(0 if ok else 2)
