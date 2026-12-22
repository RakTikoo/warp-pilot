# Phase 1178 memo — TRANSPLANT SEED READS,
# ALT-RIGHT KILL-TEST, ALT-LEFT SLICE SOLVE
# KILL-TEST (POSE LINE)

**VERDICT: K1p POSITIVE via Arm T (seed-read
scope; Arm L slice f64+mp, GRID footprint).**
Transplant transfers at **all six** remaining
centres: centre slice seeds 33–47/187, every one
inside the <= 60/187 transfer limb, centre_bad 0
throughout. Arm R's relief gate passed under
all-jet guards (demand 22.87 / 1.69 / 4.20 at
the anchors, no guard bound-active) but its slice
seed read 99/187, failing the < 22 seed limb.
Arm L's alt-left solve moved joint 123 -> 113 in
two cycles and stalled (cycle-2 rate
29,920/state); it did not halve its seed. No
clean slice anywhere; evals-to-clean unmeasured;
no clean campaign priced. The centre-by-centre
parity campaign is priced below from the reads.
Spend {4 audits / 75,178 screens / 3,562 refined}
vs caps {40 / 150,000 / 4,000}; stage-0 spend
{0 / 14,371 / 0} inside sub-cap {6 / 30,000 /
600}; no guard softened; no pickle; results
~2.6 MB.

Scope on the face: Arm T reads are seed reads
(test + centre slices, prescribed-jet route);
Arm R demand reads are centre-radii reads at
three anchors under the registered guards, its
seed a full test-slice read; Arm L carries are
slice f64+mp / GRID footprint strength. No arm
is a continuum result.

## Entry controls

EC-PARITY-46 reproduced the banked 22/24 state:
joint 46, test 22, neighbour 24, centre_bad 0,
bad keys exact vs 1176 survivor_keys, score
-126724.37141789301, score diff +1.46e-11
(inside A-1166-1), worst finite
-7549.414852571455, non-finite 0.
EC-ALTLEFT-DEMANDMIN reproduced 1177's demand-min
perts at all three anchors: max|ds2| =
0.9771850572583758 exactly at 1.025, 1.0 and
1.045, bad_states 0, per-radius detail exact at
1.025, score diff 0.0. Both pass.

## Stage 0 and gate dispositions

All dispositions filed in p1178_stage0.json
before stage-1 spend.

### Arm T transplant seed reads (374 screens each)

| centre | centre slice | test slice | centre_bad | worst finite (centre) |
|---|---|---|---|---|
| edge 24.2036185899 | 47/187 | 28/187 | 0 | -7136.57 |
| right 24.2126185899 | 33/187 | 22/187 | 0 | -7176.78 |
| far 24.2156185899 | 45/187 | 22/187 | 0 | -3589.56 |
| far 24.2406185899 | 43/187 | 22/187 | 0 | -3354.70 |
| far 24.250973929 | 43/187 | 22/187 | 0 | -3330.14 |
| flank 24.25480929495 | 43/187 | 22/187 | 0 | -3356.29 |

Non-finite 0 at every centre. The 39-class
transplant of 1176 is not a neighbour accident:
every remaining centre seeds in the 33–47 band,
comparable to the neighbour's 39, and the test
slice is unmoved (22) at every centre except the
edge, whose pair support overlaps the test slice
and moves it 22 -> 28. Survivor structure is the
same at every centre: two core radii bad 11/11
(the transplanted core disease, e.g. right centre
24.2117783482 and 24.2134588316), one radius
4/11 or less, the rest scattered singles — the
parity-class anatomy, not a new disease. The
flank centre's own slice centre reads (the pair
support covers the flank radius) are large
positive at every beta (min_mm_ec 279.50 to
1313.46); the standing flank margin is a
different state and is watched in final
evaluation below.

### Arm R alt-right demand + seed

Demand-min under all-jet guards (max|ds2| <=
1000, max|dsg2| <= 3837.769332766884, |da2|,
|dm2| <= 500), 600 evals per anchor:

| beta | feasible | demand max\|ds2\| | ratio vs stand |
|---|---|---|---|
| 1.025 | yes, 0 bad | 22.872453129723635 | 189.45 |
| 1.0 | yes, 0 bad | 1.6869076144277393 | 2568.73 |
| 1.045 | yes, 0 bad | 4.203519415773644 | 1030.85 |

No guard bound-active at any anchor (max|dsg2|
3302.25–3741.49 vs bound 3837.77; max|da2| <=
439.35, max|dm2| <= 383.52 vs bound 500).
Relief gate passed at every anchor. Slice seed
(anchor-interpolated alt-right pair, lambda = 0,
neighbour fixed at parity): **99/187 bad** (55
test + 44 extra), centre_bad 0, worst finite
-8115.15639853246, non-finite 3, survivors
movable. Seed limb failed by a wide margin —
the same demand-min slice poverty as alt-left
(86/187, 1177). Demand relief and slice quality
remain decoupled at both alternate addresses;
the alt-right demand-min-seeded construction
closes as posed.

### Arm L alt-left transplant seed + gate

Seed (1171 test pair perts/lambdas transplanted
to the alt-left centres, neighbour fixed at
parity): joint **123/374** (test 91/187,
neighbour 32/187), centre_bad 0, score
-335635.63, worst finite -9780.85, non-finite 0,
survivors movable. Gate passed on movability
(123 > 92 count limb). The incumbent transplant
seeds far worse at alt-left than the pair
transplant seeds at any Arm T centre: shifting
the pair 0.001 left without re-solving is not
the 39-class move; the neighbour slice also
degrades 24 -> 32 through coupling.

