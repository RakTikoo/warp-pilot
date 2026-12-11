#!/usr/bin/env python3
"""
p793_ec_cb.py -- Phase 793 Step 2(a)/(b):
copy of phase792/work/p792_ec_cb.py (itself
EC-792-3, a byte-derived copy of
phase663/work/p663_cb.py) with exactly
three repointings: RES -> phase793/results,
the output filename, and RM bound to the
REPAIRED classifier at
phase793/work/p663_mp.py (loaded by
explicit path and pre-registered in
sys.modules, so every 'import p663_mp'
in this process binds the repaired copy,
never the phase663 original). The CB
logic, bars and teeth are unchanged:
CB-1..CB-5 under the repaired classifier
(Step 2(a)); CB-2 is simultaneously the
Gate-67 deciding-figure regression
(Step 2(b)).
CB-1..CB-5 for the repaired
classifier (registration SS3 as
amended by A-663-1). Seed assembly
for the panel points; constructed
tensors for the teeth.
"""
import ast
import json
import os
import sys
import time

import numpy as np
from mpmath import mp, mpf, matrix as mpmatrix

WP = '/home/hatch/workspace/warp-pilot'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, f'{WP}/phase663/work')
sys.path.insert(0, f'{WP}/phase606/work')
sys.path.insert(0, f'{WP}/gate66/work')

import p606_lib as P  # noqa: E402
import g66_mp as GM  # noqa: E402

import importlib.util as _ilu  # noqa: E402
_spec = _ilu.spec_from_file_location(
    'p663_mp', f'{WP}/phase793/work/p663_mp.py')
RM = _ilu.module_from_spec(_spec)
sys.modules['p663_mp'] = RM
_spec.loader.exec_module(RM)

RES = f'{WP}/phase793/results'
DATA = f'{WP}/phase663/data'
G = P.G
CH = ('nec', 'wec', 'sec', 'dec')

seed = P.seed_x126()
asm, _lev = G.assembly(seed)
panel = json.load(open(os.path.join(
    DATA, 'p606_mp_panel.json')))['panel']

rec = {'controls': {}}
rec['classifier'] = {
    'module': 'phase793/work/p663_mp.py '
              '(REPAIRED copy; phase663 '
              'original untouched)',
    'file': RM.__file__,
    'gram_tol': str(RM.GRAM_TOL)}
n_reads = 0
t0 = time.time()


def a3_assess(mr, f64):
    """The (A3) assessment of an mp
    read against stored float64:
    per channel, ratio and sign
    concurrence."""
    out = {}
    for ch in CH:
        mv = float(mr[ch])
        d = abs(mv - f64[ch])
        ratio = (abs(mv) / d) if d > 0 else None
        out[ch] = {
            'mp': mv, 'float64': f64[ch],
            'abs_diff': d, 'ratio': ratio,
            'sign_concurs': bool((mv < 0.0) == (f64[ch] < 0.0)),
            'decided': bool(ratio is None or ratio >= 100.0)}
    return out


# ---------------- CB-1: the three
# undecided points decide, both forms
cb1 = {'points': {}}
ok1 = True
for name in ('MP3_third_SEC_polish',
             'MP6_node30_SEC',
             'MP8_DEC_polish_infm'):
    pt = np.asarray(panel[name]['point'], dtype=P.DTYPE)
    f64 = panel[name]['float64']
    e = {}
    for form, fn in (
            ('primary', lambda: RM.mp_point_repaired(asm, pt)),
            ('fallback', None)):
        n_reads += 1
        if fn is None:
            pr = G.L402.transport(asm, pt[None, :], G.POSE)
            pr9 = [float(pr[i][0]) for i in range(9)]
            fn = lambda: RM.mp_point_from_profiles_repaired(
                pt, pr9)
        try:
            mr = fn()
            ent = {'raised': False, 'typeI': mr.get('typeI')}
            if mr.get('typeI'):
                ent['margins'] = {ch: str(mr[ch]) for ch in CH}
                ent['a3'] = a3_assess(mr, f64)
                for ch in CH:
                    a = ent['a3'][ch]
                    if a['decided'] and not a['sign_concurs']:
                        ok1 = False
            else:
                ent['reason'] = mr.get('reason')
            e[form] = ent
        except Exception as exc:
            e[form] = {'raised': True,
                       'error': f'{type(exc).__name__}: {exc}'}
            ok1 = False
    cb1['points'][name] = e
    print(f'[cb] CB-1 {name}: primary typeI='
          f"{e['primary'].get('typeI')} "
          f"({e['primary'].get('reason', 'margins')}), "
          f"fallback typeI={e['fallback'].get('typeI')} "
          f"({e['fallback'].get('reason', 'margins')})",
          flush=True)
