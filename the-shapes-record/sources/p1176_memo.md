# Phase 1176 memo — NEIGHBOUR-FIRST REPAIR KILL-TEST AND DIFFERENT-ADDRESS DEMAND READ (POSE LINE)

**VERDICT: K1p POSITIVE via Arm W (demand-read
scope); Arm L between its bars.** Arm W's alternate
addresses relieve the centre jet demand far beyond
the 2x gate at the measured block: W-ALT-LEFT (pair
centred at test - 0.0015) is feasible at
max|ds2| = **72.86253975862348** (59.47x fall vs
standing 4333.209365626311) and W-ALT-RIGHT (pair
centred at test + 0.0015) feasible at
**425.8133627039228** (10.18x fall), every read
radius clean at beta = 1.025. A priced construction
is posed below. Arm L (neighbour-first repair)
moved the neighbour slice **142/187 (Arm E form) ->
39/187 at the transplant seed -> 30 -> 24/187**
with the test slice improved 29 -> **22/187** (below
its standing 26; the 24.2078789525 survivor cured),
footprint held **0/300 bad at GRID strength**,
offsets 0/96, flank clean f64+mp
(+2.2366671446669317e-05), zero unadjudicated
hairlines — but the all-in marginal rate decayed
5,818 -> 8,727 screens/state, above the 5,000 K1p
rate bar, so Arm L alone meets neither K1p's rate
limb nor K2 (count far below the 71 line, removal
never zero). Evals-to-clean unmeasured. Spend
{4 audits / 124,562 screens / 2,678 refined} vs caps
{40 / 150,000 / 4,000}; stage-0 spend
{0 / 18,957 / 0} inside sub-cap {4 / 20,000 / 600}
(includes the I-1176-1 pre-charge, below); no guard
softened; no pickle; results ~2.5 MB.

Scope on the face: the Arm W demand reads are at
the measured block (beta = 1.025) over centre radii
only, as registered. They are not slice, footprint,
or continuum results. The feasible states' other
jets are large (max|dsg2| 3057.90 alt-left,
3101.70 alt-right, under the 3837.769332766884 cap;
alt-right da2 bound-active at -500), so demand may
relocate rather than vanish; the priced construction
carries all-jet demand guards for exactly that
reason. Arm L carries are GRID footprint / slice
f64+mp strength.

## Entry controls

EC-1171-BEST reproduced through 1171's eval_ho: bad
26 (26 test + 0 extra), centre_bad 0, bad-state keys
exact, score diff +1.46e-11 (inside the A-1166-1
bar), worst finite -6076.19899599409, non-finite 1.
EC-NEIGH-SEED reproduced 1174's joint seed through
1174's eval_joint: joint 168/374, test slice 26/187,
neighbour slice 142/187, centre_bad 0, bad-state
keys exact vs 1174 verdict survivor_keys, score diff
-5.82e-11. Both pass.

## Stage 0 and gate dispositions

Arm L neighbour-pair seeds (test centre fixed at
1171 best; joint 34 radii x 11):

| seed | neigh/187 | test/187 | excess | centre_bad | worst finite (neigh) | non-finite (neigh) |
|---|---|---|---|---|---|---|
| arme_pair (lambda 0.375) | 161 | 31 | 5 | 11 | -4641.39 | 0 |
| arme_half (lambda 0.375) | 160 | 27 | 1 | 11 | -5008.72 | 11 |
| transplant1171 | **39** | 29 | 3 | 0 | -7706.57 | 0 |
| arme_pair_lam0 | 161 | 31 | 5 | 11 | -4482.91 | 0 |

The decomposition baseline from 1174 is not a
per-centre repair debt of 142 states: re-posing the
neighbour in the M2/HO pair form seeded with the
test centre's repaired perts/lambdas verbatim reads
39/187 immediately, while Arm-E-derived pair seeds
read 160-161/187 with the centre radius bad at all
11 betas. The repaired state transfers across
centres; the Arm E state does not transfer across
forms. Gate passed (best seed 39 <= 142; survivor
reads movable under every seed). Incumbent
initialised at transplant1171 under Amendment
A-1176-1's re-weighted key (filed after the seed
reads, before stage-1 spend; bars unchanged).

