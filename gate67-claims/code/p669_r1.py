"""p669_r1.py -- Phase 669 SS6 (R1):
the adversarial point-hunt. LHS sweep
+ Nelder-Mead attacks per objective,
independent seed stream. Candidate
breaks confirmed by re-read (both h +
audit4). Registration SS6."""
import json
import sys
import time

import numpy as np

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase664/work')
sys.path.insert(0, f'{WP}/phase669/work')
import p417_lib as A  # noqa: E402
import p664_common as C  # noqa: E402
import wa_auditor as wa  # noqa: E402
from p669_common import (bank, build_subject, point_read,
                         polish, polish_generic)  # noqa: E402

EC = ('nec', 'wec', 'sec', 'dec')
t0 = time.time()
builder, cand = build_subject()
gf = builder.metric_factory(C.BETA)
scope = json.load(open(f'{WP}/phase669/results/'
                       'p669_gatescope.json'))
thr = float(scope['by_h']['h0.0375']['summary']['thr'])
# anatomy seed direction: the outer
# band's DEC Type-I argmin direction
outer_dec = scope['by_h']['h0.0375']['bands']['outer']['dec']
seed_dir_a = np.asarray(outer_dec['typeI_argmin_pt'],
                        dtype=float)
seed_dir_a = (seed_dir_a / np.linalg.norm(seed_dir_a)).tolist()
seed_dirs = [seed_dir_a, A.DIRS162[68].tolist()]

# ---- LHS sweep
rng = np.random.default_rng(669001)
N = 1000
rr = 1.0 + 29.0 * rng.random(N)
dd = rng.normal(size=(N, 3))
dd /= np.linalg.norm(dd, axis=1)[:, None]
pts = dd * rr[:, None]
m = A.audit_chunked(gf, pts, 0.0375, wa.audit, chunk=500)
n_evals = N
print(f'[p669-r1] LHS {N} points read; thr={thr:.3e}',
      flush=True)


def sampled_nec_obj(gf_):
    def obj(x):
        r, th, ph = x
        if r < 1.0 or r > 30.0:
            return 1.0
        pt = r * np.array([np.sin(th) * np.cos(ph),
                           np.sin(th) * np.sin(ph),
                           np.cos(th)])
        mm = wa.audit(gf_, pt[None, :], 0.0375)
        return float(mm['sampled_nec'][0])
    return obj


objectives = {}
for ch in EC:
    objectives[ch] = np.where(np.isfinite(m[ch]),
                              m[ch], np.inf)
objectives['sampled_nec'] = m['sampled_nec']

results = {}
breaks = []
nonsig_flags = []
for name, vals in objectives.items():
    order = np.argsort(vals)
    starts = []
    for j in order[:8]:
        starts.append({'kind': 'lhs',
                       'r0': float(rr[j]),
                       'dir': dd[j].tolist()})
    for r0 in (3.0, 27.0, 27.25, 29.0):
        for d0 in seed_dirs:
            starts.append({'kind': 'anatomy',
                           'r0': r0, 'dir': d0})
    ends = []
    for st in starts:
        if name == 'sampled_nec':
            rec = polish_generic(gf, sampled_nec_obj(gf),
                                 st['r0'],
                                 np.asarray(st['dir']))
            rec['channel'] = 'sampled_nec'
        else:
            rec = polish(gf, name, st['r0'],
                         np.asarray(st['dir']))
        n_evals += rec['n_evals']
        pt = np.asarray(rec['polished_point'], dtype=float)
        pr1 = point_read(gf, pt, 0.0375)
        pr2 = point_read(gf, pt, 0.01875, audit4_h=False)
        scale = float(np.max(np.abs(pr1['That'])))
        end = {'kind': st['kind'],
               'start_r': st['r0'],
               'polished_r': rec['polished_r'],
               'polished_point': rec['polished_point'],
               'value_h0.0375': (pr1['sampled_nec']
                                 if name == 'sampled_nec'
                                 else pr1[name]),
               'value_h0.01875': (pr2['sampled_nec']
                                  if name == 'sampled_nec'
                                  else pr2[name]),
               'typeI_h0.0375': pr1['typeI'],
               'typeI_h0.01875': pr2['typeI'],
               'a4_value': (pr1['a4']['sampled_nec']
                            if name == 'sampled_nec'
                            else pr1['a4'][name]),
               'a4_typeI': pr1['a4']['typeI'],
               'scale': scale,
               'significant': bool(scale > thr)}
        ends.append(end)
        # confirmation tests
        vmin = min(end['value_h0.0375'],
                   end['value_h0.01875'])
        if name == 'sampled_nec':
            if (vmin < 0 and end['a4_value'] < 0
                    and end['significant']):
                breaks.append({'objective': name, **end})
        else:
            if (vmin < 0 and end['a4_value'] < 0
                    and end['significant']
                    and end['typeI_h0.0375']
                    and end['typeI_h0.01875']
                    and end['a4_typeI']):
                breaks.append({'objective': name, **end})
        if (end['significant']
                and not end['typeI_h0.0375']
                and not end['typeI_h0.01875']
                and not end['a4_typeI']):
            nonsig_flags.append({'objective': name, **end})
    deep = min(e['value_h0.0375'] for e in ends) if ends else None
    results[name] = {
        'lhs_deepest': float(vals[order[0]]),
        'endpoint_deepest_h0.0375': deep,
        'endpoints': ends}
    print(f'  [r1] {name}: LHS deepest '
          f'{float(vals[order[0]]):+.6e}; endpoint '
          f'deepest {deep:+.6e}; evals so far '
          f'{n_evals}', flush=True)

rec = {'objectives': results, 'breaks': breaks,
       'significant_non_typeI_flags': nonsig_flags,
       'n_evals_total': int(n_evals),
       'thr': thr, 'wall_s': time.time() - t0}
bank('p669_r1.json', rec)
print(f'[p669-r1] breaks={len(breaks)} '
      f'nonTypeI_sig_flags={len(nonsig_flags)} '
      f'evals={n_evals} wall {rec["wall_s"]:.1f} s',
      flush=True)
