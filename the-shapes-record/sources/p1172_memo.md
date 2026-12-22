# Phase 1172 memo — CHANGED SEGMENT GEOMETRY FROM THE 26/187 STATE (LOGICAL), FROM-SCRATCH NON-BUMP STAGE-0 (WILD)

**VERDICT: BETWEEN BARS (GRID footprint strength; slice
f64+mp) — by the registered letter only.** Arm L
(changed segment geometry) stalled at the seed:
**26/187**, zero removal in cycle 1, solve stopped per
registration; that meets the K2 stall line (>= 20/187).
Arm W's seeds did not beat 26/187 (mixed 34/187,
replicated 110/187), so no K1p limb is met; but the
survivor reads moved, so the K2 "no movability" limb
is not met either. Substantively: **neither arm bought
a single state.** The movability is read-change only —
survivor counts under Arm W are the same or worse than
the incumbent's at every radius. Footprint held
**0/300 bad at GRID strength** (worst
+1.0555846747063067e-07, the invariant transplant
state), centre clean, offsets 0/48, flank clean f64+mp
(+2.2366671446669317e-05), zero unadjudicated
hairlines; slice not clean (interiors 14/102 bad at
mp, worst mp -6076.198995994094), depth unchanged
(worst finite -6076.19899599409, non-finite 1),
evals-to-clean unmeasured, marginal rate undefined
(zero removal). No campaign is priced. Spend
{4 audits / 36,639 screens / 2,678 refined} vs caps
{40 / 150,000 / 4,000}; stage-0 spend
{0 / 9,809 / 0} inside sub-cap {4 / 20,000 / 600};
no guard softened; no pickle; results ~1.5 MB.

## Entry controls

EC-1171-BEST reproduced through 1171's eval_ho: bad 26
(26 test + 0 extra), centre_bad 0, bad-state keys
exact, score diff +1.46e-11 (inside the A-1166-1 bar),
worst finite -6076.19899599409, non-finite 1. Pass.

## Stage 0 and gate dispositions

Arm L geometry seeds (perts and lambdas carried
verbatim; only geometry perturbed):

| seed | bad/187 | centre_bad | worst finite | non-finite | edge bad |
|---|---|---|---|---|---|
| EC geometry (offsets -/+0.00075, w*) | 26 (26+0) | 0 | -6076.20 | 1 | 0 |
| offsets -/+0.0005, w* | 66 (35+31) | 3 | -10907.11 | 11 | 22 |
| offsets -/+0.0010, w* | 91 (64+27) | 0 | -11064.60 | 4 | 2 |
| offsets -/+0.00075, width 0.0014 | 93 (48+45) | 0 | -15195.47 | 1 | 22 |
| offsets -/+0.00075, width 0.0020 | 49 (44+5) | 0 | -4719.03 | 17 | 1 |

Geometry is stiff: every registered perturbation is
catastrophic as transplant (49-93/187), the same
signature as width laws (1168) and flat-top transplant
(1167). Gate passed on the EC seed (26 <= 30; survivor
reads also movable under every perturbation). Search
incumbent initialised at the EC geometry seed.

Arm W from-scratch flat-top FT-0.35 construction at
knot 6 (beta = 1.025), zero perts, 500 DE evaluations
on the beta's 17 states: best 10/17 bad at the beta
(centre clean, worst finite -8448.34, non-finite 0),
against the incumbent's 2/17 at the same beta. Seed
reads: mixed (FT at knot 6, 1171 HO elsewhere)
**34/187** (30+4, centre clean, worst finite
-8448.34, non-finite 1, edge bad 2); replicated
**110/187** (66+44, centre clean, worst finite
-9070.62, non-finite 1, edge bad 22). The mixed seed's
+8 over the incumbent is exactly the knot-6 delta
(10 vs 2 bad at beta = 1.025). Survivor counts:
mixed 11/11, 11/11, 5/11 vs incumbent 11/11, 11/11,
4/11; replicated 11/11 at all three. At beta = 1.025
the constructed state's survivor reads are the same
addresses, deeper (24.2057783482 min_mm -8448.34 vs
incumbent -3202.20; 24.2074588316 -2072.94 vs
-801.09; 24.2078789525 newly bad, -208.34 vs +32.69).
Gate passed on movability only; no seed beat 26.
Both gates filed in p1172_stage0.json before stage-1
spend.

## Arm L trajectory (count, depth, all-in rate)

1,540 stage-1 candidate evaluations, block DE per
knot (27 vars/knot: 22 pert keys + lambda_i + 2
offsets + 2 widths; offsets in -/+[0.0002, 0.0014],
widths in [0.0010, 0.0028] with the registered reach
repair, lambda_i in [0, 0.75] carried-seeded and free,
inherited 2x pert bounds).

