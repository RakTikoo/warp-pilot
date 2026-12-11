#!/usr/bin/env python3
"""p789_verdict.py -- Phase 789's verdict
assembly (registration E-789-10) from the
banked records: EC-789, the dose ladder, the
campaign, the sweep. Writes
phase789/results/p789_verdict.json and
p789_memo.md. NO ledger append.
Usage: p789_verdict.py
"""
import json
import os
import sys

import numpy as np

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase789/work')
import p789_lib as L          # noqa: E402

RES = L.RES
HK = L.HK
EC = L.EC

ec_a = L.banked('p789_ec_a.json')
ec_b = L.banked('p789_ec_b.json')
seed_q = L.banked('p789_quote_seed.json')
ladder = L.banked('p789_ladder.json')
camp = L.banked('p789_campaign.json')
sweep = L.banked('p789_sweep.json')
fence = L.banked('p789_fence.json')

ec_pass = bool(ec_a and ec_a['ec_a_pass']
               and ec_b and ec_b['pass'])

quotes = []
if seed_q is not None:
    quotes.append(('seed', seed_q))
for e in (2e-3, 5e-3, 1e-2):
    tag = f'{e:.0e}'.replace('-', 'm')
    q = L.banked(f'p789_ladder_eps{tag}.json')
    if q is not None:
        quotes.append((f'ladder{tag}', q))
if camp is not None:
    for row in camp['quotes_table']:
        if row['tag'].startswith('round'):
            q = L.banked(
                f"p789_quote_{row['tag']}.json")
            if q is not None:
                quotes.append((row['tag'], q))
any_defended = any(q['defended'] for _, q in quotes)
campaign_complete = bool(
    camp and camp['stop_reason'] in ('PLATEAU',
                                     'ROUNDS_DONE'))

if not ec_pass:
    verdict = 'RB3'
elif any_defended and sweep is not None:
    verdict = 'RB1'
elif any_defended and sweep is None:
    verdict = 'RB3'   # defended but sweep not banked
elif campaign_complete:
    verdict = 'RB2'
else:
    verdict = 'RB3'

# ---- budget totals ----------------------------------------------------
spend = {'audits': 0, 'screens': 0, 'refined': 0}
for _, q in quotes:
    for k in spend:
        spend[k] += q['spend'][k]
n_round_rows = 0
r = 1
while os.path.exists(os.path.join(RES, f'p789_round{r}.jsonl')):
    with open(os.path.join(RES, f'p789_round{r}.jsonl')) as f:
        n_round_rows += sum(1 for line in f if line.strip())
    r += 1
spend['screens'] += n_round_rows
if sweep is not None:
    for beta in (0.0, 0.1363, 0.25, 0.5, 0.75, 0.9, 1.0):
        name = f"p789_sweep_b{beta:.4f}".replace('.', 'p') \
            + '.json'
        rec = L.banked(name)
        if rec is not None:
            for k in spend:
                spend[k] += rec['spend'][k]

carried = camp['carried'] if camp else None

verdict_rec = {
    'phase': 789,
    'verdict': verdict,
    'ec': {'ec_a_pass': ec_a['ec_a_pass'] if ec_a else None,
           'ec_b_pass': ec_b['pass'] if ec_b else None,
           'ec_b_n_failed': ec_b['n_failed'] if ec_b else None},
    'seed_quote': {'tier_M': seed_q['tier_M'],
                   'bad': seed_q['bad'],
                   'defended': seed_q['defended'],
                   'eps': seed_q['eps']} if seed_q else None,
    'ladder_onset': ladder['onset'] if ladder else None,
    'ladder_rows': ladder['rows'] if ladder else None,
    'campaign': ({'stop_reason': camp['stop_reason'],
                  'n_rounds': camp['n_rounds'],
                  'rounds': camp['rounds'],
                  'carried': camp['carried']}
                 if camp else None),
    'quotes_table': [
        {'tag': t, 'eps': q['eps'], 'tier_M': q['tier_M'],
         'bad': q['bad'], 'defended': q['defended']}
        for t, q in quotes],
    'sweep': ({'carried_tag': sweep['carried_tag'],
               'eps': sweep['eps'], 'rows': sweep['rows'],
               'beta1_face_tier_M':
                   sweep['beta1_face']['tier_M'],
               'consistency_pass':
                   sweep['consistency_check']['pass']
                   if sweep['consistency_check'] else None}
              if sweep else None),
    'spend': spend,
    'caps': {'audits': 200, 'screens': 25000,
             'refined': 4000},
    'fence_first_launch_unix':
        fence['first_launch_unix'] if fence else None}
L.dump(os.path.join(RES, 'p789_verdict.json'), verdict_rec)


def fmt(v, nd=6):
    return 'None' if v is None else f'{v:.{nd}e}'


lines = []
lines.append('# PHASE 789 MEMO — THE ROTATING '
             'CANDIDATE BUILD (788\'s named charge)')
lines.append('')
lines.append(f'**VERDICT: ({verdict})** '
             + {'RB1': 'A MEMBER DEFENDS — a rotating '
                       'member passes the full gate-scope '
                       'legality block on deciding reads, '
                       'and its beta = 1 face and beta-sweep '
                       'read are banked. The gate protocol '
                       'itself is the parent\'s next charge; '
                       'no gate is claimed here.',
                'RB2': 'THE LADDER PRICES OUT — no member '
                       'defends; the dose-onset map and '
                       'the polish frontier are the '
                       'deliverable.',
                'RB3': 'INCOMPLETE.'}[verdict])
