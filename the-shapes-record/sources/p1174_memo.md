# Phase 1174 memo — JOINT MULTI-CENTRE DECOMPOSITION KILL-TEST AND SMALL-SIGMA GEOMETRY-LOCAL ARM (POSE LINE)

**VERDICT: K2 FAIL (GRID footprint strength; slice
f64+mp).** Both arms stalled at the seed on the test
centre's slice: Arm L (joint two-centre solve) held
joint **168/374** (test slice **26/187**, neighbour
slice **142/187**) with zero joint removal in cycle 1;
Arm S (small-sigma geometry-local, sigma 0.03) held
**26/187** with zero removal in cycle 1. Every arm
therefore stalls >= 20/187 on the test slice (K2
line), no K1/K1p limb is met, and the
single-centre-plus-neighbour decomposition closes as
posed. The footprint guard held in final evaluation
(**0/300 bad at GRID strength**, worst
+1.0555846747063067e-07, the invariant transplant
state), centre states clean, offsets **0/48 bad**,
flank clean f64+mp (+2.2366671446669317e-05), zero
unadjudicated hairlines; but neither slice is clean
(test interiors 14/102 bad at mp, worst mp
-6076.198995994094; joint morph slice 168/374 bad),
depth did not fall, evals-to-clean is unmeasured, and
the marginal rate is undefined (zero removal both
arms). No campaign is priced. Spend
{4 audits / 77,286 screens / 2,678 refined} vs caps
{40 / 150,000 / 4,000}; stage-0 spend
{0 / 1,309 / 0} inside sub-cap {4 / 20,000 / 600};
no guard softened; no pickle; results ~2.8 MB.

## Entry controls

EC-1171-BEST reproduced through 1171's eval_ho: bad
26 (26 test + 0 extra), centre_bad 0, bad-state keys
exact, score diff +1.46e-11 (inside the A-1166-1
bar), worst finite -6076.19899599409, non-finite 1.
Pass.

## Stage 0 and gate dispositions

Arm L (neighbour = right centre 24.2096185899; its
Arm E write support [24.2071185899, 24.2121185899]
reaches survivor radii 24.2074588316 and
24.2078789525):

| seed | joint/374 | test slice | neigh slice | centre_bad | worst finite | non-finite |
|---|---|---|---|---|---|---|
| joint seed (lambda_n = 0) | 168 | 26 | 142 | 0 | -6076.20 | 6 |
| lambda probe 0.375 | 176 | 26 | 150 | 0 | -6076.20 | 0 |

The joint seed reproduces the incumbent exactly on
the test slice (26/187, seed exactness as
registered). The decomposition baseline is the
finding: **the neighbour centre's own slice stands at
142/187 bad in its Arm E form** — footprint-clean
centres are acceptance-dirty, so adding a centre to
the decomposition imports a second largely unrepaired
slice, not a small coupling correction. The joint
seed (168) exceeds the 60/374 count limb; the gate
passed on survivor movability under the lambda probe
(survivor reads moved; test slice count unchanged at
26, neighbour slice worsened 142 -> 150).

Arm S geometry seeds (perts/lambdas verbatim, widths
w*): offsets -/+0.00070 -> 50/187 (edge bad 22,
worst finite -13051.35, non-finite 2); offsets
-/+0.00080 -> 71/187 (edge bad 0, worst finite
-3632.49, non-finite 8). Even +-0.00005 offset moves
are catastrophic as transplant, extending 1172's
stiffness signature to small geometry moves. Gate
passed on the EC seed (26 <= 30; survivor reads also
movable under both perturbations). Both gates filed
in p1174_stage0.json before stage-1 spend.

## Arm L trajectory (count, depth, all-in rate)

1,352 stage-1 candidate evaluations recorded (1,320
registered cycle-1 evals plus 32 partial-tranche
evals before the I-1174-1 restart kill), block DE
per knot (35 vars/knot: 22 test pert + lambda_i +
11 neighbour pert + lambda_n,i; sigma 0.3 z-cloud,
inherited 2x pert bounds, lambda in [0, 0.75]).

- Cycle 1: joint 168 -> 168, test slice 26 -> 26,
  neighbour slice 142 -> 142 (48,960 screens charged
  all-in including the I-1174-1 pre-charge; zero
  removal, rates undefined). Stopped per
  registration; cycle 2/reserve did not run.

The incumbent key was never beaten at any knot: of
1,352 evaluations only 12 read joint 168 (the
incumbent pop seed at each knot plus the duplicated
partial tranche), none with a better score; the modal
counts were 175-180. No evaluation read test slice
below 26 or neighbour slice below 142. Depth
unchanged (worst finite -6076.19899599409,
non-finite 6). Best state is the joint seed itself.
Joint survivors: test radii 24.2057783482 11/11,
24.2074588316 11/11, 24.2078789525 4/11, plus
neighbour radii bad at 10-11/11 betas across nearly
the whole neighbour slice (15 radii at 11/11 or
10/11; centre radius 24.2096185899 clean).
Caveat on the face: this closes the joint form as
posed — neighbour retained in its single-write Arm E
form (width 0.0025, lambda_n free), block DE at
sigma 0.3 in 35 vars/knot, one zero-removal cycle
under the registered stop. It is not a proof that no
joint state cleans both slices; in particular a
neighbour re-posed in the test centre's M2/HO pair
form, or seeded from a repaired neighbour state
rather than the 142/187 Arm E slice, is a different
unpriced construction (see what remains). What the
kill-test does decide: cross-centre coupling freedom
added on top of the incumbent, in this form, buys
not one state on either slice.

