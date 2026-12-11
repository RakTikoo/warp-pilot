#!/usr/bin/env python3
"""
p793_step2c.py -- Phase 793 Step 2(c):
(i) 789's carried quote and the beta = 0
rung reproduce at diff 0.0 (p792_ec1's
checks, re-run; banked here, no fence
stamp touched);
(ii) the REPAIRED classifier reproduces
792's G1 panel mp reads at diff 0.0 on
every point the OLD classifier could
classify (MP3, MP6, MP7, MP8 -- the
points whose banked panel records carry
mp margins): same That_mp construction
as p792_panel2 (FormulaEval jets_mp +
that_mp at dps = 50), margins and root
classes compared exactly.
Also asserts Step 2(a)/(b) from the
banked p793_ec_cb.json (CB-1..CB-5 pass;
CB-2 = the Gate-67 regression, decided
five at max diff 0.0).
"""
import ast
import json
import os
import re
import sys
import time

import numpy as np
from mpmath import mp, mpf, matrix as mpmatrix

WP = '/home/hatch/workspace/warp-pilot'
HERE = os.path.dirname(os.path.abspath(__file__))
RES793 = os.path.join(WP, 'phase793', 'results')
RES792 = os.path.join(WP, 'phase792', 'results')
sys.path.insert(0, HERE)
sys.path.insert(0, f'{WP}/phase792/work')
sys.path.insert(0, f'{WP}/gate66/work')

# the REPAIRED classifier, pre-registered
# so every later 'import p663_mp' binds it
import importlib.util as _ilu  # noqa: E402
_spec = _ilu.spec_from_file_location(
    'p663_mp', f'{WP}/phase793/work/p663_mp.py')
RM = _ilu.module_from_spec(_spec)
sys.modules['p663_mp'] = RM
_spec.loader.exec_module(RM)

from p792_common import subject, BETA, EPS, CH  # noqa: E402
from p792_panel import root_classes  # noqa: E402
from p792_sym_eval import FormulaEval  # noqa: E402
import p789_lib as L  # noqa: E402
import p417_lib as A  # noqa: E402

mp.dps = 50
t0 = time.time()
rec = {'step': '2(c)', 'classifier_file': RM.__file__}


def bank793(name, obj):
    path = os.path.join(RES793, name)
    tmp = path + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(obj, f, indent=1)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)
    return path


def load793(name):
    with open(os.path.join(RES793, name)) as f:
        return json.load(f)


def load792(name):
    with open(os.path.join(RES792, name)) as f:
        return json.load(f)


# ---- Step 2(a)/(b) evidence (banked CB)
cb = load793('p793_ec_cb.json')
cb2max = 0.0
for _name, ent in cb['controls']['CB-2']['points'].items():
    for _k, d in ent['diffs'].items():
        cb2max = max(cb2max, d['diff'])
    cb2max = max(cb2max, max(ent['p_all_diffs']))
rec['step2ab'] = {
    'cb_pass': bool(cb['pass']),
    'cb2_gate67_regression_max_diff': cb2max,
    'cb2_within_stated_bars': bool(
        cb['controls']['CB-2']['pass'])}
print(f"[s2c] CB pass={cb['pass']} CB-2 max diff="
      f'{cb2max:.3e}', flush=True)

# ---- (c)(i) 789 carried quote + beta=0 rung
cand, y, builder, shim = subject()
camp = json.load(open(f'{WP}/phase789/results/'
                      'p789_campaign.json'))
carried = camp['carried']
z = np.asarray(carried['z'], dtype=np.float64)
assert float(z[30]) == 1.0 and L.eps_of_w(1.0) == EPS
ref_q = json.load(open(f'{WP}/phase789/results/'
                       'p789_ladder_eps2em03.json'))
got_q = L.quote_record(z)
checks = {}


def cmpf(nm, got, want, store):
    dd = abs(float(got) - float(want))
    store[nm] = {'got': float(got), 'want': float(want),
                 'diff': float(dd), 'pass': bool(dd == 0.0)}


def cmpb(nm, got, want, store):
    store[nm] = {'got': bool(got), 'want': bool(want),
                 'pass': bool(bool(got) == bool(want))}


cmpf('tier_M', got_q['tier_M'], ref_q['tier_M'], checks)
checks['bad'] = {'got': int(got_q['bad']),
                 'want': int(ref_q['bad']),
                 'pass': bool(int(got_q['bad'])
                              == int(ref_q['bad']))}
cmpb('defended', got_q['defended'], ref_q['defended'],
     checks)
cmpb('legal_full_common_bars',
     got_q['legal_full_common_bars'],
     ref_q['legal_full_common_bars'], checks)
cmpb('second_path_sign_agreement',
     got_q['second_path_sign_agreement'],
     ref_q['second_path_sign_agreement'], checks)
for hk in L.HK:
    ga, ra = (got_q['per_h'][hk]['all_sig'],
              ref_q['per_h'][hk]['all_sig'])
    for k in L.EC:
        cmpf(f'{hk}.per_ec.{k}', ga['per_ec'][k],
             ra['per_ec'][k], checks)
    cmpf(f'{hk}.worst', ga['worst'], ra['worst'], checks)
    cmpf(f'{hk}.typeI_frac', ga['typeI_frac'],
         ra['typeI_frac'], checks)
    gl, rl = (got_q['per_h'][hk]['legality'],
              ref_q['per_h'][hk]['legality'])
    for k in ('worst', 'worst_over_floor', 'floor'):
        cmpf(f'{hk}.legality.{k}', gl[k], rl[k], checks)
