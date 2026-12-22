# Phase 1116 memo — THE STACKED-FEASIBILITY F17 FATTENING

Charge: ledger entry 2191. Caps 80 audits / 24,000 screens /
3,600 refined. **Verdict: F3 (construction branch). The
feasibility pose proved infeasible at batch 2 — the first
batch posed — and at every other batch. Nothing was
committed (dirty set empty); the fattened path does not
exist and is not banked; 1105's path and its QS record
28/28 stand untouched. Spend: 22 audits / 10,305 screens /
35 refined.**

## Stage 0 — all entry controls pass (14 / 890 / 28)

- EC-1116-PATH: 1105's path (156 writes) and QS record
  reproduced, max deviation 0.0, record holds 28/28.
- EC-1116-F17SET: the F17 set (5 triples, direction 17)
  and both C sets (18 at T = 12.6976; 5 at T = 15.872)
  reproduced set-equal to 1105's banked sets; the frozen
  qs_mm quintet matches.
- EC-1116-CENSUS: 18 families; touch sets as registered
  (batch 1 POSE 14 / SWEEP 28; batch 2 POSE 7 / SWEEP 12;
  batch 3 POSE 5 / SWEEP 9; repair POSE 14 / SWEEP 15,
  derived live); the 1092 family amplitude exactly 0.0 at
  β = 1.04077 and exactly 1.0 at β = 1.25.
- EC-1116-T15.872 / T12.6976: both probes reproduced on
  1105's path; T = 15.872's kill set equals C's banked 5;
  T = 12.6976's classified D 0 / E 0 / F17 5 / C 18 /
  other 0, set-equal to F17 ∪ C.
- EC-1116-ECB: DEV share exactly 1.0 in all three forms
  (telescoping, leave-one-out, DEV-alone) at all 5
  points; the FULL im quintet EQUALS 1104's values
  exactly (0.06370889443051454 / 0.08903076157953185 /
  0.1156531321351603 / 0.11186484044990945 /
  0.08255845535134973) — stronger than the registered
  comparison bar.
- EC-1116-1114B1: 1114's batch-1 landing reproduced from
  its construction record — on 1114's working path, all
  84 (28 β × 3 radii) reads green, minimum slack of
  mm_dir17 over M* = +0.02518.
- EC-1116-1114B2: 1114's batch-2 break reproduced exactly
  (n_bad 21/21/18/9 and mm_dir17 to the last digit at
  β = 1.08/1.09/1.1/1.125). The filed anatomy is
  decisive: at all four instants the bad directions are
  EXACTLY the mm_ec < 0 directions, with zero Type-I
  involvement (no typeI-false, no im > 0, no D3 < 0) —
  the correction-stage damage was pure margin
  negativity, the family the feasibility LP constrains.

## Stage 1a — the lift model (0 audits / 35 screens / 0 refined; its ECB reads were charged at stage 0)

IC-L1/L2 pass at 0.0 at all five points. λ* and M*
reproduce 1114's table exactly: λ* = 0.96875 / 0.9375 /
0.9375 / 0.9375 / 0.96875; M* = 8.029275183724527e-06 /
8.216232059268042e-06 / 8.10248206770801e-06 /
1.0425211172386046e-05 / 9.973684879863452e-06.

Floors at the five attaining points, before (and, since
nothing committed, after — identical): frozen mm
3.8891801671165675e-06 / 3.851358777781895e-06 /
3.79803846923813e-06 / 4.886817737055959e-06 /
4.831003613683859e-06 against floors M* above.

## Stage 1b — the feasibility construction, in order

Every preliminary (anchor) solve was exact at its own
instant (residual 0, scan-accepted, width 0.006) — the
anchors are not the problem. Every LP round at every
batch behaved identically: **the first-order model
reported the stacked system feasible (predicted
least-violation exactly 0.0) with the optimum at the
trust-box corner (θ_max 100.0–173.5), and the true read
at the proposed state was non-finite or far worse.**
No round at any batch produced a readable improving
state; no acceptance ever passed; no writes committed.

