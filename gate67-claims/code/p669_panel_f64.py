"""p669_panel_f64.py -- the SS5(ii)
panel-points clause: the symbolic
formulas in float64 at the eight
panel points vs the banked mp
margins (registered agreement
<= 1e-9 absolute, same algebra at
two precisions)."""
import json
import sys
import time

import numpy as np
import sympy as sp

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase664/work')
sys.path.insert(0, f'{WP}/phase669/work')
import p664_common as C  # noqa: E402
import wa_auditor as wa  # noqa: E402
from p669_common import bank, build_subject  # noqa: E402
import p669_formula as F  # noqa: E402

EC = ('nec', 'wec', 'sec', 'dec')
t0 = time.time()
sys.argv = ['p669_sym2_eval', 'panel']
src = open(f'{WP}/phase669/work/'
           'p669_sym2_eval.py').read()
top = src.split('builder, cand = build_subject()')[0]
ns = {}
exec(compile(top, 'p669_sym2_eval_top', 'exec'), ns)
eval_that = ns['eval_that']

builder, cand = build_subject()
sym = json.load(open(f'{WP}/phase669/results/'
                     'p669_r2_panel_symbolic.json'))
rows = []
worst = 0.0
for sp_ in sym['points']:
    pt = np.asarray(sp_['point'], dtype=float)
    r = float(np.linalg.norm(pt))
    jets = [sp.Float(v) for v in
            F.profiles_f64(builder, r)]
    That = eval_that([sp.Float(v) for v in pt],
                     sp.Float(float(C.BETA)), jets)
    That_np = np.array(
        [[float(That[i][j]) for j in range(4)]
         for i in range(4)])
    mf = wa.margins_from_that(That_np[None, :, :])
    f64 = {ch: float(mf[ch][0]) for ch in EC}
    mpm = sp_['mp_margins']
    if mpm is None:
        diffs = None
        dmax = None
    else:
        diffs = {ch: abs(f64[ch] - mpm[ch])
                 for ch in EC}
        dmax = max(diffs.values())
        worst = max(worst, dmax)
    rows.append({'name': sp_['name'], 'r': r,
                 'formula_f64': f64,
                 'mp_margins': mpm,
                 'diffs': diffs, 'max_diff': dmax})
    print(f"  [panel-f64] {sp_['name']} maxdiff "
          f"{dmax if dmax is None else format(dmax, '.3e')}",
          flush=True)
rec = {'rows': rows, 'worst_abs_diff': worst,
       'band': 1e-9,
       'pass': bool(worst <= 1e-9),
       'wall_s': time.time() - t0}
bank('p669_r2_panel_f64.json', rec)
print(f'[panel-f64] worst {worst:.3e} '
      f'pass={rec["pass"]}', flush=True)
