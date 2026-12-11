#!/usr/bin/env python3
"""p789_entry.py -- Phase 789's entry control
EC-789 (registration E-789-5) and the dose
ladder (E-789-6). Banked incrementally
(fsync); a relaunch skips banked reads.
Usage: p789_entry.py
"""
import json
import os
import sys
import time

import numpy as np

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase789/work')
import p789_lib as L          # noqa: E402  (sets sys.path)
import p417_lib as A          # noqa: E402
import p664_common as C       # noqa: E402
import p788_rot as R          # noqa: E402

DTYPE = np.float64
RES = L.RES
EC = L.EC

_fence = os.path.join(RES, 'p789_fence.json')
if not os.path.exists(_fence):
    L.dump(_fence, {'first_launch_unix': time.time()})

# ---- EC-789(a): factory identity at eps = 0 -------------------------
rec = L.banked('p789_ec_a.json')
if rec is None:
    t0 = time.time()
    builder = L.build(L.Y_SUBJ)
    g_closed0 = R.closed_factory(builder, 0.0, L.GATE)(L.PTS)
    g_native = builder.metric_factory(L.GATE)(L.PTS)
    d = float(np.abs(g_closed0 - g_native).max())
    out = {'ec_a_max_abs_diff_closed_eps0_vs_native': d,
           'ec_a_pass': bool(d == 0.0),
           'wall_s': time.time() - t0,
           'spend': {'audits': 0, 'screens': 0, 'refined': 0}}
    L.dump(os.path.join(RES, 'p789_ec_a.json'), out)
    print(f"[ec-a] identity_pass={out['ec_a_pass']} "
          f"max_abs_diff={d:.3e} wall={out['wall_s']:.1f}s",
          flush=True)
else:
    print('[ec-a] banked, skipped', flush=True)

# ---- EC-789(b): full_audit at (y_subj, 1e-3) vs 788 Read A ----------
seed_quote = L.banked('p789_quote_seed.json')
if seed_quote is None:
    seed_quote = L.quote_record(L.z_seed())
    seed_quote['tag'] = 'seed_ec789b_ladder_1e-3'
    L.dump(os.path.join(RES, 'p789_quote_seed.json'),
           seed_quote)
    print(f"[quote seed] tier_M={seed_quote['tier_M']:.6e} "
          f"bad={seed_quote['bad']} "
          f"defended={seed_quote['defended']} "
          f"wall={seed_quote['wall_s']:.1f}s", flush=True)
else:
    print('[quote seed] banked, skipped', flush=True)

rec = L.banked('p789_ec_b.json')
if rec is None:
    bank = json.load(open(f'{WP}/phase788/results/'
                          'p788_read_a.json'))
    checks = {}
    state = {'allpass': True}

    def cmpf(name, got, want):
        dd = abs(float(got) - float(want))
        checks[name] = {'got': float(got), 'want': float(want),
                        'diff': float(dd), 'pass': bool(dd == 0.0)}
        state['allpass'] = state['allpass'] and dd == 0.0

    def cmpe(name, got, want):
        ok = bool(got == want)
        checks[name] = {'got': got, 'want': want, 'pass': ok}
        state['allpass'] = state['allpass'] and ok

    for hk in L.HK:
        q = seed_quote['per_h'][hk]
        b = bank['per_h'][hk]
        qa, ba = q['all_sig'], b['all_sig']
        cmpf(f'{hk}.all_sig.worst', qa['worst'], ba['worst'])
        cmpe(f'{hk}.all_sig.worst_kind', qa['worst_kind'],
             ba['worst_kind'])
        for k in EC:
            cmpf(f'{hk}.all_sig.{k}', qa['per_ec'][k],
                 ba['per_ec'][k])
            cmpf(f'{hk}.all_sig.{k}_r', qa['per_ec_r'][k],
                 ba['per_ec_r'][k])
        cmpf(f'{hk}.all_sig.typeI_frac', qa['typeI_frac'],
             ba['typeI_frac'])
        cmpf(f'{hk}.all_sig.sampled_nec_min',
             qa['sampled_nec_min'], ba['sampled_nec_min'])
        cmpf(f'{hk}.floor', q['floor'], b['floor'])
        qsp, bsp = q['second_path'], b['second_path']
        for k in EC + ('worst',):
            cmpf(f'{hk}.second_path.{k}', qsp[k], bsp[k])
        ql, bl = q['legality'], b['legality']
        cmpe(f'{hk}.legality.pass', ql['pass'], bl['pass'])
        cmpf(f'{hk}.legality.worst', ql['worst'], bl['worst'])
        cmpe(f'{hk}.legality.worst_kind', ql['worst_kind'],
             bl['worst_kind'])
        cmpf(f'{hk}.legality.worst_over_floor',
             ql['worst_over_floor'], bl['worst_over_floor'])
    cmpe('legal_full_common_bars',
         seed_quote['legal_full_common_bars'],
         bank['legal_full_common_bars'])
    cmpe('second_path_sign_agreement',
         seed_quote['second_path_sign_agreement'],
         bank['second_path_sign_agreement'])
    cmpe('legality_legal', seed_quote['legality_legal'],
         bank['legality_legal'])
    out = {'pass': bool(state['allpass']), 'checks': checks,
           'n_checks': len(checks),
           'n_failed': int(sum(1 for c in checks.values()
                               if not c['pass'])),
           'spend': {'audits': 0, 'screens': 0, 'refined': 0}}
    L.dump(os.path.join(RES, 'p789_ec_b.json'), out)
    print(f"[ec-b] pass={out['pass']} checks={out['n_checks']} "
          f"failed={out['n_failed']}", flush=True)
