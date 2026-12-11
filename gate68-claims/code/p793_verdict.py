#!/usr/bin/env python3
"""
p793_verdict.py -- Phase 793 Step 3
(iii): the SS9 assembly, re-run.
p792_verdict.py's clause computation,
unchanged in form; inputs: the banked
792 records for every clause the
repair does not touch (EC-792-1/2/4,
G1 gatescope + dense, SS3 gap maps,
SS6 R1, SS5 R2), and the 793 records
for the repaired instrument's clauses:
EC-792-3's battery re-run under the
repaired classifier (p793_ec_cb.json,
clause (a)), the Step-3 panel
(p793_panel.json, clause (d)), and
the Step-3 R3 (p793_r3.json, clause
(f)). Clause (g) reads the banked
792 R4 appendix. Output:
phase793/results/p793_verdict.json.
"""
import json
import os
import time

WP = '/home/hatch/workspace/warp-pilot'
RES793 = os.path.join(WP, 'phase793', 'results')
RES792 = os.path.join(WP, 'phase792', 'results')


def load792(name):
    with open(os.path.join(RES792, name)) as f:
        return json.load(f)


def load793(name):
    with open(os.path.join(RES793, name)) as f:
        return json.load(f)


ec1 = load792('p792_ec1.json')
ecr = load792('p792_ec_reader.json')
eccb = load793('p793_ec_cb.json')
dry = load792('p792_dryrun.json')
scope = load792('p792_gatescope.json')
dense = load792('p792_dense.json')
gm = load792('p792_gapmap.json')
gms = load792('p792_gapmap_supp.json')
r1 = load792('p792_r1.json')
r1s = load792('p792_r1_supp.json')
panel = load793('p793_panel.json')
r2 = load792('p792_r2.json')
r3 = load793('p793_r3.json')
s2c = load793('p793_step2c.json')

clauses = {}
clauses['a_entry_controls'] = bool(
    ec1['pass'] and ecr['pass'] and eccb['pass']
    and dry['schema_present'])
worst = min(scope['gate_scope_worst_f64'],
            gm['map_bottom'])
clauses['b_gate_scope_worst'] = {
    'value': worst,
    'g1_float64_arm': scope['gate_scope_worst_f64'],
    'gapmap_bottom': gm['map_bottom'],
    'gapmap_supp_bottom': gms['map_bottom'],
    'pass': bool(worst >= 0.0)}
clauses['c_defended_at_gate_scope'] = {
    'legality_legal': bool(scope['legality']['legal']),
    'second_path_sign_agreement': bool(
        scope['second_path_sign_agreement']),
    'legal_full_common_bars': bool(
        scope['legal_full_common_bars']),
    'dense_classification': dense['classification'],
    'pass': bool(scope['legal_full_common_bars']
                 and dense['classification']
                 == 'CONTINUUM-LEGAL')}

thr_scope = float(
    scope['by_h']['h0.0375']['summary']['thr'])
deciding = []
coverage = []
for name, p in panel['points'].items():
    sig = (p['float64']['h0.0375']['scale'] > thr_scope
           or p['float64']['h0.01875']['scale'] > thr_scope)
    if sig and not p['undecided_at_gate_precision']:
        deciding.append(name)
    else:
        coverage.append(name)
member_discord = []
instrument_blocks = []
for name in deciding:
    p = panel['points'][name]
    if p['concurs']:
        continue
    if p.get('mp_raised'):
        instrument_blocks.append(
            {'point': name, 'kind': 'classifier_raise'})
        continue
    mp = p['mp']
    if mp.get('typeI') is False and 'nec' not in mp:
        diag = p.get('projector_diagnostic') or []
        signs = []
        healthy = bool(diag)
        for ent in diag:
            if 'columns' not in ent:
                healthy = False
                break
            piv = ent['pivots'][0] if ent['pivots'] \
                else None
            if piv is None:
                healthy = False
                break
            val = float(ent['columns'][piv]
                        ['eta2_normalised'])
            signs.append(val)
        healthy = bool(healthy and len(signs) == 4
                       and sum(1 for v in signs if v < -0.1)
                       == 1
                       and all(abs(v) > 0.1 for v in signs))
        if healthy:
            instrument_blocks.append(
                {'point': name,
                 'kind': 'classifier_flag_discrepancy',
                 'reason': mp.get('reason'),
                 'normalised_eta2': signs})
        else:
            member_discord.append(
                {'point': name, 'kind': 'flag_no_diag'})
    else:
        member_discord.append(
            {'point': name, 'kind': 'margins_discordant'})
clauses['d_panel'] = {
    'deciding_points': deciding,
    'coverage_points': coverage,
    'undecided_points': panel['undecided_points'],
    'member_discordance': member_discord,
    'instrument_blocks': instrument_blocks,
    'member_pass': bool(not member_discord),
    'instrument_pass': bool(
        not instrument_blocks and not member_discord
        and all(panel['points'][n]['concurs']
                for n in deciding))}
breaks = (len(r1['confirmed_breaks'])
          + len(r1s['confirmed_breaks']))
