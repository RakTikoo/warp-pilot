# Phase 1215 — Memo (POSE LINE)

## Charge
THE PER-CENTRE INTERIOR CAMPAIGN KILL-TEST AT THE TEST CENTRE
24.2066185899: can the test centre's interior bad states (its share of
the 1207 record state's banked 12-state mp set) be cured at mp strength
with the record state's guards held? Kill-test depth first (entry 2104):
stage-0 anatomy + form control + reach check + ONE bounded block-DE
tranche (anchor knots only, interiors in the objective from eval 1);
stage 1 only on a gate pass (≥1 interior state removed at mp on
verification, guards held).

## Two readings stated on the face (from the registration)
- GUARD READING: the registered guards pin the seed's counts (slice
  joint 52 = test 28 / neighbour 24, core_bad 20), and a cured interior
  state IS one of those counted states. The counts are therefore read
  as: no guard quantity worsens, no new bad state appears anywhere,
  the neighbour slice stays exactly 24, and the only bad keys a
  candidate may remove are the six test-centre interior states. This
  is the only reading under which the registered K1 bar (interiors 0,
  guards held) is satisfiable at all.
- ACCOUNTING DISPOSITION: entry controls are charged OUTSIDE the
  stage-0 sub-cap. EC-RECORD's interiors mp read alone is 2,652
  refined, which exceeds the sub-cap's 1,200-refined axis, so the
  sub-cap cannot cover the ECs as registered; it covers stage 0
  proper. The phase caps {40 / 120,000 / 6,000} bind every charge.

## Entry controls — BOTH PASS, deciding reads exact
- EC-PARITY: joint 46 (test 22 / neighbour 24), centre_bad 0,
  core_bad 22, bad keys exact vs phase1177's banked final eval,
  footprint TD 0/300.
- EC-RECORD (the 1207 record state, from p1207_solve.json
  final_state): joint 52 (28 / 24), centre_bad 0, core_bad 20, score
  diff 0.0 (bar |diff| ≤ 1e-9 per A-1166-1), cure depths
  +602.9287075777888 / +100.34253474831665 at diff 0.0, survivors
  exact vs the 1207 verification record, footprint TD 0/300, offsets
  TD 40 with bad keys exact, interiors mp 12/102 with bad keys exact
  (test share 6, neighbour share 6), flank mp min margin
  +2.2366671446669317e-05 exact.
- EC spend {3 audits / 1,595 screens / 2,678 refined}.

## Stage 0
### Anatomy of the 12 interior states (mp, true-frame adjudication route)
Every one of the 12 states is bad in ALL 26 directions at mp, and
every direction is Type-I at mp (26/26 per state) — a broad, deep
energy-condition failure, not a Type-I/frame artefact and not a
hairline (no D3n-sign or definedness ambiguity anywhere; depths are
O(10³)). Binding legs and mp min margins:

| state | min_mm (mp) | binding leg |
|---|---|---|
| 1.0 \| 24.2057783482 (test L) | −5712.73 | dec (26/26) |
| 1.025 \| 24.2057783482 | −3594.65 | dec (26/26) |
| 1.045 \| 24.2057783482 | −4846.44 | dec (26/26) |
| 1.0 \| 24.2074588316 (test R) | −5073.30 | sec (26/26) |
| 1.025 \| 24.2074588316 | −4270.29 | dec (26/26) |
| 1.045 \| 24.2074588316 | −3179.81 | dec (26/26) |
| 1.0 \| 24.2087783482 (neigh L) | −7324.81 | dec (26/26) |
| 1.025 \| 24.2087783482 | −3153.34 | sec (26/26) |
| 1.045 \| 24.2087783482 | −3115.08 | sec (26/26) |
| 1.0 \| 24.2104588316 (neigh R) | −1310.50 | sec (26/26) |
| 1.025 \| 24.2104588316 | −2997.36 | dec (26/26) |
| 1.045 \| 24.2104588316 | −1005.44 | dec (26/26) |

DEC binds at 8 of 12 states, SEC at 4; NEC/WEC never bind (they sit
above the binding leg in every worst direction). The worst state
overall (−7324.81) reproduces the banked 1207 worst_mp_mm
(−7324.80752078866) — the two mp routes (mp_states_pj at EC,
mp_anatomy_pj here) agree on the bad set exactly (cross-path check
True; no incident).

### Form control — PASS
Union seed read (63 radii × 11 betas): joint 52 (28/24), centre 0,
core 20, footprint jet 0, cure depths diff 0.0, and the interior
disease is fully visible at search strength (test 6 states / 156
dirs bad at jet strength). The kill-test's search proxy sees the
target.