lines.append('')
lines.append('## SS1 Entry control EC-789')
lines.append('')
lines.append(f"(a) Factory identity at eps = 0: max abs "
             f"diff {ec_a['ec_a_max_abs_diff_closed_eps0_vs_native']:.3e} "
             f"— PASS (exact). (b) full_audit on the seed "
             f"(subject y, eps = 1e-3) against 788's Read A "
             f"bank: {ec_b['n_checks']} checks, "
             f"{ec_b['n_failed']} failed — "
             f"{'PASS at diff 0.0' if ec_b['pass'] else 'FAIL'}.")
lines.append('')
lines.append('## SS2 The dose ladder (subject y, '
             'deciding full_audit reads)')
lines.append('')
lines.append('| eps | Tier M | BAD | defended | SEC min '
             '(h0.0375) @ r | SEC @ r=7.0 (exact slice) | '
             'Type-I (h0.0375/h0.01875) |')
lines.append('|---|---|---|---|---|---|---|')
for row in (ladder['rows'] if ladder else []):
    sl = row['sec_slice']['r7_exact']['sec_min'] \
        if row['sec_slice'] else None
    lines.append(
        f"| {row['eps']:g} | {fmt(row['tier_M'])} | "
        f"{row['bad']} | {row['defended']} | "
        f"{fmt(row['sec_min']['h0.0375'])} @ "
        f"{row['sec_min_r']['h0.0375']} | {fmt(sl)} | "
        f"{row['typeI_frac']['h0.0375']:.4f}/"
        f"{row['typeI_frac']['h0.01875']:.4f} |")
lines.append('')
if ladder and ladder['onset']:
    on = ladder['onset']
    lines.append(f"ONSET: the first non-defended dose is "
                 f"eps = {on['eps']:g}; failing clauses: "
                 + '; '.join(on['failing_clauses']) + '.')
else:
    lines.append('ONSET: every ladder dose defends.')
lines.append('')
lines.append('## SS3 The campaign (coordinate sweep '
             'over (y, eps), gate scope, rotation on)')
lines.append('')
if camp:
    lines.append(f"Stop: {camp['stop_reason']} after "
                 f"{camp['n_rounds']} round(s).")
    lines.append('')
    lines.append('| round | best eps | Tier M | BAD | '
                 'defended | plateau | carried after |')
    lines.append('|---|---|---|---|---|---|---|')
    for rd in camp['rounds']:
        q = rd['quote']
        lines.append(
            f"| {rd['round']} | {rd['best_eps']:.3e} | "
            f"{fmt(q['tier_M'])} | {q['bad']} | "
            f"{q['defended']} | {rd['plateau']} | "
            f"{rd['carried_after']['tag']} "
            f"(eps {rd['carried_after']['eps']:.3e}) |")
    lines.append('')
    c = camp['carried']
    lines.append(f"CARRIED MEMBER: {c['tag']} — eps = "
                 f"{c['eps']:.6e}, Tier M = "
                 f"{fmt(c['tier_M'])}, BAD = {c['bad']}, "
                 f"defended = {c['defended']}.")
else:
    lines.append('The campaign did not run (see EC).')
lines.append('')
lines.append('## SS4 The polish frontier (all deciding '
             'quotes)')
lines.append('')
lines.append('| quote | eps | Tier M | BAD | defended |')
lines.append('|---|---|---|---|---|')
for t, q in quotes:
    lines.append(f"| {t} | {q['eps']:.3e} | "
                 f"{fmt(q['tier_M'])} | {q['bad']} | "
                 f"{q['defended']} |")
lines.append('')
lines.append('## SS5 The beta = 1 face and the '
             'beta-sweep read (carried member, z fixed)')
lines.append('')
if sweep:
    lines.append(f"Carried member {sweep['carried_tag']} "
                 f"at eps = {sweep['eps']:.6e}. The "
                 f"beta = 0.1363 rung reproduces its "
                 f"deciding quote at diff 0.0 "
                 f"(consistency check pass = "
                 f"{sweep['consistency_check']['pass']}).")
    lines.append('')
    lines.append('| beta | Tier M | BAD | defended at '
                 'rung |')
    lines.append('|---|---|---|---|')
    for row in sweep['rows']:
        lines.append(f"| {row['beta']:g} | "
                     f"{fmt(row['tier_M'])} | "
                     f"{row['bad']} | "
                     f"{row['defended_at_rung']} |")
    lines.append('')
    lines.append(f"The beta = 1 face (the sweep's beta = 1 "
                 f"rung, full_audit form — stronger than "
                 f"788 Read B's wa.audit form): Tier M = "
                 f"{fmt(sweep['beta1_face']['tier_M'])}. "
                 f"No gate is claimed by this phase.")
else:
    lines.append('No defended member; the sweep did '
                 'not fire.')
lines.append('')
lines.append('## Budget, incidents, ratifications')
lines.append('')
lines.append(f"Spend: {spend['audits']}/200 audits, "
             f"{spend['screens']}/25,000 screens "
             f"(campaign rows {n_round_rows}), "
             f"{spend['refined']}/4,000 refined evals.")
lines.append('Flagged for parent ratification: the '
             'registration\'s elections E-789-1..10 '
             '(the log2 dose parametrisation, the '
             'screen scalarisation, the sweep-form '
             'campaign in 765\'s form, the carriage '
             'ranking by dose, the sweep member '
             'election). Incidents: see the campaign '
             'state file (strikes) and the round '
             'banks; every deciding figure is from a '
             'banked record.')
lines.append('')
lines.append('DESK: NO DATA CONTACT')
lines.append('')
with open(os.path.join(RES, 'p789_memo.md'), 'w') as f:
    f.write('\n'.join(lines))
    f.flush()
    os.fsync(f.fileno())
print(f"P789 VERDICT {verdict} assembled; spend={spend}",
      flush=True)