signti = len(r1['confirmed_sig_non_typeI'])
clauses['e_r1_no_break'] = {
    'confirmed_breaks': breaks,
    'confirmed_sig_non_typeI': signti,
    'r1_evals': r1['evals_total'],
    'r1_supp_evals': r1s['evals'],
    'pass': bool(breaks == 0 and signti == 0)}
clauses['f_r2_r3'] = {
    'r2_pass': bool(r2['pass']), 'r3_pass': bool(r3['pass']),
    'r3_a_pass': bool(r3['a_pass']),
    'r3_b_pass': bool(r3['b_pass']),
    'r3_c_pass': bool(r3['c_pass']),
    'r3_b_rule': 'SS7(b) as registered (uniqueness '
                 'at the deciding points; a raise '
                 'at a coverage point is recorded, '
                 'not a failure) -- see p793_r3.json',
    'member_pass': bool(r2['pass'] and r3['a_pass']
                        and r3['c_pass']),
    'instrument_pass': bool(r2['pass'] and r3['pass'])}
clauses['g_r4_written'] = bool(os.path.exists(
    os.path.join(RES792, 'p792_R4_appendix.md')))

member_ok = bool(clauses['b_gate_scope_worst']['pass']
                 and clauses['c_defended_at_gate_scope']['pass']
                 and clauses['d_panel']['member_pass']
                 and clauses['e_r1_no_break']['pass']
                 and clauses['f_r2_r3']['member_pass'])
instrument_ok = bool(clauses['a_entry_controls']
                     and clauses['d_panel']['instrument_pass']
                     and clauses['f_r2_r3']['instrument_pass']
                     and clauses['g_r4_written'])
if member_ok and instrument_ok:
    verdict = 'GATE-68 PASSES'
elif member_ok:
    verdict = 'INCOMPLETE'
else:
    verdict = 'GATE-68 FAILS'
spend793 = {'audits': 8, 'screens': 0, 'refined': 0}
spend793['refined'] += int(eccb.get('mp_point_reads', 0)) + 3
spend793['refined'] += int(s2c['spend']['refined'])
spend793['refined'] += int(panel['spend']['refined'])
out = {'phase': 793, 'gate': 'GATE-68',
       'subject': ('789 carried member: Gate-67 y at '
                   'eps = 2e-3 under 788 closure, '
                   'beta = 0.1363'),
       'verdict': verdict,
       'member_clauses_pass': member_ok,
       'instrument_clauses_pass': instrument_ok,
       'clauses': clauses,
       'gate_scope_worst': worst,
       'repair': {
           'instrument': 'p663_mp.margins_mp_repaired',
           'defect': 'the k == 1 Gram test classified '
                     'eta^2 of the UNNORMALISED Riesz-'
                     'projector pivot column against '
                     'the absolute GRAM_TOL = 1e-15; at '
                     'MP1/MP2/MP4 the pivot column has '
                     'norm ~1e-10, so a genuinely '
                     'spacelike root read as null',
           'fix': 'normalise the projector basis '
                  'vector before _eta2 (one logical '
                  'change, phase793/work/p663_mp.py; '
                  'the phase663 original is untouched '
                  'and recoverable)',
           'original_sha256':
               '20bb9fe604e7347d8a68a6c89801f8c9caa3145'
               'f6b5d3836ac2110065115d7f2',
           'repaired_sha256':
               '4de0410300791bc5c3084c2c2ef641be4aeb92'
               '789b33fd3d63d63e826c5469e9'},
       'step2_validation': {
           'a_cb1_cb5_under_repaired': bool(eccb['pass']),
           'b_gate67_regression': {
               'cb2_pass': bool(eccb['controls']
                                ['CB-2']['pass']),
               'max_diff_all_channels':
                   s2c['step2ab']
                   ['cb2_gate67_regression_max_diff']},
           'c_789_carried_quote_diff0':
               bool(s2c['quote_reproduction']['pass']),
           'c_beta0_rung_diff0':
               bool(s2c['rung_b0_reproduction']['pass']),
           'c_panel_old_classifiable_diff0':
               bool(s2c['panel_old_classifiable_'
                        'reproduction']['pass']),
           'pass': bool(s2c['pass'] and eccb['pass'])},
       'spend_phase793': spend793,
       'spend_caps_phase793': {'audits': 60,
                               'screens': 8000,
                               'refined': 1500},
       'spend_phase792_banked': load792(
           'p792_verdict.json')['spend'],
       'supersedes': 'p792_verdict.json (INCOMPLETE, '
                     'instrument-discrepancy path)',
       'fence': '48 h from 2026-12-11',
       'assembled_unix': time.time()}
path = os.path.join(RES793, 'p793_verdict.json')
tmp = path + '.tmp'
with open(tmp, 'w') as f:
    json.dump(out, f, indent=1)
    f.flush()
    os.fsync(f.fileno())
os.replace(tmp, path)
print(f"[verdict-793] {verdict} worst={worst:+.17e} "
      f"member_ok={member_ok} "
      f"instrument_ok={instrument_ok} "
      f"spend793={spend793}", flush=True)