- **Batch 2 (posed first, r = 23.850973929).** Anchor
  violation V0 = 26.0012, concentrated at one sweep
  instant: at β = 1.08 (ramp s = 0.1) all 26 directions
  bad, mm_dir17 = −0.0011623. (This phase's anchor
  differs from 1114's — different registered search
  seed — and its damage is cleaner: one instant, not
  three.) LP round 0: predicted violation 0.0; true V
  = +∞ at step fractions 1.0, 0.5, 0.25 AND 0.125 —
  the proposed state is singular along the whole
  segment from the anchor. Reverted; final acceptance
  on the anchor fails (shortfall 26.0012). NOT LANDED.
- **Repair batch (trigger fired: batch 2 unlanded).**
  The repair's own anchor is exact at β_j = 1.20. The
  JOINT anchor (batch-2 + repair writes stacked) reads
  V0 = +∞: at β = 1.06/1.0625/1.07 all 26 directions
  bad (mm_dir17 −0.00067/−0.00127/−0.00453), at
  β = 1.08 mm_dir17 = −22.67 (near-singular), at
  β ≥ 1.09 the reads are non-finite. No linearisation
  exists at a non-finite anchor; rounds were skipped
  by rule; the final acceptance fails (shortfall
  424.68). **The two exact anchors do not compose —
  stacked, they are jointly singular across the whole
  overlap window.** NOT LANDED.
- **Batch 1 (the three u = 0.3 radii).** V0 = 204.05:
  this phase's anchor breaks all 26 directions at
  β = 1.0 and β = 1.005 at all three radii (mm_dir17
  ≈ −0.0095) — the segment foot (s(1.0) ≈ 0.185) is
  live at the base instant, the same address as 1112's
  record break. 1114's batch-1 anchor (different seed)
  was tame at the foot and landed in the exact form;
  anchor quality at the foot is seed-dependent, and
  the feasibility form's repair mechanism is the LP —
  LP round 0: predicted 0.0, true V = 1134.0 (5.6×
  worse than the anchor). Reverted. NOT LANDED.
- **Batch 3 (skip rule: not skipped — its skip-check
  acceptance fails on the clean path, as registered).**
  V0 = 26.0003 (damage at β = 1.125, s ≈ 0.087:
  mm_dir17 = −0.00032, n_bad 26). LP round 0:
  predicted 0.0, true V = +∞ at all step fractions.
  NOT LANDED.

Disposition: **short**, dirty set **[]** (float-exact:
the working path's spec equals 1105's banked spec).
Stages 2 and 3 did not run (no landing): the probe
record files the skip; the QS record files the refusal.
Cluster C as read at stage 0: 18 triples at
T = 12.6976, 5 at T = 15.872, set-equal to the banked
sets; PROMOTED did not fire and was not acted on.

## The anatomy — the stacked-feasibility form is the wall

Three facts, all on deciding reads:

1. **The first-order model has no usable validity
   radius at production jet scales.** Four independent
   solves (batch 2, repair, batch 1, batch 3) each
   produced an LP optimum the model scored as exactly
   feasible, and each true state was singular or far
   worse — at step fractions down to 1/8 of the step.
   This is 1113's kill-test signature ("a variation-
   blind first-order LP has no usable validity radius
   at production jet scales") confirmed for the
   feasibility form, with the margin rows and the
   β-global pose both present. The DEV-carried response
   the LP must steer is a product channel (β̇·v_S);
   its jet response at the scales the floors demand
   (θ ~ 10²) is not first-order.
2. **The anchors do not compose.** Two individually
   exact anchor write-sets, stacked across overlapping
   segments, are jointly singular at every shared
   instant. Any future form at this address must build
   the writes jointly from the start (1114's batch-1
   joint solve is the one demonstrated success of that
   kind) — it cannot assemble per-instant solutions.
3. **Anchor quality at a segment foot is
   seed-dependent** (1114's batch-1 anchor landed;
   this phase's, same construction, different seed,
   breaks all directions at the foot). A form that
   cannot repair its anchor cannot rely on anchor luck.

Per the registration's anti-loop note: the fattening
at r = 23.850973929 has now been posed in three
construction forms — 1112's single-instant exact pose
(broke the QS record at β = 1.0), 1114's β-global exact
stacked pose (batch 1 landed; batch 2 died in the
correction stage), and 1116's stacked feasibility
(died at the LP step at every batch, batch 2 first).
**The fattening genus at this address is CLOSED.** The
alternative attack named since 1090 — the schedule
re-timing genus — is priced below. What survives:
batch 1's radii remain landable in 1114's exact form
(EC-1116-1114B1 stands), but the rung needs all of F17,
and F17's binding radius is the closed one. The
standing path remains 1105's; T* ≤ 12.6976 modulo
F17 ∪ C, unchanged.

