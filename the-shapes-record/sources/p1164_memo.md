# Phase 1164 memo — THE SPANNING/MULTI-WRITE KILL-TEST

**VERDICT: BETWEEN BARS (GRID footprint strength; acceptance
f64+mp).** On 1162's exact test block (centre 24.2066185899 @
beta 1.025, 27 test states), the two-write form M2 reached
**11/27 bad** (plus 8/24 extra interior states bad) — the
first form to break the 16/27 stall that closed the
single-pert form under DE/Powell (1162) and Jacobian/LP
(1163) — but K1p's bar (<= 8/27) was not met, and K2's stall
definition (every form >= 14/27) was not met either (M2 11,
widened-bounds control W 13). The spanning form S failed
outright (24/27, never improved on its seed scan); the
three-write form M3 reached 15/27. Footprint guard held on
the best state (final footprint 0/300 at GRID strength);
flank watch clean f64+mp (mp margin
+2.2366671446669317e-05 vs banked +2.2366671446605732e-05).
Evals-to-clean unmeasured — clean was not approached (best
state worst finite margin -3726.36, 2 non-finite states).
Spend {5 audits / 59,856 screens / 1,352 refined} vs caps
{30 / 60,000 / 3,000}; no guard softened; no pickle. The
flight does not bank; no carry is quoted beyond GRID
footprint strength.

## Entry controls

EC-SEED and EC-INCUMBENT PASS at diff 0.0 through 1162's own
`eval_candidate` (seed -68157.23632288516, 24/27 bad;
incumbent -44891.51293093381, 16/27 bad). Cross-path
comparison (this phase's evaluator at the incumbent point,
single-write geometry): bad27 agrees at 16; score
-39854.82721966693 differs by +5036.69 because this phase's
objective interpolates the candidate form against the
neighbouring knots' Arm E single writes at w = 0.0025
(registration section 1 morph segments), where 1162's
prescribed objective interpolated the pert itself at the
candidate width. Bad-state comparison vs 16/27 is exact;
scores are not cross-phase comparable. Depth statistics
finite throughout (I-1162-2 honoured).

## Per-form outcomes (bad27 vs evaluations)

- **S spanning** (1 write, W in [0.003, 0.006], 12 vars,
  406 evals): best 24/27 at seed-scan eval 4 (incumbent pert,
  W = 0.006, score -66425.54); Powell (220), DE (120) and
  polish (60) never improved score or bad count — minimum
  bad27 over the whole trajectory is 24. Width alone, at any
  spanning width, is worse than the incumbent single write:
  the member-side spanning cure does NOT transplant to this
  segment as a single wider write. (Caveat on the face: the
  candidate width applies at the test knot only, neighbouring
  knots keeping Arm E at w = 0.0025; a width-everywhere
  spanning variant was not posed.)
- **M2 two-write** (centres c ± 0.00075, shared w in
  [0.0015, 0.003], 23 vars, 393 evals incl. reserve): seed
  scan already 14/27 ((incumbent, incumbent) at w = 0.002 —
  splitting the demand across two writes at full incumbent
  amplitude beats every single-write result before any
  search); Powell 200 evals made no bad-count progress
  (min 18/27 in-stage); DE reached 14 -> 13 -> 12 -> **11/27**
  at eval 273 (bad_extra 8, score -53049.63, w = 0.00168),
  still improving when its 100-eval budget ended; polish
  (50) and reserve Powell (39) added nothing. Centre states
  clean at all 3 betas. Bound-active keys at the best state:
  da0/dm1/dm2 (left write), da0/dm1 (right write) — aggregate
  bound capacity is part of the gain (ds2 splits 1023 + 3873
  against the single-write demand ~4330; dsg2 3767 + 3840
  against ~1797, i.e. the pair also buys sigma-jet headroom
  the single box could not).
- **M3 three-write** (centres c, c ± 0.0015, 34 vars,
  353 evals): 18/27 seed -> 15/27 (bad_extra 3, score
  -48704.64, w = 0.002) via Powell; DE added nothing. The
  best state's flank writes carry ds2 = dsg2 = 0 — the search
  collapsed toward a centre write with small flank dm
  corrections, i.e. it did not find the demand-sharing
  configuration M2 found, plausibly a dimensionality/budget
  effect (34 vars, 353 evals) rather than evidence against
  three writes.
