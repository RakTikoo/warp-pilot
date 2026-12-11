# PHASE 725 — THE NATIVE PLATEAU, WINDOW-MOVED — MEMO

Programme goals: (1) a working FTL drive; (2) a functional
wormhole; (3) the best subluminal record. This phase serves
goal (1)'s legality gate: phase 719's inherited-plateau family
re-run under phase 722's window-first discipline, because
719's F3 (entry 1738) left the two dials its own anatomy names
unsearched — the window dials (w_lo, w_hi, L*) never moved in
453 evaluations, and the exit-span width was fixed by
registration while the failure sat inside that exit span.

DESK: NO DATA CONTACT

## VERDICT

**F3 — DOES NOT CARRY AT THE LINEAGE GATE.**

ON THIS VERDICT THE INHERITED PLATEAU CLOSES under its
reopening terms: 719's reopening condition is discharged —
the window dials AND the exit width were genuinely exercised
(movement evidence below) — and the family still does not
defend at the gate. Verdict record: p725_verdict.json.

## WHAT THE SEARCH FOUND (the deciding figures)

The window-moved search came far closer than 719's frozen
search ever did, and the failure changed its nature:

- 719's best member (the campaign start): refined Tier M
  −4.209120487605144e-05, 50 bad points, all in the repayment
  span {10.75: 9, 11.25: 21, 11.75: 20} at both spacings.
- Stage W (window dials only, host frozen; 3 rounds, 28
  refined evaluations, ended on the stuck rule): Tier M
  improved to −1.3863475564971205e-05 at dials (w_lo 8.875,
  w_hi 10.25, L* 0.960135271206312, e_lo 0.75, e_hi 2.0) —
  the paying moves were w_lo −0.125 and e_lo −0.25; e_hi,
  w_hi and L* trials never won. The bad anatomy did not move
  at all: {10.75: 9, 11.25: 21, 11.75: 20}, 50 points, both
  spacings — the window dials buy margin, not completeness,
  at a frozen host.
- Stage F (full R^35 Powell, window coordinates first,
  screen-steered with refined cross-checks; 8,209 banked
  screen evaluations, 21 refined cross-checks: 15 accepts,
  6 rejects): the accepted Tier M path ran
  −2.1297908510731797e-08 → +2.0639219210347227e-07 → …
  → **+2.3472743749181854e-07**, and the SET anatomy
  CLEARED COMPLETELY: zero non-Type-I points at both
  spacings, zero at every named radius (8.0, 10.25, 10.75,
  11.25, 11.75, 12.25), Type-I fraction 1.0 / 1.0,
  set_worst +2.3472743749181854e-07, dense worst (nan-aware)
  +2.901757932329142e-07, tier_M_asis = tier_M.
- THE GATE STILL FAILS, on exactly one element: the DENSE
  companion's Type-I fraction is 0.9958441981747066, not
  1.0, so the dense classification remains REGISTERED-SET,
  not CONTINUUM-LEGAL, and the gate standard (Tier M > 0,
  Type-I 1.0 at both spacings, dense-clean, defended and
  defended_asis) is not met: defended = False. The margin
  is positive everywhere the SET reads and everywhere the
  dense scan's worst sits; what is missing is dense Type-I
  completeness — ~0.42% of significant dense points are
  non-Type-I, so the continuum cannot be certified from the
  dense companion. Obstruction kind (banked):
  family_room — the family's room as genuinely searched;
  the binding element is the dense companion, named here.
- The accepted member's window: (w_lo 10.35550735133397,
  w_hi 10.460920082508641, L* 0.9236967875165943,
  e_lo 1.853956891756058, e_hi 0.10000079003703938) — a
  narrow shelf (width ≈ 0.105) high in the window range,
  a long entry span, and the exit span driven to its
  registered floor (0.1). Nothing like the seed window
  (9.0, 10.25, 0.960135271206312, 1.0, 2.0).
- Stage F ended on its registered 40 h wall guard
  (end_reason WALL; the guard is consulted at round
  boundaries and at launch, per the mirrored 722 form —
  see flagged items). No Stage F round completed (rounds
  restart per launch; the VM reboot regime below saw to
  that), so the stuck rule never had three completed
  Stage F rounds to bite on; Stage W's stuck rule DID
  fire (stuck_rule_fired = True in the failure record, on
  Stage W's account).

## ENTRY CONTROLS

- EC-725-1 PASS at diff 0.0 throughout (J-725-3): 719's
  seed block (Tier M −3.315931304092421e-05; bad 99 / 100;
  seed α 1.319123923196905), the seed's β = 1 read
  (Tier M −6.656858272211085e-04; R −0.42392479865195803;
  B699 SEC min +1.0296171885212545e-04 at r = 9.0), and
  719's best-member block (Tier M −4.209120487605144e-05;
  the {10.75: 9, 11.25: 21, 11.75: 20} anatomy, 50 / 50;
  refined SEC −4.209120487605144e-05 at r = 10.7256185899)
  all reproduce exactly under the R^35 builder at the seed
  spans — the span-aware construction is 719's verbatim
  where the spans sit at (1.0, 2.0).
