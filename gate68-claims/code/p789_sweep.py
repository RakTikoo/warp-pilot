#!/usr/bin/env python3
"""p789_sweep.py -- Phase 789's beta = 1 face
and beta-sweep read (registration E-789-9) on
the campaign's carried DEFENDED member: its z
held fixed (y and eps both), full_audit at
the registered rungs beta in {0, 0.1363,
0.25, 0.5, 0.75, 0.9, 1.0}, each rung banked
(fsync) before the next begins; a relaunch
skips banked rungs. The beta = 0.1363 rung
must reproduce the carried member's deciding
quote at diff 0.0 (consistency check); a
mismatch banks a HALT record and exits
nonzero. The beta = 1 rung IS the member's
beta = 1 face. NO gate is claimed or run.
Usage: p789_sweep.py
"""
import os
import sys
import time

import numpy as np

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase789/work')
import p789_lib as L          # noqa: E402  (sets sys.path)
import p417_lib as A          # noqa: E402

DTYPE = np.float64
RES = L.RES
EC = L.EC
RUNGS = (0.0, 0.1363, 0.25, 0.5, 0.75, 0.9, 1.0)

camp = L.banked('p789_campaign.json')
assert camp is not None, 'campaign summary missing'
carried = camp['carried']
assert carried['defended'], \
    'carried member is not defended; sweep does not fire'
z = np.asarray(carried['z'], dtype=DTYPE)
y = z[:30]
eps = L.eps_of_w(float(z[30]))
builder = L.build(y)
shim = L.RotShim(builder, eps)

# the carried member's deciding quote (consistency reference)
pool_tags = {'seed': 'p789_quote_seed.json'}
for e in (2e-3, 5e-3, 1e-2):
    pool_tags[f'ladder{e:.0e}'.replace('-', 'm')] = \
        f'p789_ladder_eps{e:.0e}'.replace('-', 'm') + '.json'
ref = None
for tag, fn in pool_tags.items():
    if tag == carried['tag']:
        ref = L.banked(fn)
        break
if ref is None:
    r = 1
    while True:
        q = L.banked(f'p789_quote_round{r}.json')
        if q is None:
            break
        if carried['tag'] == f'round{r}':
            ref = q
            break
        r += 1
assert ref is not None, 'carried quote record not found'


def tag_of(beta):
    return f'{beta:.4f}'.replace('.', 'p')


rows = []
halt = L.banked('p789_sweep_halt.json')
if halt is not None:
    print(f"[sweep] HALT banked: {halt}", flush=True)
    sys.exit(1)
for beta in RUNGS:
    name = f'p789_sweep_b{tag_of(beta)}.json'
    rec = L.banked(name)
    if rec is None:
        t0 = time.time()
        audit = A.full_audit(shim, DTYPE(beta))
        per_h = {}
        bad = 0
        tier = None
        for hk in L.HK:
            s = audit['by_h'][hk]['summary']
            a = s['all_sig']
            leg = audit['legality'][hk]
            n_non = int(round(
                (1.0 - float(a['typeI_frac'])) * int(a['n'])))
            bad += n_non
            wv = float(a['worst'])
            tier = wv if tier is None else min(tier, wv)
            per_h[hk] = {
                'all_sig': {
                    'worst': wv,
                    'worst_kind': a['worst_kind'],
                    'per_ec': {k: float(a[k]) for k in EC},
                    'per_ec_r': {k: float(a[k + '_r'])
                                 for k in EC},
                    'typeI_frac': float(a['typeI_frac']),
                    'n_sig': int(a['n']),
                    'n_non_typeI_sig': n_non,
                    'sampled_nec_min':
                        float(a['sampled_nec_min'])},
                'floor': float(s[
                    'floor_proxy_nonsig_median_abs_nec']),
                'second_path': {
                    k: audit['by_h'][hk]['second_path'].get(k)
                    for k in EC + ('worst',)},
                'legality': {k: leg[k] for k in
                             ('pass', 'worst', 'worst_kind',
                              'worst_r', 'floor',
                              'worst_over_floor',
                              'core_sampled_nec_min',
                              'typeI_frac')}}
        rec = {'beta': float(beta), 'eps': eps,
               'tier_M': float(tier), 'bad': int(bad),
               'defended_at_rung':
                   bool(audit['legal_full_common_bars']),
               'legal_full_common_bars':
                   bool(audit['legal_full_common_bars']),
               'second_path_sign_agreement':
                   bool(audit['second_path_sign_agreement']),
               'legality_legal':
                   bool(audit['legality']['legal']),
               'per_h': per_h,
               'spend': {'audits': 4, 'screens': 0,
                         'refined': 2},
               'wall_s': time.time() - t0}
        if beta == 0.1363:
            checks = {}
            ok = True

            def cmpf(nm, got, want):
                global ok
                dd = abs(float(got) - float(want))
                checks[nm] = {'got': float(got),
                              'want': float(want),
                              'diff': float(dd),
                              'pass': bool(dd == 0.0)}
                ok = ok and dd == 0.0

            cmpf('tier_M', rec['tier_M'], ref['tier_M'])
            for hk in L.HK:
                for k in EC:
                    cmpf(f'{hk}.{k}',
                         rec['per_h'][hk]['all_sig']
                         ['per_ec'][k],
                         ref['per_h'][hk]['all_sig']
                         ['per_ec'][k])
            checks['bad'] = {'got': rec['bad'],
                             'want': ref['bad'],
                             'pass': bool(rec['bad']
                                          == ref['bad'])}
            ok = ok and rec['bad'] == ref['bad']
            rec['consistency_vs_quote'] = {
                'pass': bool(ok), 'checks': checks}
            if not ok:
                L.dump(os.path.join(
                    RES, 'p789_sweep_halt.json'),
                    {'beta': float(beta),
                     'reason': 'beta=0.1363 rung does not '
                               'reproduce the carried '
                               'deciding quote at diff 0.0',
                     'checks': checks})
                L.dump(os.path.join(RES, name), rec)
                print('[sweep] HALT: consistency check '
                      'failed at beta=0.1363', flush=True)
                sys.exit(1)
        L.dump(os.path.join(RES, name), rec)
        print(f"[sweep beta={beta:g}] "
              f"tier_M={rec['tier_M']:.6e} bad={rec['bad']} "
              f"defended={rec['defended_at_rung']} "
              f"wall={rec['wall_s']:.1f}s", flush=True)
    else:
        print(f'[sweep beta={beta:g}] banked, skipped',
              flush=True)
    rows.append({'beta': float(beta),
                 'tier_M': rec['tier_M'], 'bad': rec['bad'],
                 'defended_at_rung':
                     rec['defended_at_rung']})

if L.banked('p789_sweep.json') is None:
    face = L.banked(f'p789_sweep_b{tag_of(1.0)}.json')
    L.dump(os.path.join(RES, 'p789_sweep.json'), {
        'carried_tag': carried['tag'], 'eps': eps,
        'rows': rows,
        'beta1_face': {
            'tier_M': face['tier_M'], 'bad': face['bad'],
            'legal_full_common_bars':
                face['legal_full_common_bars'],
            'per_h': face['per_h']},
        'consistency_check':
            L.banked(f'p789_sweep_b{tag_of(0.1363)}.json')
            .get('consistency_vs_quote')})
    print('[sweep] summary banked', flush=True)
print('P789 SWEEP DONE', flush=True)