else:
    print('[ec-b] banked, skipped', flush=True)

# ---- The dose ladder (E-789-6) --------------------------------------
ladder = {'1e-3': seed_quote}
for eps in (2e-3, 5e-3, 1e-2):
    tag = f'{eps:.0e}'.replace('-', 'm')
    name = f'p789_ladder_eps{tag}.json'
    q = L.banked(name)
    if q is None:
        q = L.quote_record(L.z_of(L.Y_SUBJ, eps))
        q['tag'] = f'ladder_eps{tag}'
        L.dump(os.path.join(RES, name), q)
        print(f"[ladder eps={eps:g}] "
              f"tier_M={q['tier_M']:.6e} bad={q['bad']} "
              f"defended={q['defended']} "
              f"wall={q['wall_s']:.1f}s", flush=True)
    else:
        print(f'[ladder eps={eps:g}] banked, skipped',
              flush=True)
    ladder[f'{eps:g}'] = q

if L.banked('p789_ladder.json') is None:
    rows = []
    onset = None
    for eps_key in ('1e-3', '0.002', '0.005', '0.01'):
        q = ladder[eps_key]
        sec_h = {hk: q['per_h'][hk]['all_sig']['per_ec']['sec']
                 for hk in L.HK}
        sec_r = {hk: q['per_h'][hk]['all_sig']['per_ec_r']['sec']
                 for hk in L.HK}
        row = {
            'eps': q['eps'], 'tier_M': q['tier_M'],
            'bad': q['bad'], 'defended': q['defended'],
            'legality_pass': {hk: q['per_h'][hk]['legality']
                              ['pass'] for hk in L.HK},
            'typeI_frac': {hk: q['per_h'][hk]['all_sig']
                           ['typeI_frac'] for hk in L.HK},
            'sec_min': sec_h, 'sec_min_r': sec_r,
            'sec_slice': q['sec_slice']}
        rows.append(row)
        if onset is None and not q['defended']:
            failing = []
            for hk in L.HK:
                a = q['per_h'][hk]['all_sig']
                if a['typeI_frac'] != 1.0:
                    failing.append(f'{hk}: typeI_frac '
                                   f"{a['typeI_frac']}")
                for k in EC:
                    if not a['per_ec'][k] > 0:
                        failing.append(f"{hk}: {k} min "
                                       f"{a['per_ec'][k]:.6e} "
                                       f"@ r={a['per_ec_r'][k]}")
                leg = q['per_h'][hk]['legality']
                if leg['worst_over_floor'] < 3.0:
                    failing.append(f"{hk}: floor clause "
                                   f"{leg['worst_over_floor']:.4f}")
                if not leg['core_sampled_nec_min'] > 0:
                    failing.append(f'{hk}: shell sampled NEC '
                                   'min <= 0')
            if not q['second_path_sign_agreement']:
                failing.append('second path sign disagreement')
            onset = {'eps': q['eps'],
                     'failing_clauses': failing}
    out = {'rows': rows, 'onset': onset,
           'note': 'onset = first dose whose deciding quote '
                   'is not DEFENDED, with the failing '
                   'clauses named from the quote record'}
    L.dump(os.path.join(RES, 'p789_ladder.json'), out)
    print(f'[ladder] onset={onset}', flush=True)
else:
    print('[ladder] summary banked, skipped', flush=True)

print('P789 ENTRY DONE', flush=True)
