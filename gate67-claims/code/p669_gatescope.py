"""p669_gatescope.py -- Phase 669 SS2
driver + EC-669-5 dry run.
Usage: p669_gatescope.py [gate|dryrun]
gate:   the deciding SS2 read on the
        candidate -> p669_gatescope.json
dryrun: SS2 + reduced SS3 (<= 8 starts)
        on 664's parent object ->
        p669_dryrun.json (EC-669-5)"""
import json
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
import p669_gapmap as GM  # noqa: E402

mode = sys.argv[1] if len(sys.argv) > 1 else 'gate'
t0 = time.time()
if mode == 'dryrun':
    q = json.load(open(f'{WP}/phase669/data/'
                       'p664_quote_s5.json'))
    y = np.asarray(q['y'], dtype=np.float64)
    builder = C.build(y, 1.0)
    subject = 'p664 s=1 parent object (non-deciding)'
else:
    builder, cand = build_subject()
    subject = '668 defended candidate (deciding)'

radii, band_of = S.gate_radii()
print(f'[p669-scope] {mode}: {len(radii)} radii x '
      f'{len(A.DIRS162)} dirs = '
      f'{len(radii) * len(A.DIRS162)} points per h',
      flush=True)
out, _raw = S.read_scope(builder, C.BETA, radii,
                         A.DIRS162, band_of)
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
out['subject'] = subject
out['wall_s'] = time.time() - t0

if mode == 'dryrun':
    starts = GM.band_argmin_starts(out)[:8]
    thr = float(out['by_h']['h0.0375']['summary']['thr'])
    gm = GM.run_gapmap(builder, C.BETA, starts, thr=thr)
    rec = {'subject': subject, 'scope': out,
           'gapmap_reduced': gm,
           'schema_present': bool(
               out['legality'] and gm['starts']),
           'wall_s': time.time() - t0}
    bank('p669_dryrun.json', rec)
    print(f'[p669-scope] dry run banked; '
          f"legal={out['legal_full_common_bars']} "
          f"map_bottom={gm['map_bottom']}", flush=True)
else:
    bank('p669_gatescope.json', out)
    print(f'[p669-scope] gate read banked; '
          f"legal_full_common_bars="
          f"{out['legal_full_common_bars']} "
          f"worst={out['gate_scope_worst_f64']:+.17e} "
          f'wall {out["wall_s"]:.1f} s', flush=True)
