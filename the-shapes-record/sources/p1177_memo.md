# Phase 1177 memo — JOINT RE-TEST FROM PARITY AND ALT-LEFT DEMAND KILL-TEST (POSE LINE)

**VERDICT: K2 FAIL (GRID footprint strength; slice
f64+mp).** Arm L's joint re-test from the banked
22/24 parity state removed zero states in its
priced cycle: joint **46/374 -> 46/374** (test
22/187, neighbour 24/187 throughout), rate
undefined, stopped per registration. Arm W's
relief gate **passed** — under all-jet guards the
alt-left demand is feasible at all three anchor
betas at max|ds2| = **0.9771850572583758**, a
4434.38x fall vs standing 4333.209365626311, no
guard bound-active — but its interpolated slice
seed reads **86/187**, far above the 22/187
seed limb, so Arm W meets no K1p limb. Under the
registered K2 disjunction (joint stall above 23
at decaying-to-zero rate AND Arm W gate/seed
failure) the verdict is K2. Stated precisely:
the demand relief did **not** relocate into the
guarded jet channels; what failed is the
demand-min state's slice quality. No campaign
priced. Evals-to-clean unmeasured. Spend
{4 audits / 57,132 screens / 2,678 refined} vs
caps {40 / 150,000 / 4,000}; stage-0 spend
{0 / 11,367 / 0} inside sub-cap {4 / 20,000 / 600};
no guard softened; no pickle; results ~1.5 MB.

Scope on the face: Arm W demand reads are centre-
radii reads at three anchor betas under the
registered guards; the slice seed is a full
187-state test-slice read with the neighbour pair
fixed at parity. Neither is a footprint or
continuum result. Arm L carries are GRID
footprint / slice f64+mp strength.

## Entry controls

EC-PARITY-46 reproduced the banked 22/24 state
through this phase's joint evaluator: joint 46,
test 22, neighbour 24, centre_bad 0, bad-state
keys exact vs 1176 survivor_keys, score
-126724.37141789301, score diff +1.46e-11 (inside
the A-1166-1 bar), worst finite
-7549.414852571455, non-finite 0.
EC-ALTLEFT-DEMAND reproduced 1176's banked
alt-left perts at beta = 1.025: max|ds2| =
72.86253975862348 exactly, bad_states 0,
per-radius min_mm_ec exact, score diff 0.0.
Both pass.

## Stage 0 and gate dispositions

Arm L gate passed on the EC seed read (46 = 22 +
24 reproduced exactly; joint solve seeded from
the banked state).

Arm W demand-min under all-jet guards
(max|ds2| <= 1000, max|dsg2| <= 3837.769332766884,
|da2|, |dm2| <= 500), 600 evals per anchor beta:

| beta | feasible | demand max\|ds2\| | ratio vs stand | best eval |
|---|---|---|---|---|
| 1.025 | yes, 0 bad | 0.9771850572583758 | 4434.38 | 578 |
| 1.0 | yes, 0 bad | 0.9771850572583758 | 4434.38 | 1 |
| 1.045 | yes, 0 bad | 0.9771850572583758 | 4434.38 | 1 |

The beta = 1.025 solution is itself feasible at
betas 1.0 and 1.045 (seed eval 1 at both, never
beaten in 600 evals), so one pert pair serves all
three anchors and the interpolated seed is that
pair at every knot. Guard reads at the solution:
max|dsg2| = 3381.781687792044 (bound
3837.769332766884, not active), max|da2| =
280.9110033977693, max|dm2| = 164.46316070022908
(bounds 500, not active). Minimum read-radius
margin per anchor: 1.0364337328264392 (1.025),
0.6811989511586383 (1.0), 0.8381633366533119
(1.045). Relief gate passed at every anchor
(demand << 2166.6046828131555 threshold).

Slice seed (alt-left pair replacing the test pair,
neighbour fixed at parity, 17 test radii x 11
betas): **86/187 bad** (44 test radii + 42 extra
radii), centre_bad 0, score -239543.186479577,
worst finite -8420.53280417602, non-finite 0,
survivor reads movable. Bad radii are broad, not
core-localised: 24.2061185899, 24.2071185899,
24.2074588316, 24.2061082273, 24.2071289525 and
24.2086289525 bad 11/11; the standing core radius
24.2057783482 bad 7/11. Seed limb failed
(86 >= 22) by a wide margin. Both gate
dispositions filed in p1177_stage0.json before
stage-1 spend.

The demand-min objective (clean centre radii,
minimise max|ds2|) is now measured to be
slice-blind at this address: it abolishes ds2
demand under guards while producing a state
nearly 4x worse on the slice than the incumbent
it would replace. This mirrors 1169's split seed
(73/187) and closes the alt-left
demand-min-seeded construction as posed; it does
not close an alt-left slice solve seeded
otherwise, which is a different, unpriced idea
(see What remains).

## Arm L trajectory (count, depth, all-in rate)

