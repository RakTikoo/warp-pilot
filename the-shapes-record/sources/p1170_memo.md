# Phase 1170 memo — SPLIT FORM INCUMBENT-SEEDED AND JOINT WIDTH OPTIMISATION (LOGICAL), HIGHER-ORDER WRITE FAMILY STAGE-0 (WILD)

**VERDICT: K1p POSITIVE via Arm W at seed-read scope
(GRID footprint strength for the final-evaluated Arm B
state; slice f64+mp).** The higher-order write family
seed beat the 34/187 incumbent: lambda = 0.25 and
lambda = 0.5 both read **33/187**, centre clean, with
depth improved (worst finite -6288.46 / -5863.94 vs
incumbent -6712.98; non-finite 1 vs 3). A priced
construction is posed below. Neither logical arm
restored a campaign-pricing rate: Arm A (split form,
incumbent-seeded) went 78 -> 43 -> **41/187**, never
catching the incumbent and ending at exactly 1169's
split best; Arm B (joint width optimisation) went
34 -> 33 -> 33/187 at 26,180 screens/state then zero
removal, depth worsened. Best final-evaluated state
(Arm B, 33/187): morph slice agreement exact, footprint
**0/300 bad at GRID strength**, offsets 0/48, interiors
19/102 bad at mp, flank clean f64+mp
(+2.2366671446669317e-05), zero unadjudicated hairlines.
Evals-to-clean unmeasured. Spend
{4 audits / 109,246 screens / 2,678 refined} vs caps
{40 / 150,000 / 4,000}; stage-0 spend
{0 / 1,496 / 0} inside sub-cap {4 / 20,000 / 600};
no guard softened; no pickle; results ~2.9 MB.

Scope on the face: Arm W is a stage-0 seed result on
the prescribed-jet slice only. It is not a joint solve,
not a morph/footprint result for the higher-order form,
and the one-state seed gain does not price a campaign.
The K1p verdict rests on the registered Arm W clause
(seed < 34/187 with a priced construction posed).

## Entry controls

EC-1168-ARML-BEST reproduced through 1168's eval_arm_l:
bad 34 (33 test + 1 extra), centre_bad 0, score
-93116.18268907294 (diff -2.91e-11, inside the
A-1166-1 bar), worst finite -6712.979105293823,
non-finite 3, bad-state keys exact. Survivor reads
(24.2057783482 bad 11/11 betas, 24.2074588316 11/11,
24.2078789525 9/11) and support-edge reads (both edge
radii clean) are the movability baseline.

## Stage 0 seeds and gate dispositions

All seeds use the registration transplant map
(incumbent R1-knot pairs smootherstep-blended at the
11 slice betas, left/right verbatim).

| seed | bad/187 | centre_bad | worst finite | non-finite | gate |
|---|---|---|---|---|---|
| A split transplant | 78 (44+34) | 5 | -12072.73 | 3 | pass (movable) |
| A guard-clipped diagnostic | 75 (42+33) | 4 | -13448.95 | 2 | diagnostic only |
| B dense width seed | 34 (33+1) | 0 | -6712.98 | 3 | pass (<= 40) |
| W lambda 0 | 34 (33+1) | 0 | -6712.98 | 3 | agreement control |
| W lambda 0.25 | 33 (33+0) | 0 | -6288.46 | 1 | pass |
| W lambda 0.5 | 33 (32+1) | 0 | -5863.94 | 1 | pass |
| W lambda 1.0 | 62 (38+24) | 0 | -5777.01 | 1 | — |

Arm A seed guard reads: max|ds2| = 7595.199725686163
and max|dsg2| = 11251.77285833569 (both over 1169's
caps, as registered — parity required re-posing the
guards); max|da2| = 494.211489549545, max|dm2| = 500.
Clipping to 1169's caps bought only 3 seed states
(78 -> 75): the transplant disease is geometric, not
guard-bound. Both support-edge radii read bad at
11/11 betas in both A seeds. Survivor radii moved
(24.2074588316 10/11, 24.2078789525 5/11 bad), so
Arm A gated in on movability despite starting 44
states behind the incumbent.

Arm B seed read exactly as the incumbent (34/187,
score and depth identical), confirming the linearity
argument in the registration. Its survivor-read
"movable" flag is floating summation only (max finite
min_mm difference 1.8e-12, no n_bad differences); the
gate passed on count.

Arm W lambda = 0 likewise reproduced the incumbent
exactly (same summation-order caveat). Lambda 0.25
cured the sole extra-radii bad state; lambda 0.5 cured
one test state instead; survivor radii remained bad at
11/11, 11/11, 9/11 betas in both, but their reads moved
materially (max finite survivor min_mm change 424.52
at lambda 0.25, 849.04 at lambda 0.5; two n_bad
differences each). Lambda = 1.0 (full edge-vanishing
polynomial) was catastrophic (62/187, 14 support-edge
states bad): the useful regime is partial shaping,
not full edge cancellation. All gate dispositions were
filed in p1170_stage0.json before stage-1 spend.

## Arm A trajectory (split, incumbent-seeded)

3,081 banked candidate evaluations, block DE per knot,
inherited 2x bounds, guard channels read not bounded.

- Seed 78/187 -> cycle 1: 43 (26,180 screens,
  748/state), worst finite -12935.31, non-finite 3.
- Cycle 2: 43 -> 41 (26,180 screens, 13,090/state),
  worst finite -12206.21, non-finite 3.

