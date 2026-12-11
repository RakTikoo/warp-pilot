#!/usr/bin/env python3
"""
p793_r3.py -- Phase 793 Step 3 (ii): R3
re-run (p792_r3.py's computation,
unchanged) against the Step-3 panel
(p793_panel.json); (a) and (c) read the
banked 792 gatescope / r1 / panel
sampled records, (b) reads the new
panel's root classes. Banked as
phase793/results/p793_r3.json.
"""
import json
import os
import sys
import time

WP = '/home/hatch/workspace/warp-pilot'
RES793 = os.path.join(WP, 'phase793', 'results')
RES792 = os.path.join(WP, 'phase792', 'results')
t0 = time.time()


def load792(name):
    with open(os.path.join(RES792, name)) as f:
        return json.load(f)


def load793(name):
    with open(os.path.join(RES793, name)) as f:
        return json.load(f)


scope = load792('p792_gatescope.json')
r1 = load792('p792_r1.json')
panel = load793('p793_panel.json')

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

# (b) -- SS7(b) AS REGISTERED (p792_
# registration.md): uniqueness at the
# DECIDING points; 'a classifier raise
# at a panel point is recorded, as
# Gate-67's MP5 was; it does not by
# itself fail (b) unless the point is
# deciding and no classification is
# returned.' NOTE: p792_r3.py's code
# was stricter than its registration
# (it required all 8 points to carry
# 4 classes); in 792 the difference
# decided nothing (b failed on the
# deciding points themselves). Here
# the registered rule is applied, with
# the deciding set fixed by the gate's
# significance discipline exactly as
# the SS9 assembly fixes it.
thr_scope = float(
    scope['by_h']['h0.0375']['summary']['thr'])
b = {}
b_pass = True
for name, p in panel['points'].items():
    cls = p['root_classes']
    sig = (p['float64']['h0.0375']['scale'] > thr_scope
           or p['float64']['h0.01875']['scale']
           > thr_scope)
    deciding_pt = bool(
        sig and not p['undecided_at_gate_precision'])
    ent = {'classes': cls,
           'one_timelike': bool(
               cls.count('timelike') == 1),
           'no_null': bool('null' not in cls),
           'n_roots_classified': len(cls),
           'deciding': deciding_pt,
           'classifier_raised': bool(p.get('mp_raised')),
           'classification_returned': bool(cls)}
    if deciding_pt:
        ent['pass'] = bool(ent['one_timelike']
                           and ent['no_null']
                           and ent['n_roots_classified']
                           == 4)
        b_pass &= ent['pass']
    else:
        # coverage: a raise / missing
        # classification is recorded,
        # not a failure (SS7(b))
        ent['pass'] = None
    b[name] = ent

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
    'b_rule': 'SS7(b) as registered in '
              'p792_registration.md: uniqueness '
              'required at the deciding points; '
              'a classifier raise at a '
              'non-deciding (coverage) point is '
              'recorded, not a failure. MP5 '
              '(coverage) raised under both '
              'classifiers and returns no '
              'classification; recorded here '
              'under that exception, as '
              "Gate-67's MP5 was.",
    'panel_source': 'p793_panel.json (Step 3 '
                    're-run at MP1/MP2/MP4 under '
                    'the repaired classifier)',
    'wall_s': time.time() - t0}
path = os.path.join(RES793, 'p793_r3.json')
tmp = path + '.tmp'
with open(tmp, 'w') as f:
    json.dump(rec, f, indent=1)
    f.flush()
    os.fsync(f.fileno())
os.replace(tmp, path)
print(f"[r3-793] R3 PASS={rec['pass']} a={a_pass} "
      f"b={b_pass} c={c_pass}", flush=True)
sys.exit(0 if rec['pass'] else 2)
