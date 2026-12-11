# PHASE 789 MEMO — THE ROTATING CANDIDATE BUILD (788's named charge)

**VERDICT: (RB1)** A MEMBER DEFENDS — a rotating member passes the full gate-scope legality block on deciding reads, and its beta = 1 face and beta-sweep read are banked. The gate protocol itself is the parent's next charge; no gate is claimed here.

## SS1 Entry control EC-789

(a) Factory identity at eps = 0: max abs diff 0.000e+00 — PASS (exact). (b) full_audit on the seed (subject y, eps = 1e-3) against 788's Read A bank: 47 checks, 0 failed — PASS at diff 0.0.

## SS2 The dose ladder (subject y, deciding full_audit reads)

| eps | Tier M | BAD | defended | SEC min (h0.0375) @ r | SEC @ r=7.0 (exact slice) | Type-I (h0.0375/h0.01875) |
|---|---|---|---|---|---|---|
| 0.001 | 2.305559e-07 | 0 | True | 2.728113e-07 @ 3.5 | 2.867582e-05 | 1.0000/1.0000 |
| 0.002 | 1.827752e-07 | 0 | True | 2.099332e-07 @ 27.000000000000004 | 2.304892e-05 | 1.0000/1.0000 |
| 0.005 | -1.966380e-05 | 110 | False | -1.956674e-05 @ 9.0 | -3.427982e-06 | 0.9559/0.9559 |
| 0.01 | -3.345458e-06 | 624 | False | -3.303802e-06 @ 7.0 | -3.303802e-06 | 0.7500/0.7500 |

ONSET: the first non-defended dose is eps = 0.005; failing clauses: h0.0375: typeI_frac 0.9559294871794872; h0.0375: sec min -1.956674e-05 @ r=9.0; h0.0375: floor clause -1598.0294; h0.0375: shell sampled NEC min <= 0; h0.01875: typeI_frac 0.9559294871794872; h0.01875: sec min -1.966380e-05 @ r=9.0; h0.01875: floor clause -1633.6745; h0.01875: shell sampled NEC min <= 0; second path sign disagreement.

## SS3 The campaign (coordinate sweep over (y, eps), gate scope, rotation on)

Stop: ROUNDS_DONE after 5 round(s).

| round | best eps | Tier M | BAD | defended | plateau | carried after |
|---|---|---|---|---|---|---|
| 1 | 1.250e-04 | 6.033961e-07 | 0 | True | False | ladder2em03 (eps 2.000e-03) |
| 2 | 1.250e-04 | 4.835102e-07 | 0 | True | False | ladder2em03 (eps 2.000e-03) |
| 3 | 1.250e-04 | 6.033961e-07 | 0 | True | False | ladder2em03 (eps 2.000e-03) |
| 4 | 1.250e-04 | 4.835102e-07 | 0 | True | False | ladder2em03 (eps 2.000e-03) |
| 5 | 1.250e-04 | 6.033961e-07 | 0 | True | False | ladder2em03 (eps 2.000e-03) |

CARRIED MEMBER: ladder2em03 — eps = 2.000000e-03, Tier M = 1.827752e-07, BAD = 0, defended = True.

## SS4 The polish frontier (all deciding quotes)

| quote | eps | Tier M | BAD | defended |
|---|---|---|---|---|
| seed | 1.000e-03 | 2.305559e-07 | 0 | True |
| ladder2em03 | 2.000e-03 | 1.827752e-07 | 0 | True |
| ladder5em03 | 5.000e-03 | -1.966380e-05 | 110 | False |
| ladder1em02 | 1.000e-02 | -3.345458e-06 | 624 | False |
| round1 | 1.250e-04 | 6.033961e-07 | 0 | True |
| round2 | 1.250e-04 | 4.835102e-07 | 0 | True |

## SS5 The beta = 1 face and the beta-sweep read (carried member, z fixed)

Carried member ladder2em03 at eps = 2.000000e-03. The beta = 0.1363 rung reproduces its deciding quote at diff 0.0 (consistency check pass = True).

| beta | Tier M | BAD | defended at rung |
|---|---|---|---|
| 0 | 3.143900e-07 | 0 | True |
| 0.1363 | 1.827752e-07 | 0 | True |
| 0.25 | -7.478791e-05 | 1043 | False |
| 0.5 | -1.743402e-04 | 2057 | False |
| 0.75 | -2.902881e-04 | 2392 | False |
| 0.9 | -3.917098e-04 | 2399 | False |
| 1 | -4.125380e-04 | 2410 | False |