- **W widened-bounds control** (1 write, 2x Arm E bounds,
  261 evals): 16 -> 13/27 (score -34906.81). Bounds alone buy
  3 states — real but less than the form change buys (5) —
  and its best state breaks the centre guard states
  (centre_bad 3/3), so it is not footprint-held. Form, not
  bounds, is the larger lever; the two are not yet combined.

Solver note: Powell was weak everywhere except M3/W seed
neighbourhoods (M2 Powell min in-stage 18/27 vs seed 14/27);
DE did all of M2's work. Future budgets should weight DE.

## Anatomy of the best state (M2, 11/27 + 8 extra)

Survivors are the OUTER radii and the INTERMEDIATE betas.
At the knot beta 1.025: 3 test states bad (left interior
24.2057783482 at -3726.36; right interiors 24.2074588316,
24.2078789525) + 1 extra. At intermediate betas 1.02/1.03:
4 + 4 test states bad, 4 + 3 extras. Centre and near offsets
(c, c ± 0.0001, c ± 0.0005) are clean at all three betas —
the pair holds the centre neighbourhood the single write
could not. What remains is (a) the sub-writes' own outer
interiors (the P·B2/w^2 flank jet, reduced but not cured:
worst finite -3726 vs incumbent -3202 at its left interior —
depth did not fall even as count did), and (b) intermediate
betas, where the candidate form is only half-applied against
neighbouring knots' unrepaired Arm E perts — a one-knot
candidate cannot cure states it only half-controls. Final
evaluation confirms prescribed/morph agreement exactly
(objective morph-route bad 19 = 11 + 8; interiors 19/51 bad
at mp, worst mp margin -3726.3627379423656); footprint
0/300 at GRID strength (worst +1.0555846747063067e-07, the
invariant transplant state); offsets near centre 36/48 bad
(all at non-objective betas — inherited Arm E disease);
flank clean.

## Priced completion and next arms

Clean was not approached, so no campaign is priced as a
commitment; the rate-based estimate and the arms that would
decide it:

- **Logical arm — joint multi-knot M2 per centre.** The
  survivor anatomy (intermediate betas = 8 of 11 test
  survivors) says the one-knot pose is now the binding
  constraint. Pose M2 at ALL 6 knots of a centre jointly
  (6 x 22 pert keys + shared/per-knot widths), objective =
  17 radii (test + extras) x 11 betas (6 knots + 5
  intermediates) = 187 states/eval, DE-weighted. At the
  measured M2 rate (16 -> 11 in ~273 evals of 51 states,
  still improving), a joint block plausibly needs
  ~1,500-3,000 evals = ~280k-560k screens per centre;
  8 centres (4 needle + far {24.2156185899, 24.2406185899,
  24.250973929, flank} per entry 2263) prices at
  ~2.2M-4.5M screens — a fresh cap decision, kill-tested
  first on this centre's joint block (one centre, all knots)
  before any campaign registers. Combining M2 with the
  widened bounds (control W bought 3 states alone) is a
  registered variant of the same kill-test, priced on its
  face.
- **Wild arm — change the segment's geometry/schedule, not
  the writes.** Re-pose the schedule itself: denser beta
  knots (so intermediate states get their own perts instead
  of inheriting), beta-dependent write width, or write
  centres placed on the survivor radii rather than symmetric
  about the needle centre; or a different profile family
  (flat-top / spline basis in place of bump x quadratic,
  whose flank jet P·B2/w^2 is the named interior breaker).
  Any of these is a new form requiring its own kill-test on
  this block; the comparison vs 11/27 is then exact.

K1 fails (no clean form); K1p fails (11 > 8); K2's stall
definition is not met (M2 11, W 13 < 14) — the
correction-write genus does NOT close: the two-write form
is live and improving at budget end. The verdict is reported
between bars, not rounded into either.

## Incidents

- I-1164-1 (DE API defect, amendment A-1164-1): first DE call
  crashed on scipy's missing `maxfun` kwarg after form S's DE
  tranche was pre-charged (3,240 screens, 0 evals used; spend
  stands). DE reimplemented directly (DE/rand/1/bin) with
  exact eval budgets; reserve capped to keep the projection
  inside caps.
- I-1164-2 (final-eval radii order, amendment A-1164-2):
  `PoseJets1150.radius_index` binary-searches its radii; the
  driver passed test+extra radii concatenated unsorted and
  crashed after charging 1 audit + 17 screens (no state
  banked; spend stands). Radii sorted; final evaluation
  completed on resume from banked search records.
- Inherited p752 RuntimeWarning throughout; no deciding read
  affected (EC diff-0.0 evidence).

Ledger not touched.