- EC-725-2 PASS: 719's best member quoted on both forms —
  screen score −1.031135e-04 (reproducing 719's banked
  screen row at diff 0.0; screen dense worst
  −8.96382640422507e-06) against refined Tier M
  −4.209120487605144e-05; the divergence
  (−6.102226400237995e-05) is banked in the entry block.
  Steering was on the refined form throughout, per the
  722 lesson.
- EC-725-3 FAIL (the gate): p725_gate_failure.json.

## DIAL-MOVEMENT EVIDENCE (the F3 licence)

- Stage W: all five dials evaluated off-incumbent in every
  one of the 3 rounds (no frozen dial in any round record);
  the incumbent itself moved twice (w_lo 9.0 → 8.875,
  e_lo 1.0 → 0.75).
- Stage F: 8,209 banked screen evaluations, of which 8,203
  have window coordinates different from the stage start
  (bank-computed, J-725-4). Banked per-dial ranges across
  the stage: w_lo [8.263424941853698, 11.493034],
  w_hi [8.631966, 11.461134872025642], L* [−0.6943372124834056,
  1.9603324806686941] (out-of-screen trials score as
  construction failures; the accepted path stays inside
  the registered geometry), e_lo [−1.4493338328632883,
  3.786734192292711], e_hi from below 0 to above 2 (full
  ranges in p725_gate_failure.json). The accepted member's
  dials (above) sit far from every start value, and the
  exit width e_hi was driven from 2.0 to its 0.1 floor.
  No round in either stage is a zero-movement incident.

## CAPS

Full audits 3 of 200 (the entry reads). Refined evaluations
≈ 53 of 4,000 (Stage W 28, Stage F cross-checks 21, entry
4). Screens 8,210 of 25,000. Campaign wall 152,453 s
(≈ 42.3 h, reboot downtime included) against the 96 h
fence. Float64 throughout; VM only.

## FLAGGED FOR PARENT RATIFICATION

- Elections E-725-1..E-725-7 as registered in
  work/p725_registration.md (span-aware R^35 builder with
  719's degeneracy screen carried and span floors 0.1 /
  a ≥ 1.0 / b ≤ 29.0; Stage W compass form, steps and
  floors as 722's; the gate standard carried from
  E-722-3; Stage F chunk/cross-check/round forms as
  722's; caps as charged).
- J-725-1: campaign start = 719's banked best member
  (not the seed); Stage F starts from Stage W's incumbent.
- J-725-2: six reporting radii — 722's five plus 11.75.
- J-725-3: entry tolerance set at diff 0.0 (met).
- J-725-4 (reporting only, search unchanged): with no
  Stage F round completed, the failure record's movement
  evidence is computed from the polish bank itself.
- INCIDENTS — the VM rebooted repeatedly through the
  campaign (Stage F alone was launched 20 times: 1 initial
  + 19 resumes after reboot kills, the first at ~04:23 UTC
  2026-12-09). Every kill found the fsync banks intact;
  no banked evaluation, cross-check or accepted step was
  lost — the accepted Tier M path is continuous across
  all 20 launches. Failed/killed runs are preserved in
  the logs (p725_stagef.log carries every launch).
- NOTE on the wall guard: Stage F's 40 h guard is
  consulted at round boundaries and at launch (722's form
  carried verbatim). Because reboots kept restarting
  rounds, the guard in fact fired at the first launch
  after the 40 h mark (screens 8,209) rather than at a
  round boundary. The end is the registered WALL end
  either way; flagged because the firing point is a
  property of the mirrored form under this reboot regime.
- NOTE on the result's shape: the phase's honest surprise
  is that the window-moved search cleared the SET anatomy
  entirely and turned every margin positive, failing only
  the dense companion's Type-I completeness (0.99584).
  That is a different wall from 719's repayment-span wall,
  and it is named here for the parent's routing — whether
  it is a family property or a search remainder is NOT
  decided by this phase's record: the stage ended on its
  wall guard with the accepted Tier M still creeping up
  (+2.3468e-07 → +2.3473e-07 over the last accepts) and
  the dense fraction's trajectory unmeasured as a
  steering target (the registered objective prices f_dense
  only through the screen's companion fractions). The
  closure above is the charge's F3 consequence and stands
  as charged; this note is the failure-anatomy the
  standing failure rule requires, not a reopening.

Records: phase725/results/ (entry block, seed/best quotes,
Stage W evals/rounds/outcome, Stage F polish bank,
crosschecks, state, outcome, gate failure, verdict);
registration and all drivers in phase725/work/.
NO ledger append was made.
