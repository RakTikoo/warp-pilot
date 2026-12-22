# Phase 1182 memo — SIMULTANEOUS TRANSPLANT
# SEED, da/sigma CORE ANCHOR KILL-TEST,
# GUARD-CONSTRAINED CYCLE (POSE LINE)

**VERDICT: K1p POSITIVE via the Arm G alt-left
relief limb (prescribed-jet slice reads; Arm T
footprint at GRID strength).** The guard-constrained
alt-left cycle produced material core movement
inside the guard: 59.92x finite depth relief at the
left core radius, beta = 1.02 (parity
-1096.5325520578992 -> -18.299773147499764), at
joint bad 51 (test 27, neighbour 24), centre_bad 0
— inside the registered guard (joint <= 56). A
second material eval read 10.64x relief, also at
joint 51. No core state was cured inside the guard,
Arm T simultaneous transplant does not hold
(footprint 49/300 bad GRID), and Arm A da/sigma
anchor relief inside its subset guard reached only
1.48x. Stage 1 deepened Arm G alt-left one full
cycle (22,440 screens); best joint/core did not
move (46/22 throughout, score-only improvement),
no further material eval occurred, and the progress
rule refused further cycles. Evals-to-cure is
unmeasured; no candidate met K1 core/guard
conditions, so no final evaluation ran. Spend
{1 audit / 55,210 screens / 0 refined} vs caps
{40 / 120,000 / 4,000}; stage 0
{1 / 32,770 / 0} inside sub-cap {6 / 40,000 / 600};
no guard softened; no pickle; results ~1.5 MB.

Scope on the face: EC, Arm T slice, Arm A and Arm G
reads are prescribed-jet reads on the deleted
background; Arm T footprint is the morph frozen-TD
GRID read. The standing parity state's
footprint/flank carries are the banked 1176/1177
GRID f64+mp reads; no new footprint claim is made
for any Arm A/G state.

## Entry control

EC-PARITY-46 reproduced the banked 22/24 state:
joint 46, test 22, neighbour 24, centre_bad 0,
bad keys exact vs 1176 survivor_keys, score diff
+1.46e-11 (inside A-1166-1), worst finite
-7549.414852571455, non-finite 0, both test core
radii bad at all 11 betas (core 22/22). Pass.

## Arm T — simultaneous transplant seed

All six remaining centres transplanted at once
(1171 test pair perts/lambdas verbatim), parity
test/neighbour pairs fixed, all Arm E centres
excluded from background. Slice read 136 radii x
11 betas: total bad 318/1496, test slice 28/187,
neighbour slice 29/187, core 22/22, centre_bad 0
over all eight centres, non-finite 0. Per-centre
slice bad, simultaneous vs one-at-a-time (1178):
edge 24.2036185899 47 vs 47; right 24.2126185899
36 vs 33; far 24.2156185899 33 vs 45; far
24.2406185899 43 vs 43; far 24.250973929 54 vs 43;
flank 24.25480929495 48 vs 43. Simultaneous
coupling is real but mixed: it improves the
24.2156 centre by 12 states and worsens the
far/flank centres by 11/5, worsens the neighbour
slice 24 -> 29 (right-centre coupling the
one-at-a-time read did not show on the neighbour
slice), and leaves the test slice at 28 (the edge
overlap already seen in 1178). Core max relief
1.31x (left, beta = 1.03); no cure; joint
(test+neighbour) 57, outside the guard by one.

Footprint (morph, GRID): 49/300 bad, worst
min_mm -4028.27568988817. Bad states concentrate
at needle radii 24.2396185899, 24.2486185899,
24.25 and 24.2516185899 (12/12 footprint betas
each) plus 24.2546185899 once — the far/flank
transplant pairs break the footprint the parity
state holds, at every footprint beta. Arm T
therefore does NOT hold under the registered form
(footprint 0/300 and test <= 22 and neighbour
<= 24): all three limbs fail. Simultaneous
parity-everywhere is not a footprint-held state,
and no priced next step is posed from Arm T; the
centre-by-centre campaign remains unpriced as an
acceptance campaign, now with the simultaneous
seed itself footprint-broken as further evidence.

## Arm A — da/sigma guarded core anchor

240 evals at beta = 1.025, joint radii, da+sigma
keys + lambda variable (13 vars), subset guard
<= 6 (parity subset 4 + 2). Only 37/240 evals
landed inside the subset guard. Best guard-held
(eval 163): subset bad 6 (test 4, neighbour 2),
centre_bad 0, core 2/2 bad at anchor, max relief
1.48x (left core -3202.2007350646463 ->
-2164.1683797807814). Best overall (eval 75):
subset bad 4, core 2/2, max relief 1.29x. No cure,
no material movement: the responsive da/sigma
channels, solved under the guard at the anchor,
buy less than 1.5x core depth. The 1180 ablation
signal (da-zero cures one core state core-only)
does not survive as a guard-bounded anchor solve
in this form. Arm A closes as posed; its
replicated/cycle stage-1 forms did not run.

## Arm G — guard-constrained cycle

### G-span (right-core spanning, half cycle)
330 evals, 11,220 screens. Best joint 178 -> 150
(test 119, neighbour 31), core 22 -> 21, one cure
(left core, beta = 1.005, +48.04616371629152) —
but centre_bad 9 and joint 150: zero of 330 evals
landed inside the guard. Raw cures occurred in
99/330 evals and raw max relief reached 89.59x,
all slice-destroying, exactly the 1180 pattern.
Guard-constrained fitness improved the joint count
by 28 states (400.71 screens/state) without ever
approaching the guard. Not material; closes as
posed in this cycle form.