### Reach check (entry 2261) — PASS
Segment-jet reach is nonzero at every bad interior radius at every
anchor beta; the solve's variables reach all six test states (and the
neighbour pair). No acceptance state is out of reach in this form.

### Tranche — 280 evals, interiors in the objective from eval 1
Block-DE in the standing segment genus (47 vars/knot) over the three
anchor knots (β = 1.0, 1.025, 1.045; 93/93/94 evals), 17,640 screens
charged once up front. Outcome:
- 125 of 280 evals pass every count-based guard condition (joint
  ≤ 52, test ≤ 28, neighbour = 24, centre 0, footprint 0, cures at
  floors). ALL 125 read the interior count and direction count
  EXACTLY at the seed's values: 6 states / 156 dirs. Their worst-jet
  interior depth range [−6059.98, −5664.19] brackets the seed's
  −5712.73 — no material depth movement either.
- Exactly ONE eval in 280 moved the interiors at all: eval 97
  (knot β=1.025) reached 5 states / 130 dirs — at joint 58 /
  bad_test_slice 34, i.e. it bought the one state with SIX new bad
  slice states (core_bad 19: a relocation onto other radii, the
  pattern of 1195/1198), guard-breaking under any reading.
- Cure depths never fell below the registered floors in any
  count-guard-passing eval (cures_ok held throughout the guard set);
  the footprint broke in exactly 1 eval of 280.

### Incident I-1215-1 (driver defect, no deciding read affected)
search_guard_held() compared each eval's UNION-radii bad-key set
(63 radii) against the seed's JOINT-radii (34) slice bad keys, so the
no-new-keys subset test failed for every eval — including the seed's
own block (eval 1) — best_int stayed None, and no gate verification
was run. The tranche's charges stand once; no evaluation was
repeated. NON-MATERIALITY, proven from the banked trajectory: under
the corrected joint-domain check, the best guard-held candidate is
the seed itself (every count-guard-passing eval is interior-identical
to the seed, and the only interior-moving eval is guard-breaking on
counts alone). No verifiable candidate was suppressed; the gate
fails on the tranche's own showing. The defect and this proof are
also recorded as an addendum in p1215_verdict.json (verdict and
basis untouched).

### Gate — FAILS. Stage 1 did not run.
No guard-held candidate with ≥1 interior state removed exists in the
tranche, so there was nothing to verify at mp. Stage-1 tranches were
not charged.

## Verdict — K2 FAIL (registered bars)
- K1 (test interiors 0 at mp, guards held): not met — 6/6 stand.
- K1p (fall ≥ 50%, i.e. ≤ 3 at mp, guards held): not met — no fall
  at any strength under the guards.
- K2: met on its registered letter. The per-centre interior
  campaign is NOT priced as viable from this kill-test: the measured
  rate is 0 states removed per 17,640 guard-held screens, so there
  is no rate to price a campaign from.

## Anatomy in one paragraph
The test centre's interior disease is the member's core disease at
this address (1180's finding, now read at mp with leg anatomy): all
26 directions bad, all Type-I, DEC/SEC-bound, depths O(10³) at every
anchor beta, at both core radii. In the standing segment genus the
interior count is immovable under the guards — motion exists only
as relocation onto other slice states (eval 97). This is the same
genus of wall as the pose line's offset block (1212: knot-state
property) and the continuum line's centre/cell opposition, at the
interior address: the centre jet demand that holds the slice and the
cures is what the interior states are made of.

## What remains (registered by the charge, not run)
- Two-knot noded scoping (wild — 1198's registered re-pose: node set
  covering both knots jointly), scoping only under the anti-loop
  rule.
- The ki=1 noded re-pose scoping (node set covering the centres' own
  radii), scoping only.
- The neighbour centre's 6 interior states stand untouched
  (guard-read only in this phase; unchanged, as registered).
- BREP and the 1207 record state stand unchanged; no successor
  candidate arises from this phase.

## Spend
Total {3 audits / 19,976 screens / 2,990 refined} vs caps
{40 / 120,000 / 6,000}. Stage 0 (flagged) {0 / 18,381 / 312} vs
sub-cap {6 / 25,000 / 1,200} — inside every axis. ECs {3 / 1,595 /
2,678} charged outside the sub-cap per the disposition above. No cap
was softened; no pickle anywhere; per-attempt records banked as
they completed (tranche partials after every knot).
