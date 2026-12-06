#!/usr/bin/env python3
# PHASE 669 DERIVATION: byte-derived copy of phase663/work/p663_ec4.py for EC-669-2; only RES and the output filename repointed to phase669 (the original writes into phase663/results, which is read-only for this phase).
"""
p663_ec4.py -- EC-663-4
(faithfulness, registration SS4):
in an unpatched process,
confirm_gate67(seed_x126,
extended=False, repaired=False,
with_mp=False) must reproduce
p619_lib.confirm_gate(seed_x126,
with_mp=False) at diff 0.0 over the
full record (recursive field-by-
field; every field compared, the
count reported). If any field
differs, the copy is not believed
and the dry run does not proceed.
"""
import json
import math
import os
import sys
import time

WP = '/home/hatch/workspace/warp-pilot'
HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('phase663/work', 'phase619/work', 'phase606/work',
          'gate66/work', 'phase656/work'):
    sys.path.insert(0, f'{WP}/{d}')

import p606_lib as P  # noqa: E402
import p619_lib as C  # noqa: E402
import p663_lib as L  # noqa: E402

RES = f'{WP}/phase669/results'

n_cmp = 0
diffs = []


def cmp(a, b, path):
    global n_cmp
    if isinstance(a, dict) and isinstance(b, dict):
        if set(a) != set(b):
            diffs.append({'path': path, 'kind': 'keyset',
                          'only_mine': sorted(set(b) - set(a)),
                          'only_orig': sorted(set(a) - set(b))})
            return
        for k in a:
            cmp(a[k], b[k], f'{path}.{k}')
    elif isinstance(a, (list, tuple)) \
            and isinstance(b, (list, tuple)):
        if len(a) != len(b):
            diffs.append({'path': path, 'kind': 'length',
                          'orig': len(a), 'mine': len(b)})
            return
        for i, (x, y) in enumerate(zip(a, b)):
            cmp(x, y, f'{path}[{i}]')
    elif isinstance(a, float) or isinstance(b, float):
        n_cmp += 1
        fa, fb = float(a), float(b)
        if math.isnan(fa) and math.isnan(fb):
            return
        if fa != fb:
            diffs.append({'path': path, 'kind': 'float',
                          'orig': fa, 'mine': fb,
                          'diff': abs(fa - fb)})
    else:
        n_cmp += 1
        if a != b:
            diffs.append({'path': path, 'kind': 'value',
                          'orig': repr(a), 'mine': repr(b)})


seed = P.seed_x126()
t0 = time.time()
orig = C.confirm_gate(seed, with_mp=False)
t1 = time.time()
print(f'[ec4] original confirm_gate done '
      f'({t1 - t0:.1f}s)', flush=True)
mine = L.confirm_gate67(seed, extended=False,
                        repaired=False, with_mp=False)
t2 = time.time()
print(f'[ec4] confirm_gate67 done ({t2 - t1:.1f}s)',
      flush=True)
cmp(orig, mine, 'record')
rec = {'control': 'EC-663-4',
       'pass': bool(not diffs),
       'fields_compared': n_cmp,
       'n_diffs': len(diffs),
       'diffs': diffs[:50],
       'wall_s_orig': t1 - t0,
       'wall_s_copy': t2 - t1}
with open(os.path.join(RES, 'p669_ec663-4.json'), 'w') as f:
    json.dump(rec, f, indent=1)
print(f"[ec4] EC-663-4 PASS={rec['pass']} "
      f"fields={n_cmp} diffs={len(diffs)}", flush=True)
sys.exit(0 if rec['pass'] else 2)
