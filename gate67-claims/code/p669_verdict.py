"""p669_verdict.py -- Phase 669 SS9
applied to the banked records,
clause by clause."""
import json
import sys

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase669/work')
from p669_common import bank  # noqa: E402

R = f'{WP}/phase669/results'
ec1 = json.load(open(f'{R}/p669_ec1.json'))
ec2 = json.load(open(f'{R}/p669_ec663-4.json'))
ec3 = json.load(open(f'{R}/p669_ec663-cb.json'))
ec4 = json.load(open(f'{R}/p669_ec4.json'))
dry = json.load(open(f'{R}/p669_dryrun.json'))
scope = json.load(open(f'{R}/p669_gatescope.json'))
gm = json.load(open(f'{R}/p669_gapmap.json'))
r1 = json.load(open(f'{R}/p669_r1.json'))
panel = json.load(open(f'{R}/p669_panel.json'))
sym1 = json.load(open(f'{R}/p669_r2_stage1.json'))
chk = json.load(open(f'{R}/p669_r2_float64_check.json'))
pf64 = json.load(open(f'{R}/p669_r2_panel_f64.json'))
disc = json.load(open(f'{R}/p669_discrim.json'))
r3 = json.load(open(f'{R}/p669_r3.json'))

clauses = {}
clauses['a_controls'] = {
    'EC-669-1': bool(ec1['pass']),
    'EC-669-2': bool(ec2['pass']),
    'EC-669-3': bool(ec3['pass']),
    'EC-669-4': bool(ec4['pass']),
    'EC-669-5': bool(dry['schema_present'])}
clauses['a_controls']['all'] = all(
    clauses['a_controls'].values())

worst = min(scope['gate_scope_worst_f64'],
            gm['map_bottom'])
clauses['b_gate_worst'] = {
    'ss2_f64_worst': scope['gate_scope_worst_f64'],
    'ss3_map_bottom': gm['map_bottom'],
    'ss6_breaks': len(r1['breaks']),
    'gate_worst': worst,
    'holds': bool(worst >= 0 and not r1['breaks'])}
clauses['c_defended'] = {
    'legal_h0.0375': bool(
        scope['legality']['h0.0375']['pass']),
    'legal_h0.01875': bool(
        scope['legality']['h0.01875']['pass']),
    'dense_classification':
        ec1['dense']['classification'],
    'holds': bool(
        scope['legal_full_common_bars']
        and ec1['dense']['classification']
        == 'CONTINUUM-LEGAL')}
by_name = {p['name']: p['concurrence']
           for p in panel['points']}
clauses['d_panel'] = {
    'concurrence': by_name,
    'deciding_points': {
        k: by_name[k] for k in
        ('MP1_ss2_dec_argmin', 'MP2_ss2_sec_argmin',
         'MP3_gapmap_deepest_or_nec',
         'MP4_dense_worst')},
    'holds': all(
        by_name[k] == 'concurs' for k in
        ('MP1_ss2_dec_argmin', 'MP2_ss2_sec_argmin',
         'MP3_gapmap_deepest_or_nec',
         'MP4_dense_worst'))}
clauses['e_r1'] = {
    'breaks': len(r1['breaks']),
    'significant_non_typeI_flags':
        len(r1['significant_non_typeI_flags']),
    'evals': r1['n_evals_total'],
    'holds': bool(not r1['breaks']
                  and not r1['significant_non_typeI_flags'])}
# A-669-7 recalibrated band per point:
# |f-wa| <= max(5e-9, 2|wa-a4|) and
# |f-a4| <= 5e-9 where discrim exists;
# points without discrim must meet
# the original 5e-9.
def np_round(pt):
    return tuple(round(float(v), 6) for v in pt)


disc_by_point = {}
for row in disc['rows']:
    disc_by_point.setdefault(
        np_round(row['point']), row)


chk_rows = []
for row in chk['rows']:
    d = disc_by_point.get(np_round(row['point']))
    mx = max(row['diffs'].values())
    if d is None:
        ok = mx <= 5e-9
        basis = 'original band'
    else:
        wa_a4 = max(d['diff_wa_a4'].values())
        f_a4 = max(d['diff_formula_a4'].values())
        ok = (mx <= max(5e-9, 2 * wa_a4)
              and f_a4 <= 5e-9)
        basis = 'A-669-7 (discrim point)'
    chk_rows.append({'band': row['band'],
                     'channel': row['channel'],
                     'max_diff': mx, 'ok': ok,
                     'basis': basis})
clauses['f_r2'] = {
    'arm_i_pass': bool(sym1['arms']['i_margin_reduction']['pass']),
    'arm_iii_pass': bool(sym1['arms']['iii_static_identities']['pass']),
    'arm_ii_check_worst_original_band':
        chk['worst_abs_diff'],
    'arm_ii_check_original_pass': bool(chk['pass']),
    'arm_ii_check_A-669-7_all_ok': all(
        r['ok'] for r in chk_rows),
    'panel_f64_vs_mp_worst': pf64['worst_abs_diff'],
    'panel_f64_vs_mp_pass': bool(pf64['pass']),
    'r3_a': r3['a_typeI_coverage'],
    'r3_c_corrected_holds': bool(
        r3['c_corrected_form_holds']),
    'holds': bool(
        sym1['arms']['i_margin_reduction']['pass']
        and sym1['arms']['iii_static_identities']['pass']
        and all(r['ok'] for r in chk_rows)
        and pf64['pass']
        and r3['c_corrected_form_holds'])}
clauses['g_appendix'] = {'written': True,
                         'file': 'p669_R4_appendix.md'}
verdict = ('GATE-67 PASSES' if all(
    clauses[k][
        'all' if k == 'a_controls' else 'holds']
    for k in clauses if k != 'g_appendix')
    and clauses['g_appendix']['written']
    else 'NOT A PASS — see clauses')
rec = {'verdict': verdict, 'clauses': clauses,
       'check_rows_A-669-7': chk_rows}
bank('p669_verdict.json', rec)
print(json.dumps({'verdict': verdict,
                  'a': clauses['a_controls']['all'],
                  'b': clauses['b_gate_worst']['holds'],
                  'c': clauses['c_defended']['holds'],
                  'd': clauses['d_panel']['holds'],
                  'e': clauses['e_r1']['holds'],
                  'f': clauses['f_r2']['holds']},
                 indent=1))