mp6 = cb1['points']['MP6_node30_SEC']
for form in ('primary', 'fallback'):
    ent = mp6[form]
    if ent.get('raised') or ent.get('typeI') is not False \
            or ent.get('reason') != 'complex_eigenvalue_pair':
        ok1 = False
# A-663-2 tightened form: MP3 and MP8 are Type I in the
# record (A-663-1 Finding 1); both forms must return
# Type I with margins for CB-1 to pass.
for name in ('MP3_third_SEC_polish', 'MP8_DEC_polish_infm'):
    for form in ('primary', 'fallback'):
        ent = cb1['points'][name][form]
        if ent.get('raised') or ent.get('typeI') is not True:
            ok1 = False
cb1['pass'] = bool(ok1)
rec['controls']['CB-1'] = cb1
print(f'[cb] CB-1 PASS={ok1}', flush=True)

# ---------------- CB-2: regression on
# the decided five (A-663-1's bar)
cb2 = {'points': {}}
ok2 = True
for name in ('MP1_binding_SEC_polish',
             'MP2_second_SEC_polish',
             'MP4_shell_P6', 'MP5_shell_P6b',
             'MP7_node33_DEC_TI'):
    pt = np.asarray(panel[name]['point'], dtype=P.DTYPE)
    stored = panel[name]['mp']
    n_reads += 1
    mr = RM.mp_point_repaired(asm, pt)
    diffs = {}
    good = bool(mr.get('typeI')) and \
        panel[name]['mp_typeI'] is True
    if not mr.get('typeI'):
        cb2['points'][name] = {
            'typeI': False, 'reason': mr.get('reason'),
            'within_bar': False}
        ok2 = False
        print(f'[cb] CB-2 {name}: FLAG return '
              f"({mr.get('reason')}) — bar fails", flush=True)
        continue
    for k in ('nec', 'wec', 'sec', 'dec', 'rho_eig'):
        sv = float(stored[k])
        d = abs(float(mr[k]) - sv)
        bar = max(1e-25, abs(sv) * 1e-18)
        diffs[k] = {'diff': d, 'bar': bar,
                    'within': bool(d <= bar),
                    'sign_same': bool(
                        (float(mr[k]) < 0.0) == (sv < 0.0))}
        good &= diffs[k]['within'] and diffs[k]['sign_same']
    pa_mine = sorted(float(v) for v in mr['p_all'])
    pa_stored = sorted(float(v) for v in
                       ast.literal_eval(stored['p_all']))
    pa_diffs = [abs(a - b) for a, b in zip(pa_mine, pa_stored)]
    pa_bars = [max(1e-25, abs(b) * 1e-18) for b in pa_stored]
    good &= all(d <= b for d, b in zip(pa_diffs, pa_bars))
    cb2['points'][name] = {
        'typeI': mr.get('typeI'), 'diffs': diffs,
        'p_all_diffs': pa_diffs, 'p_all_bars': pa_bars,
        'within_bar': bool(good)}
    ok2 &= good
    print(f'[cb] CB-2 {name}: within bar={good} '
          f'max diff={max([v["diff"] for v in diffs.values()] + pa_diffs):.3e}',
          flush=True)
cb2['pass'] = bool(ok2)
rec['controls']['CB-2'] = cb2
print(f'[cb] CB-2 PASS={ok2}', flush=True)


# ---------------- teeth constructions
def that_from_mm(Mm_list):
    """That from a desired mixed
    tensor Mm: That[0, :] = -Mm[0, :],
    That[i, :] = Mm[i, :] (i > 0) —
    the inverse of margins_mp's
    row rule."""
    That = mpmatrix(4, 4)
    for i in range(4):
        for j in range(4):
            v = mpf(Mm_list[i][j])
            That[i, j] = -v if i == 0 else v
    return That


