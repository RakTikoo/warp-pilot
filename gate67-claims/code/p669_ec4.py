"""p669_ec4.py -- Phase 669 EC-669-4:
the gate-scope reader, restricted to
full_audit's control radii with
DIRS26, must reproduce full_audit's
per-h all_sig per-channel minima at
diff 0.0 (registration SS1)."""
import sys
import time

import numpy as np

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase664/work')
sys.path.insert(0, f'{WP}/phase669/work')
import p417_lib as A  # noqa: E402
import p664_common as C  # noqa: E402
from p669_common import bank, build_subject  # noqa: E402
import p669_scope as S  # noqa: E402

EC = ('nec', 'wec', 'sec', 'dec')
t0 = time.time()
builder, cand = build_subject()

# reference: full_audit's summaries
aud = A.full_audit(builder, C.BETA)
ref = {}
for hk, entry in aud['by_h'].items():
    ref[hk] = {k: float(entry['summary']['all_sig'][k])
               for k in EC}
    ref[hk]['worst'] = float(entry['summary']['all_sig']['worst'])

# the phase reader on the control set's
# EXACT point array (A-669-2: the
# instrument's own order, chunk 200)
pts, radp = A.pts_1020_control()
band_of = np.array([
    next(i for i, (nm, a, b) in enumerate(S.BANDS)
         if a - 1e-12 <= r <= b + 1e-12)
    for r in radp])
out, _raw = S.read_points(builder, C.BETA, pts,
                          radp, band_of, 26,
                          chunk=200)
mine = {}
for hk, entry in out['by_h'].items():
    mine[hk] = {k: float(entry['summary']['all_sig'][k])
                for k in EC}
    mine[hk]['worst'] = float(entry['summary']['all_sig']['worst'])

diffs = {}
ok = True
for hk in ref:
    diffs[hk] = {k: abs(mine[hk][k] - ref[hk][k])
                 for k in list(EC) + ['worst']}
    ok = ok and all(v == 0.0 for v in diffs[hk].values())
rec = {'pass': bool(ok), 'diffs': diffs, 'ref': ref,
       'mine': mine,
       'n_radii': int(len(np.unique(radp))),
       'wall_s': time.time() - t0}
bank('p669_ec4.json', rec)
print(f'[p669-ec4] PASS={ok} diffs={diffs} '
      f'wall {rec["wall_s"]:.1f} s', flush=True)
if not ok:
    sys.exit(2)