## Arm S trajectory (count, depth, all-in rate)

1,540 stage-1 candidate evaluations, block DE per
knot (27 vars/knot as 1172 Arm L; sigma 0.03).

- Cycle 1: 26 -> 26 (26,180 screens, zero removal,
  rate undefined). Stopped per registration; reserve/
  second cycle did not run (zero removal).

Unlike 1172's sigma-0.3 arm, the small-sigma cloud
found score-improving directions at constant count:
403 of 1,540 evaluations read 26/187, and the best
score improved -72458.40 -> -70587.89 (best state at
eval 1447, knot 0; offsets within +-0.000022 of
-/+0.00075, widths 0.00166-0.00176, lambdas close to
1171's). But no evaluation read below 26, and depth
worsened (worst finite -6076.20 -> -9236.34,
non-finite 1). Survivors unchanged: 24.2057783482
11/11, 24.2074588316 11/11, 24.2078789525 4/11; no
extra/edge survivors in the best state. The
small-sigma caveat from 1172 is now closed as posed:
geometry-local search at sigma 0.03, one cycle, buys
score only, zero states, at worsened depth.

## Best state final evaluation (Arm L joint seed state)

Final-evaluation arm selected per registration
section 5 (no K1p arm; test-slice tie 26 = 26, Arm L
preferred). Morph-route joint slice agreement exact
(168 bad, same keys) with analytic candidate entries
(test pair + neighbour write) in the PoseJets route.
Footprint **0/300 at GRID strength** (worst
+1.0555846747063067e-07). Offsets 0/48 bad (worst
margin +90.40697787333903). Test interiors 14/102
bad at mp (six original knot betas), worst mp
-6076.198995994094. Flank clean f64 0/12 and mp
+2.2366671446669317e-05 vs banked
+2.2366671446605732e-05. Zero unadjudicated hairline
directions. (The test-centre part is identical to
1171/1172's final evaluation, as the best state is
the seed; the joint slice and neighbour radii are
new reads under this phase's evaluator and morph
route.)

## Anatomy

The slice line at the test centre stands:
147 -> 47 -> 44 -> 37 -> 34 -> 33 -> 26 -> 26 -> 26.
This phase adds two closures and one baseline fact.
Closures: (i) single-centre-plus-neighbour joint
solve as posed (neighbour in Arm E single-write form)
buys zero states on either slice in a full cycle —
the coupling channel through the neighbour write,
which geometrically reaches two survivor radii, does
not move them under block DE at sigma 0.3; (ii)
small-sigma geometry-local search buys zero states.
Baseline fact: the neighbour slice is 142/187 bad in
Arm E form, so any multi-centre decomposition starts
each added centre ~142 states behind on its own
slice; the joint objective is dominated by neighbour
repair, and at the measured zero-removal rate no
campaign arithmetic exists. Depth remains pinned at
-6076.19899599409 on the test slice; the two core
radii remain bad 11/11 under every form posed,
now including joint coupling and geometry-local
search. No campaign is priced.

## What remains — logical and wild arms registered

Per the charge, the remaining arms are:

Logical:
1. **Full joint multi-centre decomposition**: all
   centres in the joint solve, each centre re-posed
   in the test centre's M2/HO pair form (not Arm E
   single-write) and seeded from repaired states
   where they exist, kill-test first (stage-0 seed
   read of every centre's slice baseline + gate)
   before any full joint solve. The 142/187 neighbour
   baseline measured here is the pricing input: a
   full joint campaign must budget per-centre slice
   repair, not coupling polish.
2. **Neighbour-first repair**: repair the neighbour
   centre's slice standalone (the 1165-1171 programme
   replayed at 24.2096185899) to a 26-class state,
   then re-run the joint kill-test from parity. This
   decides whether the zero removal here was coupling
   absence or baseline asymmetry.

Wild:
1. **Different segment address / global schedule
   re-pose** beyond the demand read: a re-posed centre
   set so the two invariant radii are not interior
   neighbourhoods of a forced jet at all, stage-0
   demand + seed read first (1167/1171 register).

## Incidents

- I-1174-1 (driver service-restart kill): the driver
  was killed by a service restart during
  arm_l_cycle1_k7 after tranche pre-charge (4,080
  screens, 32 evals banked in the trajectory); on
  resume the knot was redone with a fresh tranche
  charge, pre-charge standing and included in cycle
  1's all-in 48,960 screens charged. No deciding read
  affected; banked EC/stage-0/knot records were not
  re-spent.
- Inherited p752 RuntimeWarning throughout; no
  deciding read affected (EC exactness and
  morph-agreement evidence).

Ledger not touched.