1,320 candidate evaluations, block DE per knot
(46 vars/knot: both pairs + both lambdas, sigma
0.3 z-cloud, inherited 2x pert bounds, lambdas in
[0, 0.75], key (joint bad, centre_bad, -score)).

- Seed (parity): joint 46, test 22, neighbour 24.
- Cycle 1: joint 46 -> 46, test 22 -> 22,
  neighbour 24 -> 24 (44,880 screens, zero
  removal, rate undefined), stopped per
  registration; cycles 2-3 refused by the
  registered rate rule and did not run.

No evaluation read below 46; only 13/1,320 read
46 at all (incumbent pop seeds plus
score-improving states), modal counts 57-63.
Best state (eval 183, cycle 1 knot 5): joint 46,
score -126436.570834754 (improved 287.80 from
seed at constant count), worst finite
-7549.414852571455 (neighbour slice; depth
unchanged exactly), worst finite test
-6076.19899599409, non-finite 0. Survivors
unchanged: test 24.2057783482 and 24.2074588316
bad 11/11; neighbour 24.2087783482 and
24.2104588316 bad 11/11, 24.2108789525 bad 2/11.
Pert channels remain bound-active (da2/dm2 at
500 both centres; max|ds2| 9339.57 test /
10315.20 neighbour; max|dsg2| 11251.77 / 9516.43).

The coupling that cured a test survivor during
neighbour-first repair does not keep paying at
parity in this form: with both centres jointly
variable from 22/24, one full priced cycle buys
score only. Caveat on the face: this closes the
joint form as posed (46 vars/knot, sigma 0.3
block DE, one zero-removal cycle), not a proof;
small-sigma joint-local search is a different
unpriced idea, as at the single centre (1174).

## Best state final evaluation (joint 46 = 22 + 24)

Morph-route joint slice agreement exact (46 bad =
22 test + 24 neighbour, same keys) with analytic
HO candidate entries for both pairs. Footprint
**0/300 at GRID strength** (worst
+1.0555846747063067e-07, the invariant transplant
state). Offsets 0/96 bad (both centres
+/-0.0005/+/-0.0001; worst margin
+71.04714572537023). Interiors mp over both
slices at anchor betas {1.0, 1.025, 1.045}:
12/102 bad (6 test + 6 neighbour, exactly the
four core radii at the three anchors), worst mp
-7549.414852571451. Flank clean f64 0/12 and mp
+2.2366671446669317e-05, unmoved vs 1176. Zero
unadjudicated hairline directions.

## Slice line full account

Test centre: 147 -> 47 -> 44 -> 37 -> 34 -> 33 ->
26 -> **22** (the last step by neighbour repair
through coupling, 1176). Neighbour centre: 142
(Arm E form artefact) -> 39 (transplant seed) ->
30 -> **24**. Joint from parity: **46 -> 46**,
zero removal. Every centre decays to the same
wall: two core interior radii bad 11/11, depth
~-6100 to ~-7500, marginal rate worsening past
the 5,000/state campaign bar before parity and
undefined (zero removal) at parity. Demand side:
re-addressing abolishes centre ds2 demand under
all-jet guards (4434x at alt-left) but the
demand-min state is slice-poor (86/187), so
demand relief and slice quality are decoupled in
every form measured. The decomposition is sound
and cheap to parity (~105k screens per centre
from transplant seed); nothing measured reaches
clean, and no clean campaign is priced.

## What remains (logical and wild)

Logical:
- Transplant-priced centre-by-centre repair of
  the remaining centres: stage-0 transplant seed
  reads (374 screens each) at the edge centre
  24.2036185899, right centre 24.2126185899, and
  far centres {24.2156185899, 24.2406185899,
  24.250973929, flank} decide transfer before any
  cycle spend; ~105k screens per centre to
  parity-class IF transfer holds as it did for
  the neighbour (1176 pricing). Parity at more
  centres does not by itself break the core-radii
  wall measured here.
- Alt-right all-jet-guarded demand extension +
  slice seed kill-test, same stage-0 form as this
  phase (~11,367 screens): alt-right's unguarded
  demand was 425.8133627039228 (10.18x, 1176);
  whether its seed beats 22/187 is unmeasured.
- Alt-left slice solve seeded from the incumbent
  transplant rather than the demand-min state
  (the seed form is what failed here): kill-test
  first, one slice cycle at 1169 scale (29,920
  screens) against the 22/187 incumbent; no
  construction priced without a seed/cycle pass.

Wild:
- Global schedule re-pose beyond the demand read:
  the schedule forces the centre demand uniformly
  at every knot (1167/1168 anatomy); a schedule
  whose beta-profile is itself a design variable
  is unpriced and needs a demand-read design
  before any construction charge.

## Incidents

- Inherited p752 RuntimeWarning throughout; no
  deciding read affected (EC exactness and
  morph-agreement evidence).
- No other incidents; driver one process,
  resumable records banked at tranche granularity,
  no lost pre-charges.

Ledger not touched.
