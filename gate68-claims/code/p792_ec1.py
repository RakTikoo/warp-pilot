#!/usr/bin/env python3
"""
p792_ec1.py -- EC-792-1: member identity
+ reproduction of 789's banked carried
quote and beta = 0 rung at diff 0.0.
This launch banks the fence stamp.
"""
import hashlib
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p792_common import (WP, bank, fence_stamp, subject,  # noqa: E402
                         BETA, EPS)
import p789_lib as L          # noqa: E402
import p417_lib as A          # noqa: E402

t_wall = fence_stamp()
print(f'[ec1] fence start stamp {t_wall}', flush=True)
t0 = time.time()
rec = {'control': 'EC-792-1'}

# (a) identity
h = hashlib.sha256(open(
    f'{WP}/phase668/results/'
    'p668_defended_candidate.json', 'rb').read()).hexdigest()
want_h = ('77fe178fff435332dbe81d1b7f528214b8cf62e4b7253'
          'cb2ac5edebe6bcbc117')
rec['sha256'] = {'got': h, 'want': want_h,
                 'pass': bool(h == want_h)}

cand, y, builder, shim = subject()
camp = json.load(open(f'{WP}/phase789/results/p789_campaign.json'))
carried = camp['carried']
z = np.asarray(carried['z'], dtype=np.float64)
assert float(z[30]) == 1.0 and L.eps_of_w(1.0) == EPS

# (b) carried quote reproduction
ref_q = json.load(open(
    f'{WP}/phase789/results/p789_ladder_eps2em03.json'))
got_q = L.quote_record(z)
checks = {}


def cmpf(nm, got, want):
    dd = abs(float(got) - float(want))
    checks[nm] = {'got': float(got), 'want': float(want),
                  'diff': float(dd), 'pass': bool(dd == 0.0)}


def cmpb(nm, got, want):
    checks[nm] = {'got': bool(got), 'want': bool(want),
                  'pass': bool(bool(got) == bool(want))}


cmpf('tier_M', got_q['tier_M'], ref_q['tier_M'])
checks['bad'] = {'got': int(got_q['bad']),
                 'want': int(ref_q['bad']),
                 'pass': bool(int(got_q['bad'])
                              == int(ref_q['bad']))}
cmpb('defended', got_q['defended'], ref_q['defended'])
cmpb('legal_full_common_bars', got_q['legal_full_common_bars'],
     ref_q['legal_full_common_bars'])
cmpb('second_path_sign_agreement',
     got_q['second_path_sign_agreement'],
     ref_q['second_path_sign_agreement'])
for hk in L.HK:
    ga, ra = (got_q['per_h'][hk]['all_sig'],
              ref_q['per_h'][hk]['all_sig'])
    for k in L.EC:
        cmpf(f'{hk}.per_ec.{k}', ga['per_ec'][k],
             ra['per_ec'][k])
    cmpf(f'{hk}.worst', ga['worst'], ra['worst'])
    cmpf(f'{hk}.typeI_frac', ga['typeI_frac'],
         ra['typeI_frac'])
    gl, rl = (got_q['per_h'][hk]['legality'],
              ref_q['per_h'][hk]['legality'])
    for k in ('worst', 'worst_over_floor', 'floor'):
        cmpf(f'{hk}.legality.{k}', gl[k], rl[k])
rec['quote_reproduction'] = {
    'pass': bool(all(c['pass'] for c in checks.values())),
    'checks': checks}
print(f"[ec1] quote reproduction PASS="
      f"{rec['quote_reproduction']['pass']}", flush=True)

# (c) beta = 0 rung in p789_sweep's reduction form
ref_r = json.load(open(
    f'{WP}/phase789/results/p789_sweep_b0p0000.json'))
