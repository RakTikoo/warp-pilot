"""p669_discrim.py -- discrimination
read for the SS5(ii)(a) band exceed-
ance at the span_node6 argmin point
(r = 4.800, formula-vs-wa 5.354e-09
vs the 5e-9 band): formula margins
(Ricci-substitution), wa margins and
audit4 (4th-order) margins at the
same point. If formula ~ audit4 and
both sit ~5e-9 from wa, the gap is
wa's 2nd-order truncation at the
shell edge, not a formula error.
Control: the span_highr argmin
point (2.024e-09)."""
import json
import sys
import time

import numpy as np

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase664/work')
sys.path.insert(0, f'{WP}/phase669/work')
import p664_common as C  # noqa: E402
import wa_auditor as wa  # noqa: E402
from p669_common import bank, build_subject, point_read  # noqa: E402
import p669_formula as F  # noqa: E402
import sympy as sp  # noqa: E402

EC = ('nec', 'wec', 'sec', 'dec')
t0 = time.time()
builder, cand = build_subject()
gf = builder.metric_factory(C.BETA)
scope = json.load(open(f'{WP}/phase669/results/'
                       'p669_gatescope.json'))

# reuse the eval module's machinery
sys.argv = ['p669_sym2_eval', 'discrim']
import importlib.util  # noqa: E402
spec = importlib.util.spec_from_file_location(
    'p669_sym2_eval_mod',
    f'{WP}/phase669/work/p669_sym2_eval.py')
# do NOT execute the module (it runs a
# mode); instead replicate eval_that
# by importing its definitions only up
# to the mode dispatch is not possible;
# fall back: exec the file's top part.
src = open(f'{WP}/phase669/work/'
           'p669_sym2_eval.py').read()
top = src.split('builder, cand = build_subject()')[0]
ns = {}
exec(compile(top, 'p669_sym2_eval_top', 'exec'), ns)
eval_that = ns['eval_that']

rows = []
for band in ('span_node6', 'span_highr'):
    for ch in ('sec', 'dec'):
        e = scope['by_h']['h0.0375']['bands'][band][ch]
        pt = np.asarray(e['typeI_argmin_pt'], dtype=float)
        r = float(np.linalg.norm(pt))
        jets = [sp.Float(v) for v in
                F.profiles_f64(builder, r)]
        That = eval_that([sp.Float(v) for v in pt],
                         sp.Float(float(C.BETA)), jets)
        That_np = np.array(
            [[float(That[i][j]) for j in range(4)]
             for i in range(4)])
        mf = wa.margins_from_that(That_np[None, :, :])
        pr = point_read(gf, pt, 0.0375)
        row = {'band': band, 'channel': ch,
               'point': pt.tolist(), 'r': r,
               'formula': {c: float(mf[c][0]) for c in EC},
               'wa': {c: float(pr[c]) for c in EC},
               'a4': {c: float(pr['a4'][c]) for c in EC}}
        row['diff_formula_wa'] = {
            c: abs(row['formula'][c] - row['wa'][c])
            for c in EC}
        row['diff_formula_a4'] = {
            c: abs(row['formula'][c] - row['a4'][c])
            for c in EC}
        row['diff_wa_a4'] = {
            c: abs(row['wa'][c] - row['a4'][c])
            for c in EC}
        rows.append(row)
        print(f"  [discrim] {band}/{ch} r={r:.3f} "
              f"|f-wa| {max(row['diff_formula_wa'].values()):.3e} "
              f"|f-a4| {max(row['diff_formula_a4'].values()):.3e} "
              f"|wa-a4| {max(row['diff_wa_a4'].values()):.3e}",
              flush=True)
bank('p669_discrim.json',
     {'rows': rows, 'wall_s': time.time() - t0})
print('[discrim] banked', flush=True)