## Arm L trajectory (count, depth, all-in rate)

1,760 candidate evaluations, block DE per knot
(23 vars/knot, sigma 0.3 z-cloud, inherited 2x
pert bounds, lambdas in [0, 0.75], key (joint
bad, centre_bad, -score)).

- Seed: joint 123, test 91, neighbour 32.
- Cycle 1: joint 123 -> 114, test 91 -> 82,
  neighbour 32 -> 32 (29,920 screens, 9 removed,
  3,324.44/state), worst finite -13047.16.
- Cycle 2: joint 114 -> 113, test 82 -> 81,
  neighbour 32 -> 32 (29,920 screens, 1 removed,
  29,920/state), worst finite -12366.66.
  Cycle 3 refused by the registered rate rule.

All-in stage-1 rate 59,840 / 10 = 5,984/state.
Best state (eval 1706, cycle 2 knot 0): joint
113, test 81, neighbour 32, centre_bad 0, score
-308079.55, non-finite 0. Survivors broad, not
core-localised: test radii bad 11/11 at
24.2061185899, 24.2071185899, 24.2074588316,
24.2061082273, 24.2071289525, 24.2086289525;
neighbour core radii 24.2087783482 and
24.2104588316 still 11/11. Halving limb failed
(113 > 61.5) by a wide margin; Arm L stalls as
posed. Caveat on the face: closes the alt-left
transplant-seeded slice solve in this form (23
vars/knot, sigma 0.3, two cycles), not a proof.

## Best state final evaluation (Arm L, joint 113)

Morph-route joint slice agreement exact (113 bad
= 81 test + 32 neighbour, same keys). Footprint
**5/300 bad at GRID strength**, all at the edge
centre radius 24.2036185899 (betas 1.0, 1.005,
1.01, 1.015, 1.035; worst min_mm
-1619.1227825714059) — the alt-left state breaks
the footprint guard the parity state held.
Offsets 32/132 bad. Interiors mp over both
slices at anchors {1.0, 1.025, 1.045}: 33/102
bad (24 test + 9 neighbour), worst mp
-8115.855220758026. Flank clean f64 0/12 and mp
+2.2366671446669317e-05, unmoved. Zero
unadjudicated hairline directions. The Arm L
best state is not adopted; the parity state
(22/24, footprint 0/300) stands.

## Pricing (nothing run)

Centre-by-centre parity campaign, from the Arm T
reads and 1176's measured per-centre repair
(transplant seed 374 -> 39-class; two cycles
104,720 -> 24/187, all-in 6,981/state decaying):
six remaining centres seeding 33–47, each priced
at ~105k screens to parity-class (two cycles at
the 1176 form), ~630k screens total sequential,
each centre kill-test gated on its first cycle
rate before the second is spent; edge centre
priced with its test-slice coupling (seed test
28) watched as a guard. Parity at all centres
does not by itself break the core-radii wall:
every centre seeds with two core radii bad 11/11
and no measured form removes them, so no clean
campaign is priced. Arm R construction is not
priced (seed limb failed). Arm L continuation is
not priced (stall).

## Slice line full account

Test centre 22/187, neighbour 24/187, joint
46/374, footprint 0/300 GRID — unchanged since
1176; joint-from-parity zero removal (1177).
What changed here: the transplant is measured
to transfer to every remaining centre at
33–47/187 seed, so parity-class slices at all
eight centres are a priced, decomposed campaign
(~630k screens) rather than an open question.
What did not change: two core radii bad 11/11 at
every centre under every form; demand relief at
alternate addresses (alt-left 4434x, alt-right
189–2569x under guards) does not convert to
slice quality in any seeded form measured
(86/187, 99/187, transplant-seeded alt-left
123 joint stalling at 113). The decomposition is
sound and cheap to parity everywhere; nothing
measured reaches clean.

## What remains (logical and wild)

Logical:
- Centre-by-centre parity campaign as priced
  above (~105k/centre, kill-test gated per
  centre), edge centre first or last with its
  test-slice guard explicit. Decides whether
  parity at all centres changes the joint
  picture (coupling cured a test survivor in
  1176; joint-from-parity at two centres bought
  zero in 1177).
- The core-radii question as its own address:
  two radii per centre bad 11/11 under every
  form posed since 1165; a kill-test aimed at
  the core radii alone (demand reads at the core
  radii under all-jet guards, 1168 form) is
  unpriced and needs its demand-read design.

Wild:
- Global schedule re-pose beyond the demand
  read: the schedule forces centre demand
  uniformly at every knot (1167/1168 anatomy);
  a schedule whose beta-profile is itself a
  design variable is unpriced and needs a
  demand-read design before any construction
  charge.

## Incidents

- I-1178-1: driver crashed after the Arm T flank
  read was charged (374 screens) on a radius-key
  rounding mismatch (24.25480929495 vs slice
  radius 24.254809295) before banking that
  centre; fixed and resumed, the flank read
  re-ran with a fresh charge, pre-charge stands
  in the stage-0 total (14,371 vs 13,997
  registered worst case, inside sub-cap); no
  deciding read affected, banked records not
  re-spent.
- I-1178-2: service restart killed the driver
  during final interiors-mp (beta = 1.0 tranche
  charged 34 screens / 884 refined, states
  partially banked); resumed at tranche
  granularity, remaining radii re-charged on
  resume; refined total 3,562 includes the
  pre-charge, inside cap; no deciding read
  affected.
- Inherited p752 RuntimeWarning throughout; no
  deciding read affected (EC exactness and
  morph-agreement evidence).

Ledger not touched.