audit = A.full_audit(shim, np.float64(0.0))
per_h = {}
bad = 0
tier = None
for hk in L.HK:
    s = audit['by_h'][hk]['summary']
    a = s['all_sig']
    leg = audit['legality'][hk]
    n_non = int(round((1.0 - float(a['typeI_frac']))
                      * int(a['n'])))
    bad += n_non
    wv = float(a['worst'])
    tier = wv if tier is None else min(tier, wv)
    per_h[hk] = {
        'all_sig': {
            'worst': wv, 'worst_kind': a['worst_kind'],
            'per_ec': {k: float(a[k]) for k in L.EC},
            'per_ec_r': {k: float(a[k + '_r']) for k in L.EC},
            'typeI_frac': float(a['typeI_frac']),
            'n_sig': int(a['n']), 'n_non_typeI_sig': n_non,
            'sampled_nec_min': float(a['sampled_nec_min'])},
        'floor': float(s['floor_proxy_nonsig_median_abs_nec']),
        'second_path': {
            k: audit['by_h'][hk]['second_path'].get(k)
            for k in L.EC + ('worst',)},
        'legality': {k: leg[k] for k in
                     ('pass', 'worst', 'worst_kind', 'worst_r',
                      'floor', 'worst_over_floor',
                      'core_sampled_nec_min', 'typeI_frac')}}
rung = {'beta': 0.0, 'eps': EPS, 'tier_M': float(tier),
        'bad': int(bad),
        'defended_at_rung':
            bool(audit['legal_full_common_bars']),
        'legal_full_common_bars':
            bool(audit['legal_full_common_bars']),
        'second_path_sign_agreement':
            bool(audit['second_path_sign_agreement']),
        'legality_legal': bool(audit['legality']['legal']),
        'per_h': per_h}
checks2 = {}


def cmpf2(nm, got, want):
    dd = abs(float(got) - float(want))
    checks2[nm] = {'got': float(got), 'want': float(want),
                   'diff': float(dd), 'pass': bool(dd == 0.0)}


def cmpb2(nm, got, want):
    checks2[nm] = {'got': bool(got), 'want': bool(want),
                   'pass': bool(bool(got) == bool(want))}


cmpf2('tier_M', rung['tier_M'], ref_r['tier_M'])
checks2['bad'] = {'got': rung['bad'], 'want': ref_r['bad'],
                  'pass': bool(rung['bad'] == ref_r['bad'])}
cmpb2('defended_at_rung', rung['defended_at_rung'],
      ref_r['defended_at_rung'])
cmpb2('legal_full_common_bars', rung['legal_full_common_bars'],
      ref_r['legal_full_common_bars'])
cmpb2('second_path_sign_agreement',
      rung['second_path_sign_agreement'],
      ref_r['second_path_sign_agreement'])
cmpb2('legality_legal', rung['legality_legal'],
      ref_r['legality_legal'])
for hk in L.HK:
    ga, ra = (rung['per_h'][hk]['all_sig'],
              ref_r['per_h'][hk]['all_sig'])
    for k in L.EC:
        cmpf2(f'{hk}.per_ec.{k}', ga['per_ec'][k],
              ra['per_ec'][k])
    cmpf2(f'{hk}.worst', ga['worst'], ra['worst'])
    cmpf2(f'{hk}.typeI_frac', ga['typeI_frac'],
          ra['typeI_frac'])
    gl, rl = (rung['per_h'][hk]['legality'],
              ref_r['per_h'][hk]['legality'])
    for k in ('worst', 'worst_over_floor', 'floor'):
        cmpf2(f'{hk}.legality.{k}', gl[k], rl[k])
rec['rung_b0_reproduction'] = {
    'pass': bool(all(c['pass'] for c in checks2.values())),
    'checks': checks2, 'rung': rung}
print(f"[ec1] beta=0 rung reproduction PASS="
      f"{rec['rung_b0_reproduction']['pass']}", flush=True)

rec['pass'] = bool(rec['sha256']['pass']
                   and rec['quote_reproduction']['pass']
                   and rec['rung_b0_reproduction']['pass'])
rec['spend'] = {'audits': 8, 'screens': 0, 'refined': 4}
rec['wall_s'] = time.time() - t0
bank('p792_ec1.json', rec)
print(f"[ec1] EC-792-1 PASS={rec['pass']} "
      f"wall={rec['wall_s']:.1f}s", flush=True)
sys.exit(0 if rec['pass'] else 2)
