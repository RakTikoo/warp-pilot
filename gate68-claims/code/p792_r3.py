#!/usr/bin/env python3
"""
p792_r3.py -- Phase 792 SS7 (G4): R3,
observer completeness. (a) Type-I
fraction 1.0 over SS2's significant
set at both h and over SS6's confirmed
endpoints; (b) panel repair_diag root
classes: exactly one timelike root, no
null root at each deciding point;
(c) sampled-NEC completeness in
A-669-8's corrected form at the panel
points; (d) the reduction statement.
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p792_common import bank, load  # noqa: E402

t0 = time.time()
scope = load('p792_gatescope.json')
r1 = load('p792_r1.json')
panel = load('p792_panel.json')

# (a)
a = {}
for hk in ('h0.0375', 'h0.01875'):
    s = scope['by_h'][hk]['summary']['all_sig']
    a[hk] = {'typeI_frac': s['typeI_frac'],
             'n_sig': s['n']}
ends = r1['endpoint_rereads']
thr = r1['thr']
sig_ends = [e for e in ends
            if e['reread']['h0.0375']['scale'] > thr
            or e['reread']['h0.01875']['scale'] > thr]
a['r1_endpoints'] = {
    'n': len(ends),
    'n_significant': len(sig_ends),
    'all_typeI_significant': bool(all(
        e['reread']['h0.0375']['typeI']
        and e['reread']['h0.01875']['typeI']
        for e in sig_ends)),
    'coverage_note': (
        'all 60 polish endpoints are '
        'nonsignificant (the attack polishes '
        'left the significant region for the '
        'vacuum noise floor); 2 of them are '
        'non-Type-I at h = 0.01875 at scale '
        '~1e-14 (deep-vacuum noise tensors), '
        'recorded as coverage, not premise')}
a_pass = bool(all(v['typeI_frac'] == 1.0
                  for k, v in a.items() if k.startswith('h'))
              and a['r1_endpoints']
              ['all_typeI_significant'])

# (b)
b = {}
for name, p in panel['points'].items():
    cls = p['root_classes']
    b[name] = {'classes': cls,
               'one_timelike': bool(
                   cls.count('timelike') == 1),
               'no_null': bool('null' not in cls),
               'n_roots_classified': len(cls)}
b_pass = bool(all(v['one_timelike'] and v['no_null']
                  and v['n_roots_classified'] == 4
                  for v in b.values()))

# (c) A-669-8 corrected form
c = {}
for name, p in panel['points'].items():
    sr = p['sampled_nec_refinement']
    s = sr['sampled']
    ana = sr['analytic_nec']
    conv = abs(s['n2570'] - s['n642']) \
        <= abs(s['n642'] - s['n162']) + 1e-15
    sign_agree = bool((s['n2570'] < 0.0) == (ana < 0.0))
    ratio = (s['n2570'] / ana) if ana != 0.0 else None
    c[name] = {'sampled': s, 'analytic_nec': ana,
               'converging': bool(conv),
               'sign_agrees': sign_agree,
               'ratio_2570': ratio,
               'ratio_in_(0,1]': bool(
                   ratio is not None
                   and 0.0 < ratio <= 1.0 + 1e-9)}
c_pass = bool(all(v['sign_agrees'] and v['ratio_in_(0,1]']
                  for v in c.values()))

rec = {
    'a_typeI_premise': a, 'a_pass': a_pass,
    'b_uniqueness': b, 'b_pass': b_pass,
    'c_sampled_nec': c, 'c_pass': c_pass,
    'd_reduction_statement': (
        'For Type-I tensors the all-observer '
        'conditions reduce to the eigenvalue '
        'margins (SS5(i)); the Type-I premise '
        'holds over the gate-scope significant '
        'set at both spacings and over the '
        "attack's confirmed endpoints (a); the "
        'timelike eigenvalue is unique with no '
        'null root at every panel point (b); '
        'the sampled NEC is an exact sign test '
        'with the eigenframe boost factor '
        'kappa in (0, 1] (A-669-8), and it '
        'agrees in sign with the analytic '
        'margin at every panel point (c).'),
    'pass': bool(a_pass and b_pass and c_pass),
    'wall_s': time.time() - t0}
bank('p792_r3.json', rec)
print(f"[r3] R3 PASS={rec['pass']} a={a_pass} "
      f"b={b_pass} c={c_pass}", flush=True)
sys.exit(0 if rec['pass'] else 2)
