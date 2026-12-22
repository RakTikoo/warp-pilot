# Phase 1165 memo — THE JOINT MULTI-KNOT M2 KILL-TEST AT ONE CENTRE

**VERDICT: K1p POSITIVE (GRID footprint strength; slice
f64+mp).** Joint multi-knot M2 at centre 24.2066185899 cut
the full acceptance slice from the single-knot baseline
**147/187 bad to 47/187 bad** (a 68.0% fall, beyond K1p's
>=50% bar), with the footprint guard held (**0/300 bad at
GRID strength**), centre states clean at every slice beta,
and near-centre offsets **0/48 bad** in final evaluation.
K1 fails: the slice is not clean (47 survivors, interiors
27/102 bad at mp over the six knot betas, worst mp margin
-4399.081399256128), evals-to-clean is unmeasured, and depth
did not fall (worst finite margin -4399.08 vs baseline
-3726.36; non-finite states 15 vs baseline 31). The flight
does not bank; no carry is quoted beyond GRID footprint
strength. Spend {4 audits / 148,992 screens / 2,678 refined}
vs caps {40 / 150,000 / 4,000}; no guard softened; no pickle;
results footprint ~1.6 MB.

## Entry controls and baseline

EC-M2-TESTBLOCK PASS at diff 0.0 through 1164's own
`eval_form`: score -53049.634554835546, bad27 11,
bad_extra 8. The full-slice baseline (1164 single-knot M2
state: M2 best pair at knot 1.025 only, Arm E singles at the
other knots) reads **147/187 bad** (75 test + 72 extra),
centre_bad 0, score -413147.72842514305, worst finite
-3726.3627379423624, 31 non-finite states. Its
{1.02,1.025,1.03} subset agrees state-by-state with 1164's
banked table (11 test + 8 extra bad, zero mismatches;
cross-path comparison). Baseline anatomy: every beta away
from the repaired knot is 16/17 bad; only the knot
neighbourhood (1.02: 8, 1.025: 4, 1.03: 7) is partly cured.
The single-knot pose was indeed the binding constraint on
the slice as a whole.

## Trajectory (bad count and depth vs evaluations)

2,152 banked candidate evaluations (plus the unbanked /
duplicated tranche reads of incidents I-1165-1/2, whose spend
stands). Best-state milestones:

- Seeds (12 full evaluations): the transferred split and
  Arm E pair seeds were poor (116–186 bad, centre broken);
  **replicating 1164's M2 best pair at all six knots**
  (width 0.0016804834275198862) read **60/187 bad**,
  centre clean, score -169341.53, worst finite -4348.33,
  13 non-finite. Most of the K1p fall is therefore the form
  applied at every knot, before any joint search.
- Block-coordinate DE cycle 1: 60 -> 53. Cycle 2: 53 -> 51.
  Cycle 3: 51 -> 48 (the SIGTERM-duplicated knot tranche
  contributed the 49 milestone before the kill; see
  incidents). Each cycle 480 evaluations, 21,760 screens.
- Joint DE (300 full evaluations, 56,100 screens, all 132
  pert variables simultaneously): **no improvement** —
  best remained the block-cycle-3 state at 48.
- Reserve block cycle 4 (60 evaluations/knot, 16,320
  screens): 48 -> **47** at eval 2,007
  (`block_cycle4_k1.005`), score -130865.04098436816,
  width unchanged 0.0016804834275198862.

Marginal rate is slowing sharply: cycle 1 bought 7 states,
cycle 2 bought 2, cycle 3 bought 3, joint DE bought 0 for
56,100 screens, reserve bought 1 for 16,320 screens. Depth
never fell: worst finite margin went -3726.36 (baseline)
-> -4348.33 (best seed) -> -4399.08 (best state), although
non-finite states fell 31 -> 15 and score improved by
~282k. Count and score move; the deepest interior break
does not.

## Anatomy of the best state (47/187)