Arm W demand reads (measured block beta = 1.025;
D_stand = 4333.209365626311, gate threshold
2166.6046828131555):

| profile | centres | feasible | demand max\|ds2\| | ratio | gate |
|---|---|---|---|---|---|
| W-ALT-LEFT | 24.2046185899, 24.2056185899 | yes, 0 bad | 72.86253975862348 | 59.47 | **yes** |
| W-ALT-RIGHT | 24.2076185899, 24.2086185899 | yes, 0 bad | 425.8133627039228 | 10.18 | **yes** |
| W-ALT-WIDE | 24.2051185899, 24.2081185899 | no, 2 bad states | 114.52749281508727 (infeasible) | — | no |
| W-SHIFT-LEFT | 24.2051185899 | no, 1 bad state | 2.169547883819338 (infeasible) | — | no |

Both half-spacing-shifted pair addresses are
feasible with large margins at every read radius
(alt-left min_mm_ec 1.92-864.25 across read radii;
alt-right 1.04-742.00). The wide split (±0.0015 at
the standing address) and the single shifted centre
repeat 1168's converse: tiny ds2 is easy,
feasibility binds — each stalled with bad states at
the candidate centres themselves (alt-wide dsg2 at
its cap). Address, not just splitting, carries the
relief: alt-left demand is 4.06x below 1168's
standing-address split2 (295.96) and 5.84x below
alt-right. Both gates filed in p1176_stage0.json
before stage-1 spend.

## Arm L trajectory (count, depth, all-in rate)

3,080 stage-1 candidate evaluations, block DE per
knot (23 vars/knot: 22 neighbour pair pert +
lambda_n,i; sigma 0.3 z-cloud, inherited 2x pert
bounds, lambda in [0, 0.75], amended key
bad_neigh + 10*guard_excess).

- Seed transplant1171: neigh 39/187, test 29/187.
- Cycle 1: neigh 39 -> 30, test 29 -> 23
  (52,360 screens, 5,818/state; guard excess 3 -> 0;
  worst finite neigh -8107.37, non-finite 0).
- Cycle 2: neigh 30 -> 24, test 23 -> 22
  (52,360 screens, 8,727/state; worst finite neigh
  -7549.41, non-finite 0).
- Reserve half-cycle refused by the registered
  budget rule (cumulative 123,677 + 26,180 + 1,400
  reserve > 150,000 cap; the I-1176-1 stage-0
  pre-charge consumed the headroom).

Best state (eval 2946, cycle 2 knot 0): neigh
24/187, test 22/187, centre_bad 0, guard excess 0,
score -126724.37, worst finite -7549.414852571455
(neighbour slice; depth improved from seed
-7706.57 after worsening in cycle 1, still deep),
non-finite 0. Neighbour survivors:
24.2087783482 bad 11/11 betas, 24.2104588316 11/11
(the neighbour analogues of the test centre's two
core radii), 24.2108789525 2/11. Test survivors:
24.2057783482 11/11, 24.2074588316 11/11 only —
neighbour repair cured the test slice's third
survivor (24.2078789525, 4/11 -> 0/11) through the
coupling channel 1174's joint solve could not move.
Best lambdas [0.75, 0.485, 0.396, 0.454, 0.525,
0.642, 0.692, 0.631, 0.614, 0.651, 0.235]; pert
channels bound-active (da2/dm2 at 500, ds1/dsg1 at
6, max|ds2| 10315.20, max|dsg2| 9516.43).

