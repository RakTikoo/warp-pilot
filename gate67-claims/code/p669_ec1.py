"""p669_ec1.py -- Phase 669 EC-669-1:
candidate identity + reproduction
(registration SS1). Stamps the 48 h
fence at launch. Compares against
668's banked deciding records at
diff 0.0."""
import hashlib
import json
import sys
import time

import numpy as np

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase664/work')
sys.path.insert(0, f'{WP}/phase669/work')
import p417_lib as A  # noqa: E402
import p664_common as C  # noqa: E402
import p664_dense as D  # noqa: E402
from p669_common import bank, js  # noqa: E402

RES = f'{WP}/phase669/results'
DATA = f'{WP}/phase669/data'
SRC_SHA = ('77fe178fff435332dbe81d1b7f528214b8'
           'cf62e4b7253cb2ac5edebe6bcbc117')

t_start = time.time()
with open(f'{RES}/p669_wall_start.txt', 'w') as f:
    f.write(f'{t_start:.2f}\n')
print(f'[p669-ec1] fence start {t_start:.2f}', flush=True)

raw = open(f'{DATA}/p668_defended_candidate.json', 'rb').read()
sha = hashlib.sha256(raw).hexdigest()
cand = json.loads(raw)
print(f'[p669-ec1] sha256 {sha} match={sha == SRC_SHA}',
      flush=True)
assert sha == SRC_SHA, 'subject byte copy mismatch'

y = np.asarray(cand['y'], dtype=np.float64)
builder = C.build(y, 1.0)
win = tuple(cand['win'])
set_worst = float(cand['set_worst'])

# (a) the dense gate (668's form)
t0 = time.time()
dense = D.dense_read(builder, C.BETA, set_worst, win=win)
tier_m = min(set_worst, float(dense['dense_worst']))
ec = {'sha256': sha, 'sha_match': True,
      'dense': {'dense_worst': float(dense['dense_worst']),
                'stored': float(cand['dense_worst']),
                'diff': abs(float(dense['dense_worst'])
                            - float(cand['dense_worst'])),
                'classification': dense['classification'],
                'stored_classification':
                    cand['dense_classification'],
                'tier_M': float(tier_m),
                'tier_M_stored': float(cand['tier_M_exact']),
                'diff_tier_M': abs(float(tier_m)
                                   - float(cand['tier_M_exact'])),
                'worst_point': dense['worst_point'],
                'worst_ec': dense['worst_ec'],
                'wall_s': time.time() - t0}}
print(f"[p669-ec1] dense_worst {dense['dense_worst']:+.17e} "
      f"diff {ec['dense']['diff']} class "
      f"{dense['classification']}", flush=True)

# (b) the full audit (668's deciding read)
t0 = time.time()
audit = A.full_audit(builder, C.BETA)
bank('p669_ec1_audit.json', audit)
block = C.legality_block(audit)
stored_anat = json.load(open(
    f'{WP}/phase668/results/p668_anatomy_idx98.json'))

diffs = []
n_cmp = 0


def cmp(a, b, path):
    global n_cmp
    if isinstance(a, dict) and isinstance(b, dict):
        for k in a:
            if k not in b:
                diffs.append({'path': f'{path}.{k}',
                              'kind': 'missing_in_stored'})
            else:
                cmp(a[k], b[k], f'{path}.{k}')
    elif isinstance(a, float) or isinstance(b, float):
        n_cmp += 1
        if float(a) != float(b):
            diffs.append({'path': path, 'mine': float(a),
                          'stored': float(b)})
    else:
        n_cmp += 1
        if a != b:
            diffs.append({'path': path, 'mine': a,
                          'stored': b})


cmp(block, stored_anat, 'legality_block')
ec['audit'] = {
    'legal_full_common_bars':
        bool(audit['legal_full_common_bars']),
    'stored_legal_full_common_bars':
        bool(stored_anat['legal_full_common_bars']),
    'ratio_per_h': block['ratio_per_h'],
    'ratio_stored': stored_anat['ratio_per_h'],
    'n_fields_compared': n_cmp,
    'diffs': diffs,
    'wall_s': time.time() - t0}
print(f"[p669-ec1] audit legal="
      f"{audit['legal_full_common_bars']} ratios "
      f"{block['ratio_per_h']} diffs={len(diffs)}",
      flush=True)

ec['pass'] = bool(
    ec['dense']['diff'] == 0.0
    and ec['dense']['diff_tier_M'] == 0.0
    and ec['dense']['classification'] == 'CONTINUUM-LEGAL'
    and ec['audit']['legal_full_common_bars']
    and not diffs)
ec['wall_total_s'] = time.time() - t_start
bank('p669_ec1.json', ec)
print(f"[p669-ec1] PASS={ec['pass']} "
      f"wall {ec['wall_total_s']:.1f} s", flush=True)
if not ec['pass']:
    print('[p669-ec1] ENTRY CONTROL FAILED -- '
          'gate reads not believed; stopping.',
          flush=True)
    sys.exit(2)