### G-alt (alt-left blend, half cycle + stage 1)
Stage 0: 330 evals, 11,220 screens, seeded from
parity (alpha = 0) with per-knot alpha variable.
971/990 total alt evals (stage 0 + stage 1) landed
inside the guard. Two material evals, both in
stage 0: eval 33 (knot beta = 1.02, alpha = 0.6 at
that knot, alpha ~0.03 at knot 1.025, 0 elsewhere)
joint 51 (test 27, neighbour 24), centre_bad 0,
core 22/22, left-core beta = 1.02 depth
-1096.5325520578992 -> -18.299773147499764
(59.92x relief, near-cure depth); eval 273 joint
51, max relief 10.64x. This is the first material
core movement inside the guard in the pose line:
per-knot alpha (blend depth varying by beta)
keeps the slice cost at +5 joint states where the
global alpha = 0.6 blend of 1180 cost joint 107.
The mechanism is the beta-localised blend: demand
relief applied only at the shallow core betas.
Best-by-key state after stage 0: joint 46
(test 22, neighbour 24), core 22/22, score
-126720.36561887205 (score-only improvement on
parity), guard-held, max relief 1.08x.

Stage 1 (chosen at the gate as the sole positive
arm): one full cycle, 660 evals, 22,440 screens,
seeded from the stage-0 best. Best joint/core did
not move (46/22 at every knot); best score improved
to -126717.20124568911 (eval 936, alphas
0.004-0.070 across knots, worst finite core
-5965.976282248656 vs parity -6076.19899599409);
no material eval occurred in stage 1. The progress
rule (core removed >= 1, or states removed >= 5 at
<= 5,000 screens/state) refused further cycles:
states removed 0, core removed 0, rate undefined.
Deepening from the guard-held best did not
reproduce the material basin; the material states
sit at joint 51, off the best-by-key path, and the
registered deepening seeded from best, not from
best-material — stated plainly as the cycle form's
limit, not hidden.

## Best state

Parity stands as the banked footprint-held state:
joint 46/374 (test 22/187, neighbour 24/187),
centre_bad 0, core 22/22 bad, footprint 0/300 GRID
banked, flank mp +2.2366671446669317e-05 banked.
The Arm G alt best-by-key state matches parity's
counts (46/22/24, core 22/22) with a better score
(-126717.20124568911) but has no footprint read
and is not adopted. Full table:
p1182_best_state.json. No final candidate
evaluation ran (no K1 core/guard state).

## Anatomy and what it means

Three deciding reads, three answers. Simultaneous
transplant: coupling from all centres at once is
mixed on slices and breaks the footprint at the
far/flank needle radii — parity-everywhere fails
acceptance on footprint as well as cores. da/sigma
anchor: the responsive channels under guard buy
< 1.5x — channel response is not guard-bounded
leverage. Guard-constrained alt-left: beta-localised
blend depth is the first guard-bounded core lever
measured — 59.92x relief at the shallowest core
state for +5 joint states, where every global form
paid +40 or more. The core obstruction is still
22/22 bad in every guard-held state and the right
core radius has still never been cured inside the
guard; but the demand/slice decoupling is now
shown to be partly a schedule-uniformity artefact:
relief applied per-beta, at the betas where the
core is shallow, does not decouple the same way.

## What remains (logical and wild)

Logical, priced deciding reads first:
- Material-seeded guard cycle: one full alt-left
  cycle (60 evals/knot, 22,440 screens) seeded
  from the banked best-material state (joint 51,
  alpha = 0.6 at beta = 1.02) instead of best-by-key,
  guard in the key as here, objective core cure
  inside guard; alpha-refinement reads around the
  material knots first (9 joint reads = 3,366
  screens) if a cheaper gate is wanted. Final
  evaluation on a K1 state: ~830 screens +
  2,679 refined (1180 form). This is the campaign
  the K1p relief limb prices; it is not run here.
- Per-knot alpha profile design: alpha as a
  designed function of beta against the
  non-monotonic core depth profile (deep at
  beta = 1.045 left, shallow at 1.02 left), demand
  reads per knot before construction — the
  schedule re-pose below in blend form.

Wild:
- Global schedule re-pose against the
  non-monotonic core depth profile, now with a
  measured per-beta relief point (alpha = 0.6 at
  beta = 1.02, 59.92x at joint 51) as its design
  anchor; needs a demand-read design before any
  construction charge.
- A write form whose da/sigma interior jet cancels
  at pair-interior radii by construction: Arm A's
  < 1.5x guard-bounded response weakens the
  channel-leverage premise; unpriced, needs a form
  design that states why construction beats solve.

## Incidents

I-1182-1: driver crashed with KeyError 'max_im' in
det_from_record when initialising the Arm G alt
search from the EC record, after the G-span cycle
had banked (spend 21,550 screens). Fixed with a
default; resumed from banked state, span cycle not
re-spent, no deciding read affected. Final spend
is exactly EC + Arm T + Arm A + Arm G stage 0
(32,770) + stage-1 cycle (22,440) = 55,210 screens.
Inherited p752 RuntimeWarning only; no guard
softened, no lost pre-charges.