The beta = 1 face (the sweep's beta = 1 rung, full_audit form — stronger than 788 Read B's wa.audit form): Tier M = -4.125380e-04. No gate is claimed by this phase.

## Budget, incidents, ratifications

Spend: 52/200 audits, 744/25,000 screens (campaign rows 738), 26/4,000 refined evals.
Flagged for parent ratification: the registration's elections E-789-1..10 (the log2 dose parametrisation, the screen scalarisation, the sweep-form campaign in 765's form, the carriage ranking by dose, the sweep member election). Incidents: see SS6; every deciding figure is from a banked record.

## SS6 Coordinator's notes (from the banks)

I-789-1 (incident, banked as p789_incident_restart.json): a runtime restart killed the campaign process mid-round-4 (115 of its rows banked). The relaunch resumed from the fsync banks by deterministic replay — round 4 completed at 149 rows with its trajectory unchanged, no banked read lost, no evaluation re-paid. Two pre-campaign driver defects were caught and fixed before any deciding read of theirs was used: an import-order failure at the entry driver's first launch (no read banked), and a KeyError in the signature reduction at the campaign's first launch (no round banked; the fix was verified against the banked seed quote before relaunch).

THE ONSET, PRECISELY: the SEC value at r = 7.0 exactly (the ladder's slice) runs +2.304892009239168e-05 at eps = 2e-3, -3.4279822573502654e-06 at eps = 5e-3, -3.30380203900197e-06 at eps = 1e-2 — the SEC-at-7.0 onset sits between 2e-3 and 5e-3. At 5e-3 the binding SEC minimum is deeper at r = 9.0 (-1.9663802014407473e-05, Tier M); at 1e-2 the r = 7.0 value IS the minimum (reproducing 788 Read C's -3.3038e-06 at h0.0375). At the defended doses the worst margin is DEC at r = 27, the subject's own address, at both 1e-3 (2.3056e-07) and 2e-3 (1.8278e-07).

THE CAMPAIGN'S SHAPE: every round's incumbent collapsed the dose to eps = 1.25e-04 (w displacement -3 to -4 from every seed) — at screen scope, margin is bought by reducing rotation faster than any y move buys it back at fixed dose, and no round's y-polish at eps = 2e-3 held a defended quote above the ladder's own. The sweep is deterministic, so the rounds form an exact 2-cycle: odd rounds reproduce the round-1 endpoint bit-for-bit (Tier M 6.033961e-07) and even rounds the round-2 endpoint (4.835102e-07); rounds 3-5 spent no new audits (their quotes were reused by bit-identity). MOVEMENT EVIDENCE IS COMPLETE: all 31 coordinates were evaluated in every round (145-148 probes + row 0 per round); y0 received its full 6 probes including the +/-1% relative pair in every round and never moved — 765's saturation, confirmed at campaign scope, not a starvation artefact. THE FRONTIER'S TRADE, ON THE FACE: the low-dose polished members defend with the campaign's best margins (6.03e-07 / 4.84e-07) but their floor clause is their tight leg (worst_over_floor 3.94/3.93 and 4.51/4.53, against the seed's 18.77/19.22 and the carried member's 14.88/15.30) — polish bought margin with floor. The carried member (subject y, eps = 2e-3) is a ladder quote decided by full_audit, not a screen artefact: the screen's h0.0375 figure reproduced its deciding quote's screen-spacing worst exactly, as it did the seed's (campaign round-1 rows 0-1).

THE CARRIED MEMBER'S PATH: defended at beta = 0 (Tier M +3.143900241046519e-07, SEC at r = 3.5) and at the gate rung, first failing at beta = 0.25 (SEC -7.47879114767253e-05 at r = 10.25, Type-I 0.574). Its beta = 1 face (Tier M -4.1253800277616187e-04, SEC at r = 12.25, Type-I 0.0267) sits beside 788 Read B's eps = 1e-3 closed read (-4.390936e-04 at the same address): the binder and its address are the subject's own light-speed disease, rotation's increment small against it, as 788 measured. The member is a gate-scope defended rotating candidate whose sweep is priced; it is not beta = 1-legal, and NO GATE IS CLAIMED — the gate protocol is the parent's next charge under RB1.

DESK: NO DATA CONTACT