## Incidents

- **I-1116-1 (run 1 crash; sentinel repair).** Batch
  2's LP round-0 proposal was singular, and the
  unguarded pose read raised LinAlgError, killing the
  run before the round was filed. Repair (no bar,
  floor, objective or scale changed): non-finite reads
  are now sentinel records at every read site
  (jet_margins, the TD-route margin reads, the FD
  rules treat non-finite as missing, im/D3 rows omit
  on a non-finite base exactly as mm rows already
  did); a state with a non-finite pose read scores
  V = +∞; an LP step that lands non-finite is halved
  toward the round's base state (fractions 1/2, 1/4,
  1/8 — a safeguard for unreadable proposals only;
  finite worsening still follows the registered
  revert-and-stop rule). Precedent: I-1113-1.
- **I-1116-2 (run 2 crash; the repair's anchor).** The
  repair's joint anchor read V0 = +∞ and the run then
  crashed in the TD statistic read inside the final
  acceptance (the one unguarded read site left).
  Repair: the statistic read carries the same sentinel
  (a singular event point reads as bad), and a batch
  whose anchor is non-finite skips its LP rounds by
  rule (no linearisation exists there) and goes to
  its final acceptance. Run 3 completed the phase
  with no further incident; both earlier runs' banked
  state (stage 0, lift model, margins-before, all
  searches) was reused deterministically.
- **I-1116-3 (envelope note, no action).** The
  registration's section-5 projection (~90 audits /
  ~34,900 screens / ~3,950 refined for the full
  programme) exceeded the caps and the priority rule
  was registered for that case. Actual spend came in
  at 22 / 10,305 / 35 — the construction died at
  round 0 of every batch, so the tension never bound
  and no stage was guard-stopped.

## The schedule re-timing genus — priced (the successor attack)

Named since 1090, never priced. The DEV carrier is
the schedule's own channel: the live term at a setter
event is β̇(u)·v_S. Re-timing keeps the β-space path
(1105's, unchanged) and reshapes β(t) so that β̇ ≈ 0
at the F17 events' β values — dwell-shaped schedules
with dwell centres at β ∈ {1.04077, 1.125, 1.17064} —
attacking the defect term itself rather than the
geometry. Posed as a scoping phase in kill-test form
(the kill-test discipline: the campaign charges only
on a pass):

- Stage 0 (controls): 1105's path + the five events'
  TD statistics and DEV attribution under the standing
  schedule, reproduced (ECB-priced, 70 screens):
  ~6 audits / 900 screens / 30 refined.
- Kill-test: the dwell family at T = 12.6976 (four
  dwell shapes: β̇ zeroed at the three dwell centres,
  smooth joins, two dwell widths × two join orders);
  the five events read per shape (~2 screens per event
  read) with full DEV attribution (70 screens) on each
  shape; bar: every F17 event's defect falls below its
  Type-I break threshold with the attribution showing
  DEV collapsed and no successor carrier above
  threshold. ~10 audits / 2,500 screens / 300 refined.
- Scoping total: **~16 audits / 3,400 screens / 330
  refined.** On a pass, the campaign (T descent on the
  re-timed schedule, rung probes at the standing rate
  ~7 audits / ~400 screens per rung, then the QS
  re-verification) prices on the scoping memo. On a
  failure, the pose line's remaining named genus is
  exhausted at this address and the descent rests at
  T* ≤ 12.6976 modulo F17 ∪ C.

## Deliverables

p1116_registration.md (the inequality form and the
repair trigger on its face), this memo,
p1116_verdict.json (F3, construction branch),
p1116_stage0.json, p1116_liftmodel.json,
p1116_envelope.json, p1116_construction.json,
p1116_probes.json (skipped, as registered),
p1116_qs_record.json (refused, as registered),
p1116_spend.jsonl + p1116_spend_qs.json (the append-
only spend record and its QS mirror). No fattened
path file: the banking rule was not met.
