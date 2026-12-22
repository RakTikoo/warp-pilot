# Phase 1171 memo — THE HIGHER-ORDER WRITE CONSTRUCTION

**VERDICT: K2 FAIL (GRID footprint strength; slice
f64+mp).** The stage-0 gate passed (best refinement
seed 33/187) and the joint per-knot-lambda construction
moved the slice 33 -> 30 -> 27 -> **26/187**, footprint
held **0/300 bad at GRID strength**, centre clean,
offsets 0/48, flank clean f64+mp
(+2.2366671446669317e-05), zero unadjudicated
hairlines; but 26/187 is at/above the registered
K2 stall line (>= 25/187), the all-in marginal rate
(8,727 screens/state in each full cycle, 13,090 in the
reserve half-cycle) is above the 5,000 K1p rate bar,
depth did not fall (worst finite -6076.19899599409,
identical to the seed's), and evals-to-clean is
unmeasured. The higher-order form therefore closes as
posed at this centre (per-knot lambda_i in [0, 0.75],
dense M2 geometry, block-DE budget as registered; not
a proof no higher-order state cleans the slice). No
campaign is priced. Spend
{4 audits / 67,222 screens / 2,678 refined} vs caps
{40 / 150,000 / 4,000}; stage-0 spend
{0 / 1,122 / 0} inside sub-cap {4 / 5,000 / 600};
no guard softened; no pickle; results ~2.0 MB.

## Entry controls

EC-INCUMBENT reproduced through 1168's eval_arm_l:
bad 34 (33 test + 1 extra), centre_bad 0, score diff
-2.91e-11 (inside the A-1166-1 bar), worst finite
-6712.979105293823, non-finite 3, bad-state keys exact.
EC-LAMBDA-0.25 and EC-LAMBDA-0.5 reproduced 1170
Arm W seeds through 1170's eval_arm_w at score diff
0.0 each: bad 33 (33+0 / 32+1), centre_bad 0, worst
finite -6288.459320746464 / -5863.938382922165,
non-finite 1 each, survivor and support-edge reads
exact vs the banked 1170 stage-0 record.

## Stage 0 lambda refinement and gate

| seed lambda | bad/187 | centre_bad | worst finite | non-finite | edge bad |
|---|---|---|---|---|---|
| 0.125 | 33 (33+0) | 0 | -6500.72 | 2 | 0 |
| 0.25 (EC) | 33 (33+0) | 0 | -6288.46 | 1 | 0 |
| 0.375 | 33 (33+0) | 0 | -6076.20 | 1 | 0 |
| 0.5 (EC) | 33 (32+1) | 0 | -5863.94 | 1 | 0 |
| 0.625 | 37 (34+3) | 0 | -5826.21 | 0 | 1 |

The seed plateau is flat at 33/187 for lambda in
[0.125, 0.5] and breaks upward by 0.625 (one
support-edge state bad, the approach to lambda = 1's
edge catastrophe). Depth improves monotonically with
lambda across the whole refinement set even as count
worsens past 0.5. Gate passed (best refinement seed
33 <= 33), filed in p1171_stage0.json before
construction spend. Construction seed: lambda_i =
0.375 uniform (best seed by key (bad, centre_bad,
-score), score -89858.4387871731), transplanted
incumbent perts.

## Construction trajectory (count, depth, all-in rate)

3,850 banked stage-1 candidate evaluations, block DE
per knot (23 vars/knot: 22 pert keys + lambda_i),
inherited 2x bounds, lambda_i in [0, 0.75].

- Seed 33/187 -> cycle 1: 30 (26,180 screens,
  8,726.67/state).
- Cycle 2: 30 -> 27 (26,180 screens,
  8,726.67/state).
- Reserve half-cycle: 27 -> 26 (13,090 screens,
  13,090/state).

Best state 26/187 (26 test + 0 extra), centre clean,
score -72458.40110807946, found at reserve cycle
knot 2 (stage-1 eval 3,613), worst finite
-6076.19899599409, non-finite 1. Best per-knot
lambdas: [0.75, 0.5116, 0.4176, 0.4870, 0.6760,
0.6656, 0.3548, 0.6711, 0.6515, 0.4267, 0.375] —
the solve pushed most knots above the 0.375 seed
toward the 0.75 cap (knot 0 bound-active), i.e. the
joint optimum wants more edge shaping than any
uniform seed, but the count response is a steady
3, 3, 1 states per cycle at a rate roughly 1.7-2.6x
the K1p bar. Depth is pinned: worst finite margin is
the seed's own -6076.199 at 1.045|24.2057783482,
unchanged through every cycle.

Survivors: 24.2057783482 bad at 11/11 betas,
24.2074588316 at 11/11, 24.2078789525 at 4/11
(down from 9/11 at the incumbent); no extra-radii or
support-edge survivors. The construction cured the
marginal states and most of the third survivor's
betas; the two core interior radii are count-invariant
under per-knot lambda freedom exactly as under every
form posed at this centre since 1165.

## Best state final evaluation (26/187)

Morph-route slice agreement exact (26 bad, same keys)
with analytic higher-order candidate entries in the
PoseJets route. Footprint **0/300 bad at GRID
strength** (worst +1.0555846747063067e-07, the
invariant transplant state). Offsets 0/48 bad (worst
margin +90.40697787333903). Interiors 14/102 bad at
mp (six original knot betas; down from 19/102 for
1170's Arm B best), worst mp -6076.198995994094.
Flank clean f64 0/12 and mp +2.2366671446669317e-05
vs banked +2.2366671446605732e-05. Zero
unadjudicated hairline directions.

## Anatomy

Partial edge shaping is a genuine but marginal
freedom: it beat the incumbent at seed scope (1170),
holds a flat 33/187 seed plateau over lambda in
[0.125, 0.5], and joint per-knot optimisation buys
7 further states (33 -> 26) at ~9,350 screens/state
all-in — the best slice count yet at this centre,
with extra radii and support edge fully clean and
interiors mp improved. But the removal rate does not
restore a campaign-pricing rate (reserve cycle
13,090/state and rising), depth is invariant, and the
two core survivor radii remain bad at every beta.
The binding constraint is unchanged: interior-
neighbourhood realisation at 24.2057783482 and
24.2074588316 against the schedule-forced centre jet
demand. Naive extrapolation at the measured all-in
rate is ~240k further screens for this centre alone
with the rate worsening, so no campaign is priced.

## What remains — logical and wild arms registered

Per the charge, the higher-order form closes as posed
at this centre. Remaining arms, in the order the
evidence supports:

Logical:
1. **Changed segment geometry**: width and write-centre
   placement re-posed jointly (not fixed w*, not
   c +/- 0.00075) on the dense schedule, kill-tested
   on this slice from the 26/187 best state. This is
   the last unrun logical form from 1167's register.
2. **Joint multi-centre decomposition**: solve across
   centres (including far centres {24.2156185899,
   24.2406185899, 24.250973929, flank}) instead of
   slice-by-slice, if a single-centre form ever
   restores a campaign-pricing rate; the 26/187 state
   is the seed candidate.

Wild:
1. **From-scratch non-bump construction**: perts built
   under the flat-top (or another independently-shaped-
   interior) profile by construction at one knot, not
   transplant, kill-tested on whether its interior
   disease differs in kind before any joint solve
   (1167's unrun wild arm).
2. **Different segment address / global schedule
   re-pose** beyond the demand read: a re-posed centre
   set so the two invariant radii are not interior
   neighbourhoods of a forced jet at all, stage-0
   demand + seed read first.

## Incidents

- Inherited p752 RuntimeWarning throughout; no
  deciding read affected (EC exactness and
  morph-agreement evidence). No lost pre-charges;
  driver completed in one process (1,638 s).

Ledger not touched.