Best state 41/187 (19 test + 22 extra), centre clean,
score -110490.99688743189. Survivors: support-edge
radii 24.2046082273 and 24.2086289525 bad at 11/11
betas each, standing survivor 24.2057783482 at 11/11,
24.2074588316 at 7/11, 24.2078789525 at 1/11. All
guard channels bound-active at the inherited bounds
(max|ds2| = max|dsg2| = 12000, |da2| = |dm2| = 500):
with interiors in the objective the solve drove every
jet channel to its bound, exactly the relocation
1169 measured under caps. Demand relief at centre
radii buys nothing on the slice from transplant parity
either: the split form ends at 41/187, identical to
1169's demand-min-seeded construction, with the same
support-edge invariant survivors. The split-centre
form closes as posed in both seedings; caveat as
before, this is not a proof no split state cleans the
slice (changed width/placement geometry was not run).

## Arm B trajectory (joint width optimisation)

3,145 banked candidate evaluations, block DE per knot,
perts + log width jointly (23 vars/knot).

- Seed 34/187 -> cycle 1: 33 (26,180 screens,
  26,180/state), worst finite -11767.41, non-finite 3.
- Cycle 2: 33 -> 33 (28,560 screens all-in including
  the interrupted tranche pre-charge, zero removal).

Best state 33/187 (33 test + 0 extra), centre clean,
score -90762.89422749268, found at cycle 1 knot 0.
Widths barely moved: knot 0 widened to
0.0017937402928172952, knot 3 narrowed to
0.001639518278978647, all other knots at w*. Survivors
are the standing three interior radii (11/11, 11/11,
9/11) plus 24.2053582273 at 2 betas. Joint width
freedom bought one state at a decaying-to-zero rate
with depth worsened ~1.75x: width is not the binding
freedom at this centre, closing 1168's unrun caveat
as posed (dense schedule, width in [0.0013, 0.0025]).

## Best state final evaluation (Arm B, 33/187)

Morph-route slice agreement exact (33 bad, same keys).
Footprint **0/300 bad at GRID strength** (worst
+1.0555846747063067e-07, the invariant transplant
state). Offsets 0/48 bad (1168's re-placed-knot blend
regression, 2/48, is absent on the dense schedule).
Interiors 19/102 bad at mp (six original knot betas),
worst mp -11767.41340585369. Flank clean f64 0/12 and
mp +2.2366671446669317e-05 vs banked
+2.2366671446605732e-05. Zero unadjudicated hairline
directions.

## Anatomy

Three facts. (1) Split geometry does not help from
parity: transplanting incumbent perts into split
centres starts 44 states behind, and two cycles return
to exactly 1169's 41/187 with the same support-edge
invariants and every jet channel bound-active. Seed
disease vs form disease is now distinguished — it is
the form at this width/placement. (2) Per-knot width
freedom is nearly inert: one state, widths essentially
at w*, rate decaying to zero, depth worsened. (3) The
higher-order polynomial is the first form since denser
knots to beat the incumbent at seed scope, and it does
so with depth and non-finite count improving rather
than worsening — partial edge shaping (lambda
0.25-0.5) helps; full edge cancellation (lambda 1)
destroys the slice at the support edge. The survivor
radii themselves remain bad at the same beta counts;
what moved is their neighbourhood depth and the
marginal states. Whether joint optimisation in this
family restores a rate is exactly what the priced
construction kill-tests.

## Priced construction posed (Arm W gate pass)

Construction target: dense-knot M2 geometry
(±0.00075, width w*) with higher-order writes,
per-knot lambda_i a search variable in [0, 0.75]
jointly with the 22 pert keys (23 vars/knot, inherited
2x bounds), seeded from the transplanted incumbent
perts at lambda_i = 0.375 (midpoint of the two winning
seeds; or the better of a stage-0 lambda refinement
read at {0.125, 0.375, 0.625}, 3 x 187 = 561 screens,
gate seed <= 33/187). Kill-test first, per discipline:

1. **Stage-0 lambda refinement** (561 screens) as
   above; gate on seed <= 33/187.
2. **Joint slice solve** (only on gate pass): block DE
   per knot as here, up to 2 cycles at 140 evals/knot
   (52,360 screens) + half-budget reserve cycle
   (13,090) iff cycle 2 removes >= 1 state; stop after
   a zero-removal cycle or on clean. Count, depth, and
   all-in marginal rate per cycle.
3. **Final evaluation** (~650 screens / 2,678 refined)
   with analytic higher-order candidate entries in the
   PoseJets route (flat-top precedent, phase1167),
   footprint/offsets/interiors mp/flank as here.

Total ~67k screens inside a standard
{40 / 150,000 / 4,000} cap set. No campaign beyond
this centre is priced until the slice rate is measured;
if the construction stalls >= 26/187, the remaining
arms are changed segment geometry, from-scratch
non-bump construction, and joint multi-centre
decomposition (logical and wild both).

## Incidents

- I-1170-1 (driver service-restart kill): the driver
  was killed during Arm B cycle 2 knot 2 after that
  tranche was pre-charged (2,380 screens). Amendment
  A-1170-1 was filed before resume spend; the knot was
  redone with a fresh charge, the pre-charge stands,
  and Arm B cycle 2 screens_charged (28,560) is the
  all-in spend-file tranche sum including the duplicate.
  Banked EC/stage-0/cycle records were reused without
  re-spend.
- Inherited p752 RuntimeWarning throughout; no deciding
  read affected (EC exactness and morph-agreement
  evidence).

Ledger not touched.