The neighbour slice is repairable standalone and
reaches parity-class counts (24 vs test 22) — the
1174 zero removal was baseline asymmetry plus form,
not coupling absence. But the rate decays exactly
as at the test centre (5,818 -> 8,727/state vs
1171's 8,727 -> 13,090): the last ~24 states are
the two core radii at 11/11, count-invariant in
kind at this centre too. At the cycle-2 rate the
remaining 24 states price naively at ~209k screens
per centre with the rate worsening; no campaign to
clean is priced on that extrapolation.

## Best state final evaluation (Arm L, neigh 24 / test 22)

Morph-route joint slice agreement exact (46 bad =
22 test + 24 neighbour, same keys) with analytic HO
candidate entries (fixed test pair + neighbour pair)
in the PoseJets route. Footprint **0/300 at GRID
strength** (worst +1.0555846747063067e-07, the
invariant transplant state). Offsets 0/96 bad (both
centres ±0.0005/±0.0001; worst margin
+71.04714572536886). Neighbour interiors 13/102 bad
at mp (six original knot betas), worst at the two
core radii. Flank clean f64 0/12 and mp
+2.2366671446669317e-05 vs banked
+2.2366671446605732e-05. Zero unadjudicated
hairline directions.

## Pricing (measured rates; nothing run)

Per-centre repair (Arm L measured): transplant seed
read 374 screens lands a centre at 39/187-class;
two block cycles (104,720 screens) reach 24/187
with the neighbour guard slice held/improved.
All-in stage-1 rate seed->24: 104,720/15 =
6,981 screens/state, decaying (5,818 -> 8,727).
Full joint multi-centre form, priced from this:
each additional centre ~105k screens to parity-class
(24/187) IF the transplant seed transfers as it did
here — unproven for the edge centre 24.2036185899,
the right centre 24.2126185899, and the far centres
{24.2156185899, 24.2406185899, 24.250973929, flank};
a stage-0 transplant seed read per centre (374
screens each) decides transfer before any cycle
spend. Joint re-test from parity (both centres
joint from the banked 22/24 state, 1174 form with
neighbour in pair form): one cycle at 1174 scale
44,880 screens, kill-test first. No clean-state
campaign is priced: core radii bad 11/11 at both
centres and the decaying rate give no measured path
to 0.

Arm W construction (gate pass), alt-left address
first (lowest demand): kill-test demand extension
at betas {1.0, 1.025, 1.045} under all-jet guards
(max|ds2| <= 1000, max|dsg2| <= 3837.769332766884,
|da2|, |dm2| <= 500; 3 x 600 evals x 6 states =
10,800 screens) plus a slice seed read of the
beta-interpolated alt-left pair at its address
(187 screens); construction only on kill-test pass
(demand-min per remaining slice beta 28,800 + joint
slice solve 2 cycles 59,840 + reserve 14,960 +
final evaluation ~650/2,678 refined; total ~104k
screens inside a standard cap set, 1168 pricing
form). Alt-right is the fallback address if
alt-left fails the all-jet guards. If both fail,
demand has relocated into bound-active channels and
the remaining arms are the joint-from-parity
re-test, per-centre transplant seed reads at the
remaining centres, and global schedule re-pose
beyond the demand read (logical and wild both).

## Anatomy

Slice line, both centres: test 147 -> ... -> 26 ->
**22** (neighbour repair cured its third survivor);
neighbour 142 (Arm E) -> 39 (transplant seed) ->
30 -> **24**. Two facts decide the decomposition
question: (i) a repaired centre's state transplants
to a neighbouring centre at 39/187 — per-centre
repair debt is ~39 states at seed, not 142, and the
142 was an Arm E form artefact; (ii) every centre
then decays to the same wall — two core interior
radii bad 11/11, depth ~-7500, rate worsening past
the campaign bar. The decomposition is sound and
cheap to parity; it does not reach clean at any
measured rate. The demand side says the same thing
from the other direction: re-addressed pair
decompositions need 59x less centre jet demand at
the measured block, so the forced-jet interior
neighbourhoods are address-dependent, not intrinsic.

## Incidents

- I-1176-1 (coordinator amendment stop): the driver
  was stopped by the coordinator during the
  alt_right demand profile, after its 3,600-screen
  tranche pre-charge, to file Amendment A-1176-1
  (selection re-weighting) before stage-1 spend.
  The profile re-ran on resume with a fresh charge;
  the pre-charge stands in stage-0's 18,957 and
  consumed the reserve cycle's budget headroom
  (reserve refused by the budget rule, above). No
  deciding read affected; banked EC/seed records
  were not re-spent.
- Inherited p752 RuntimeWarning throughout; no
  deciding read affected (EC exactness and
  morph-agreement evidence).

Ledger not touched.