Survivors are no longer an intermediate-beta phenomenon:
bad per beta is nearly uniform (3–5 of 17 at every slice
beta, knot and intermediate alike). They are concentrated
by radius — the sub-writes' own interiors:

- 24.2057783482 (c-w/2): bad at all 11 betas;
- 24.2074588316 (c+w/2): bad at all 11 betas;
- 24.2078789525 (c+3w/4): bad at all 11 betas;
- 24.2053582273 (c-3w/4): bad at 7 betas;
- extra interior radii 24.2082088316 (4), 24.2086289525
  (2), 24.2050283482 (1).

Centre, near offsets (c±0.0001, c±0.0005) and the inner
extra radii are clean at every beta; final offsets read
0/48 over all 12 footprint betas (worst margin +30.06),
against 36/48 for the 1164 single-knot state. Joint knots
cured exactly what the survivor anatomy indicted —
intermediate betas and the centre neighbourhood — and what
remains is the same P·B2/w^2 flank-jet interior disease,
now present uniformly at every beta rather than only where
the form was half-applied. Bound-active keys persist at
every knot (3–7 per knot at |z|>0.999, da0/dm1 prominent),
so aggregate bound capacity is still part of the constraint.

Final evaluation confirms prescribed/morph agreement exactly
(slice morph 47 bad, same keys as search); footprint 0/300
at GRID strength (worst +1.0555846747063067e-07, the
invariant transplant state); interiors 27/102 bad at mp
(six knot betas); flank clean f64 0/12 and mp
+2.2366671446669317e-05 vs banked +2.2366671446605732e-05;
zero unadjudicated hairline directions.

## Priced completion (from the measured rate)

Clean was not approached, so the eight-centre campaign is
**not priced as a commitment**. The measured rate prices it
as follows. This centre consumed ~148k search screens
(including duplicated tranches) to go 147 -> 47, with the
marginal rate decaying to ~1 state per 16–22k screens
(reserve cycle; joint DE bought nothing at 56,100 screens).
Naively extrapolating the last marginal rate over the 47
remaining states gives ~0.8–1.0M further screens for this
centre alone, and ~6–8M screens for eight centres
(four needle + far {24.2156185899, 24.2406185899,
24.250973929, flank}) if every centre behaved alike — with
no measured reason to expect the count to reach zero, since
depth is not falling and keys are bound-active. That is
well above 1164's 2.2M–4.5M estimate and is not a campaign
to register.

The kill-test therefore returns K1p with a form/solver
decision, not a campaign: before any campaign pricing, the
survivor anatomy (three interior radii bad at every beta)
should be kill-tested against, in order of measured
leverage: (1) survivor-centred / three-write joint form
(M3 at all knots, or writes centred on the surviving
interior radii) on this same slice — comparison vs 47/187
exact; (2) widened pert bounds as an explicitly priced
control arm on the joint M2 slice (bound-active keys at
every knot; 1164's control bought 3 states single-knot);
(3) a non-bump profile family, whose flank jet is the named
interior breaker. Any of these that reaches clean, or
restores a materially faster marginal rate, re-prices the
campaign from its measured evals-to-clean.

## Incidents

- I-1165-1 (DE population list-index defect, amendment
  A-1165-1): first block-DE call crashed after the
  `block_cycle1_k1.025` tranche was pre-charged (4,080
  screens); its initial-population reads were unbanked.
  Spend stands; knot re-run; reserve trimmed.
- I-1165-2 (SIGTERM, amendment A-1165-2): driver killed
  during `block_cycle3_k1.035` after pre-charge (4,080
  screens); banked trajectory/best intact (1,172 evals,
  best 49/187). Spend stands; knot re-run on resume;
  reserve trimmed to 16,456 screens.
- Inherited p752 RuntimeWarning throughout; no deciding
  read affected (EC diff-0.0 and morph-agreement evidence).

Ledger not touched.