# CB-3: exactly degenerate mixed pair
lam, mu, nu = -2.5e-4, 1.0e-4, -5.0e-5
Mm3 = [[lam, 0, 0, 0], [0, lam, 0, 0],
       [0, 0, mu, 0], [0, 0, 0, nu]]
That3 = that_from_mm(Mm3)
r3 = RM.margins_mp_repaired(That3)
o3 = GM.margins_mp(That3)
cb3 = {'repaired': {'typeI': r3.get('typeI'),
                    'reason': r3.get('reason')},
       'original_for_the_record': {
           'typeI': o3.get('typeI'),
           'nec': str(o3.get('nec')),
           'sec': str(o3.get('sec'))},
       'pass': bool(r3.get('typeI') is False
                    and r3.get('reason')
                    == 'degenerate_eigenspace_not_typeI')}
rec['controls']['CB-3'] = cb3
print(f"[cb] CB-3: repaired typeI={r3.get('typeI')} "
      f"reason={r3.get('reason')}; original typeI="
      f"{o3.get('typeI')} PASS={cb3['pass']}", flush=True)

# CB-4: genuinely complex pair
a_, b_ = 5.0e-5, 1.0e-3
Mm4 = [[-3.0e-4, 0, 0, 0],
       [0, a_, b_, 0],
       [0, -b_, a_, 0],
       [0, 0, 0, 2.0e-5]]
r4 = RM.margins_mp_repaired(that_from_mm(Mm4))
cb4 = {'repaired': {'typeI': r4.get('typeI'),
                    'reason': r4.get('reason')},
       'pass': bool(r4.get('typeI') is False
                    and r4.get('reason')
                    == 'complex_eigenvalue_pair')}
rec['controls']['CB-4'] = cb4
print(f"[cb] CB-4: typeI={r4.get('typeI')} "
      f"reason={r4.get('reason')} PASS={cb4['pass']}",
      flush=True)

# CB-5: no timelike eigenvector
V = np.array([[1.0, 0.0, 0.0, 0.0],
              [2.0, 1.0, 0.0, 0.0],
              [0.0, 0.0, 1.0, 0.0],
              [0.0, 0.0, 0.0, 1.0]])
# columns of V are the eigenvectors:
# (1,2,0,0), e_y, e_z, e_w — wait:
# V's columns: col0=(1,2,0,0),
# col1=(0,1,0,0), col2=(0,0,1,0),
# col3=(0,0,0,1)
evals5 = [1.0e-4, 2.0e-4, 3.0e-4, 4.0e-4]
Mm5 = V @ np.diag(evals5) @ np.linalg.inv(V)
Mm5_list = [[mpf(float(Mm5[i, j])) for j in range(4)]
            for i in range(4)]
That5 = mpmatrix(4, 4)
for i in range(4):
    for j in range(4):
        That5[i, j] = -Mm5_list[i][j] if i == 0 \
            else Mm5_list[i][j]
r5 = RM.margins_mp_repaired(That5)
cb5 = {'repaired': {'typeI': r5.get('typeI'),
                    'reason': r5.get('reason')},
       'pass': bool(r5.get('typeI') is False
                    and r5.get('reason')
                    == 'no_unique_timelike_eigenvector')}
rec['controls']['CB-5'] = cb5
print(f"[cb] CB-5: typeI={r5.get('typeI')} "
      f"reason={r5.get('reason')} PASS={cb5['pass']}",
      flush=True)

rec['pass'] = bool(cb1['pass'] and cb2['pass']
                   and cb3['pass'] and cb4['pass']
                   and cb5['pass'])
rec['mp_point_reads'] = n_reads
rec['wall_s'] = time.time() - t0
with open(os.path.join(RES, 'p793_ec_cb.json'), 'w') as f:
    json.dump(rec, f, indent=1)
print(f"[cb] ITEM (b) CONTROLS PASS={rec['pass']} "
      f"reads={n_reads} wall={rec['wall_s']:.1f}s",
      flush=True)
sys.exit(0 if rec['pass'] else 2)