q_pass = bool(all(c['pass'] for c in checks.values()))
rec['quote_reproduction'] = {'pass': q_pass,
                             'checks': checks}
print(f'[s2c] 789 carried quote reproduction '
      f'PASS={q_pass}', flush=True)

ref_r = json.load(open(f'{WP}/phase789/results/'
                       'p789_sweep_b0p0000.json'))
audit = A.full_audit(shim, np.float64(0.0))
bad = 0
tier = None
per_h = {}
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
            'typeI_frac': float(a['typeI_frac'])},
        'legality': {k: leg[k] for k in
                     ('worst', 'worst_over_floor',
                      'floor')}}
rung = {'tier_M': float(tier), 'bad': int(bad),
        'defended_at_rung':
            bool(audit['legal_full_common_bars']),
        'legal_full_common_bars':
            bool(audit['legal_full_common_bars']),
        'second_path_sign_agreement':
            bool(audit['second_path_sign_agreement']),
        'legality_legal': bool(audit['legality']['legal'])}
checks2 = {}
cmpf('tier_M', rung['tier_M'], ref_r['tier_M'], checks2)
checks2['bad'] = {'got': rung['bad'], 'want': ref_r['bad'],
                  'pass': bool(rung['bad'] == ref_r['bad'])}
for k in ('defended_at_rung', 'legal_full_common_bars',
          'second_path_sign_agreement', 'legality_legal'):
    cmpb(k, rung[k], ref_r[k], checks2)
for hk in L.HK:
    ga, ra = (per_h[hk]['all_sig'],
              ref_r['per_h'][hk]['all_sig'])
    for k in L.EC:
        cmpf(f'{hk}.per_ec.{k}', ga['per_ec'][k],
             ra['per_ec'][k], checks2)
    cmpf(f'{hk}.worst', ga['worst'], ra['worst'], checks2)
    cmpf(f'{hk}.typeI_frac', ga['typeI_frac'],
         ra['typeI_frac'], checks2)
    gl, rl = (per_h[hk]['legality'],
              ref_r['per_h'][hk]['legality'])
    for k in ('worst', 'worst_over_floor', 'floor'):
        cmpf(f'{hk}.legality.{k}', gl[k], rl[k], checks2)
r_pass = bool(all(c['pass'] for c in checks2.values()))
rec['rung_b0_reproduction'] = {'pass': r_pass,
                               'checks': checks2}
print(f'[s2c] beta=0 rung reproduction PASS={r_pass}',
      flush=True)

# ---- (c)(ii) repaired classifier vs the
# banked G1 panel mp reads (old-classifiable
# points only: MP3, MP6, MP7, MP8)
panel = load792('p792_panel.json')
fe = FormulaEval()
c2 = {}
c2_pass = True
for name in ('MP3', 'MP6', 'MP7', 'MP8'):
    bp = panel['points'][name]
    pt = np.asarray(bp['pt'], dtype=np.float64)
    r = float(np.linalg.norm(pt))
    jets, ctrl = FormulaEval.jets_mp(builder, r)
    That_mp = fe.that_mp(pt, BETA, EPS, jets)
    mr = RM.margins_mp_repaired(mpmatrix(That_mp))
    ent = {'typeI_new': mr.get('typeI'),
           'typeI_banked': bp['mp'].get('typeI'),
           'diffs': {}}
    ok = bool(mr.get('typeI') is True
              and bp['mp'].get('typeI') is True)
    if mr.get('typeI'):
        for k in CH + ('rho_eig', 'rho_plus_min_p'):
            d = abs(float(mr[k]) - float(bp['mp'][k]))
            ent['diffs'][k] = d
            ok &= bool(d == 0.0)
        new_pa = sorted(float(v) for v in mr['p_all'])
        banked_pa = sorted(
            float(s) for s in re.findall(
                r"mpf\('([^']+)'\)", bp['mp']['p_all']))
        pa_diffs = [abs(a - b) for a, b in
                    zip(new_pa, banked_pa)]
        ent['p_all_diffs'] = pa_diffs
        ok &= bool(len(pa_diffs) == 3
                   and all(d == 0.0 for d in pa_diffs))
    new_cls = root_classes(mr['repair_diag']) \
        if mr.get('repair_diag') else []
    ent['root_classes_new'] = new_cls
    ent['root_classes_banked'] = bp['root_classes']
    ent['root_classes_match'] = bool(
        new_cls == bp['root_classes'])
    ok &= ent['root_classes_match']
    ent['pass'] = bool(ok)
    c2[name] = ent
    c2_pass &= bool(ok)
    print(f'[s2c] {name}: typeI={mr.get("typeI")} '
          f"max margin diff="
          f"{max(ent['diffs'].values()) if ent['diffs'] else None} "
          f"classes_match={ent['root_classes_match']} "
          f'PASS={ok}', flush=True)
rec['panel_old_classifiable_reproduction'] = {
    'points': c2, 'pass': bool(c2_pass)}

rec['pass'] = bool(rec['step2ab']['cb_pass']
                   and rec['step2ab']
                   ['cb2_within_stated_bars']
                   and q_pass and r_pass and c2_pass)
rec['spend'] = {'audits': 8, 'screens': 0, 'refined': 8}
rec['wall_s'] = time.time() - t0
bank793('p793_step2c.json', rec)
print(f"[s2c] STEP 2(c) PASS={rec['pass']} "
      f"wall={rec['wall_s']:.1f}s", flush=True)
sys.exit(0 if rec['pass'] else 2)
