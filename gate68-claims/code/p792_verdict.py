#!/usr/bin/env python3
"""
p792_verdict.py -- Phase 792 SS9: the
verdict assembly. Clauses (a)-(g) on
the banked records; the taxonomy
distinguishes member failures (b, c, e,
or a genuine panel discordance under
(d)) from instrument failures (a
control, the classifier discrepancy
under (d)/(f), a missing appendix):
member failure -> FAILS; instrument
failure with all member clauses
passing -> INCOMPLETE (SS9's
instrument-discrepancy path).
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p792_common import bank, load, banked  # noqa: E402

ec1 = load('p792_ec1.json')
ecr = load('p792_ec_reader.json')
eccb = load('p792_ec_cb.json')
dry = load('p792_dryrun.json')
scope = load('p792_gatescope.json')
dense = load('p792_dense.json')
gm = load('p792_gapmap.json')
gms = load('p792_gapmap_supp.json')
r1 = load('p792_r1.json')
r1s = load('p792_r1_supp.json')
panel = load('p792_panel.json')
r2 = load('p792_r2.json')
r3 = load('p792_r3.json')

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

# (d) panel: deciding points are the
# SIGNIFICANT, non-undecided ones (the
# gate's significance discipline, A-669-3
# form: SS2's legality and SS3's bottoms
# are significant-set statements).
# Nonsignificant points (MP5/MP6/MP7/MP8
# here: scales 1e-8..1e-10 << thr
# 3.11e-07) are coverage, recorded in
# the R4 appendix, never deciding.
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
        # a classifier flag, no margins returned:
        # instrument iff the projector
        # diagnostic shows healthy normalised
        # eta2 signatures (exactly one < 0)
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
    'member_pass': bool(r2['pass'] and r3['a_pass']
                        and r3['c_pass']),
    'instrument_pass': bool(r2['pass'] and r3['pass'])}
clauses['g_r4_written'] = bool(banked('p792_R4_appendix.md'))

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
spend = {'audits': 0, 'screens': 0, 'refined': 0}
for rec in (ec1, ecr, dry, scope, dense, gm, gms, r1, r1s,
            panel, r2):
    sp = rec.get('spend')
    if sp:
        for k in spend:
            spend[k] += int(sp.get(k, 0))
spend['refined'] += int(eccb.get('mp_point_reads', 0))
out = {'phase': 792, 'gate': 'GATE-68',
       'subject': ('789 carried member: Gate-67 y at '
                   'eps = 2e-3 under 788 closure, '
                   'beta = 0.1363'),
       'verdict': verdict,
       'member_clauses_pass': member_ok,
       'instrument_clauses_pass': instrument_ok,
       'clauses': clauses,
       'gate_scope_worst': worst,
       'spend': spend,
       'spend_caps': {'audits': 200, 'screens': 25000,
                      'refined': 4000},
       'fence_start_unix': 1797015457.0662856,
       'assembled_unix': time.time()}
bank('p792_verdict.json', out)
print(f"[verdict] {verdict} worst={worst:+.17e} "
      f"member_ok={member_ok} "
      f"instrument_ok={instrument_ok} spend={spend}",
      flush=True)