- Cycle 1: 26 -> 26 (26,180 screens, zero removal;
  rate undefined). Stopped per registration; cycles
  2-3 and reserve did not run.

The incumbent key was never beaten at any knot: best
score identical to the seed's at every knot record,
and of 1,540 evaluations only 11 read 26/187 (the
incumbent pop seed at each knot), none with a better
score; the next-best counts were 27 (2 evals), 28
(21), 29 (41), 30 (81). Depth unchanged (worst finite
-6076.19899599409, non-finite 1). Best state is the
seed state itself (1171 perts/lambdas, offsets
-/+0.00075, widths w*). Survivors: 24.2057783482 bad
11/11 betas, 24.2074588316 11/11, 24.2078789525 4/11;
no extra-radii or support-edge survivors.
Caveat on the face: this closes changed geometry as
posed — block DE at sigma 0.3 in z (large geometry
jumps, mostly catastrophic per the seed reads),
registered ranges, one zero-removal cycle under the
registered stop. It is not a proof that no
changed-geometry state cleans the slice; a
small-sigma geometry-local search is a different,
unpriced idea. But the seed reads show the incumbent
geometry sits in a narrow basin, and 1,540 joint
evaluations found no direction out of it that the
fitness key prefers.

## Best state final evaluation (26/187, the seed state)

Morph-route slice agreement exact (26 bad, same keys)
with analytic candidate entries in the PoseJets route.
Footprint **0/300 at GRID strength** (worst
+1.0555846747063067e-07). Offsets 0/48 bad (worst
margin +90.40697787333903). Interiors 14/102 bad at
mp (six original knot betas), worst mp
-6076.198995994094. Flank clean f64 0/12 and mp
+2.2366671446669317e-05 vs banked
+2.2366671446605732e-05. Zero unadjudicated hairline
directions. (Identical to 1171's final evaluation, as
the best state is 1171's state; re-read here under
this phase's evaluator and morph route.)

## Anatomy and honest account of the single-centre slice line

The slice line at this centre now stands: 147 (1165
baseline) -> 47 (joint M2) -> 44 (widened bounds) ->
37 (denser knots) -> 34 (re-placed knots) -> 33
(higher-order seed / joint width) -> 26 (per-knot
lambda construction) -> 26 (changed geometry, zero
removal). Every freedom posed since 1165 has bought
states only at decaying rates (last measured
8,727-13,090 screens/state, now zero removal in a
full cycle), depth has been pinned at
-6076.19899599409 since the 1171 seed, and the two
core interior radii 24.2057783482 and 24.2074588316
have been bad at 11/11 betas under every form:
single write, two-write, three-write, survivor-centred,
widened bounds, flat-top transplant and from-scratch,
denser/re-placed knots, beta-width laws and joint
width, split centres both seedings, higher-order
lambda, and now joint geometry. The from-scratch
flat-top arm answers its registered question: the
interior disease does not differ in kind — same
addresses, deeper reads, constructed from zero without
any incumbent pert. The binding constraint remains
interior-neighbourhood realisation at the two core
radii against the schedule-forced centre jet demand,
and no single-centre form posed has restored a
campaign-pricing rate (<= 5,000 screens/state) since
1165's seed replication. No campaign is priced; naive
extrapolation is not meaningful at zero removal.

## What remains — logical and wild arms registered

Per the charge, the remaining arms are:

Logical:
1. **Joint multi-centre decomposition**: solve across
   centres (including far centres {24.2156185899,
   24.2406185899, 24.250973929, flank}) instead of
   slice-by-slice, seeded from the 26/187 state. The
   single-centre forms are exhausted as posed; whether
   cross-centre coupling moves the two invariant radii
   is the open logical question. Kill-test first: one
   neighbouring centre added to the objective, stage-0
   seed read + gate, before any full joint solve.
2. **Small-sigma geometry-local search** (unpriced
   caveat above): geometry variables at small trust
   around the incumbent, if a future charge wants the
   changed-geometry form closed at local scope too.

Wild:
1. **Different segment address / global schedule
   re-pose** beyond the demand read: a re-posed centre
   set so the two invariant radii are not interior
   neighbourhoods of a forced jet at all, stage-0
   demand + seed read first (1167/1171 register).

## Incidents

- Inherited p752 RuntimeWarning throughout; no
  deciding read affected (EC exactness and
  morph-agreement evidence). No lost pre-charges;
  driver completed in one process (2,672 s).

Ledger not touched.
