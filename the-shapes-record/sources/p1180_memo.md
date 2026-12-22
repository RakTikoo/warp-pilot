# Phase 1180 memo — THE CORE-RADII KILL-TEST
# (POSE LINE)

**VERDICT: K2 FAIL (prescribed-jet core/slice
reads; parity footprint 0/300 GRID banked, not
re-read).** No mechanism met the registered
guard-bounded material definition: a core cure or
>= 10x finite depth relief with joint bad <= 56
and centre_bad = 0. Raw core movement does exist,
but only by destroying the joint slice: every
mechanism read that cured a core state or relieved
one by >= 10x had joint bad 85–191, against parity
46. Stage 1 therefore did not run, no candidate was
adopted, and evals-to-cure is unmeasured. Spend
{0 audits / 17,124 screens / 0 refined} vs caps
{40 / 120,000 / 4,000}; all spend was stage 0,
inside sub-cap {4 / 20,000 / 600}; no guard
softened; no pickle; results ~1.7 MB.

Scope on the face: entry control, forcing,
scaling and mechanism reads are prescribed-jet
reads on the deleted background. The standing
parity state's footprint/flank carries are the
banked 1176/1177 GRID f64+mp reads; no new
footprint claim is made because no candidate was
carried to final evaluation.

## Entry control

EC-PARITY-46 reproduced the banked 22/24 state:
joint 46, test 22, neighbour 24, centre_bad 0,
bad keys exact vs 1176 survivor_keys, score
-126724.37141789301, score diff +1.46e-11
(inside A-1166-1), worst finite
-7549.414852571455, non-finite 0. Both test core
radii are bad at all 11 betas, 26/26 directions
at every core state (572 bad core directions).
Pass.

## Forcing read

At both core radii and every beta, all 26
directions are bad, all 26 are Type-I and
Type-I-free, and max im_over_scale is exactly 0.
This is not a non-Type-I or hairline obstruction:
the EC legs themselves are deeply negative in
every direction. Overall leg minima are
nec -4388.3169468622145,
wec -4391.207947538171,
sec -5213.107454769082 and
dec -6076.19899599409. The worst leg is DEC at
15/22 core states and SEC at 7/22; NEC/WEC are
never the unique worst leg but are also at
-627 or deeper at every state. The shallowest
core state is beta = 1.02, r = 24.2057783482,
min_mm_ec -1096.5325520578992; the deepest is
beta = 1.045 at the same radius,
-6076.19899599409. Depth is non-monotonic in
beta at both radii.

Scaling reads (core set only) show the disease
pre-exists the candidate pair and is amplified by
it. Scaling both candidate pairs to 0 still leaves
22/22 core states and 572/572 directions bad,
worst -3408.958407298491, max relief only 3.29x.
Schedule-depth factors 0.25/0.5/0.75/1.25 likewise
leave 22/22 bad. Test-pair amplitude 0 leaves
22/22 bad (worst -4300.617010469685); amplitude
0.5/0.75/1.25/1.5 also leave 22/22 bad, with
worst depth worsening monotonically at the deep
end. No schedule-depth or write-amplitude scaling
approaches a cure.

Profile-group forcing identifies the responsive
channels. Zeroing the test pair's da keys cures
one core state (r = 24.2057783482, beta = 1.005,
min_mm_ec +231.56826194692306) but worsens the
worst core depth to -7056.796960811261. Zeroing
sigma gives max relief 3.54x at one state;
amplifying sigma to 1.5 worsens worst depth to
-8288.866479895814. Zeroing or amplifying dm or
dS changes core depths by only ~1.00x. The core
response therefore lives in the da/sigma channels;
dm/dS are effectively inert at this address. The
da-ablation cure is a core-only read with no joint
guard read, so it is forcing anatomy, not a
mechanism pass.

## Mechanism responses

### Coupling

Neighbour Arm E: joint 168 (test 26, neighbour
142), core 22/22, 572 bad directions, worst core
-6076.19899599409. Neighbour deleted: joint 191
(test 26, neighbour 165), core 22/22, worst core
unchanged. Against parity, neighbour repair cured
four test-slice states (26 -> 22, the known
non-core coupling) and moved no core state or
direction; the deepest core state is invariant.
One core state (r = 24.2074588316, beta = 1.005)
was 11.01x shallower before neighbour repair
(-521.5077516338952 vs parity
-5740.2334843121325): coupling deepened that core
state while curing non-core survivors. Coupling
does not touch the cores in any guard-bounded
sense.

### Spanning write centred on a core radius

Seed reads (width 2w*, replacing the test pair):
left mean joint 191, left near 190, right mean
178, right near 183; test slices 144–159 against
parity 22. Core states remain 22/22 bad in every
seed (right seeds reduce bad directions to
563/556). Raw depth relief reaches 65.03x at one
state in the right-near seed, at joint 183.

Micro-solves at beta = 1.025 (240 evals/centre,
20-state subset; parity subset bad 4): left best
eval 183, core 2/2 bad, subset bad 12, max anchor
relief 1.25x; right best eval 222, core 2/2 bad,
subset bad 10, max anchor relief 1.14x. Neither
is material in the registered subset form.
Replicated at all knots: left joint 145 (test
116, neighbour 29), core 22/22; right joint 140
(test 106, neighbour 34), core 21/22 with one
cure (r = 24.2057783482, beta = 1.005,
min_mm_ec +42.04741875838147). The spanning form
trades the slice for isolated core depth; in this
form it is not a repair mechanism.

### Demand-relieved alt-left blends

Alpha 0.1 already breaks the slice: joint 85
(test 61, neighbour 24), core 22/22. Joint bad
rises to 118 at alpha = 1.0 (test 86, neighbour
32). Core depth improves monotonically in the
worst-state sense: max relief 59.92x at
alpha = 0.6 (joint 107); alpha = 0.7 cures two
left-core states (joint 106); alpha = 0.9 cures
three (joint 114); alpha = 1.0 cures four
left-core states (betas 1.0025, 1.005, 1.01,
1.02), core 18/22. The right core radius is never
cured at any alpha. Demand relief and slice
quality remain decoupled: there is no blend point
that keeps the slice while touching the cores.

## Best state

The parity state stands: joint 46/374 (test
22/187, neighbour 24/187), centre_bad 0, core
22/22 bad, footprint 0/300 GRID banked, flank mp
+2.2366671446669317e-05 banked and unperturbed by
every candidate support in this phase. Full table:
p1180_best_state.json. No stage-1 search ran
(p1180_search.json records the no-positive-signal
stop); no final candidate evaluation ran.

## Anatomy and what it means

The obstruction is a broad, deep, Type-I EC
failure at the pair-interior radii, present on the
deleted background before the candidate pair is
added, amplified by candidate amplitude, responsive
mainly through da/sigma channels, and invariant
under neighbour coupling at the deepest state.
Every mechanism that moves a core state materially
in raw terms does so by moving the write geometry
or channel balance far enough to break dozens of
other slice states. That is the same
demand/slice decoupling measured at alt-left and
alt-right, now measured at the core address itself.

For the pose line: parity everywhere still fails
acceptance at the cores. The ~630k-screen
centre-by-centre parity campaign is **not worth
charging as an acceptance campaign** on current
evidence: transplant seeds already show the same
two-core anatomy at every centre, neighbour
coupling did not move the test cores, and joint
re-test from parity bought zero. It becomes worth
its price only if a cheaper read first shows either
a guard-bounded core mechanism or simultaneous
multi-centre coupling touching the cores.

## What remains (logical and wild)

Logical, priced deciding reads first:
- Simultaneous transplant seed at all six remaining
  centres (136 centre-slice radii x 11 betas =
  1,496 screens + footprint 300): does coupling
  from all centres at once touch the test cores,
  which one repaired neighbour did not?
- da/sigma guarded core anchor kill-test: 240 evals
  x 34 joint radii = 8,160 screens at beta = 1.025,
  da+sigma keys and lambda variable, joint+core
  objective with the joint guard in the key. This
  tests the responsive channels under the guard the
  ablation read lacked.
- Guard-constrained spanning or alt-left cycle:
  one 60-eval/knot block-DE cycle = 22,440 screens
  seeded from parity (not from the slice-broken
  states), core penalty with joint guard in the key.

Wild:
- Global schedule re-pose: the schedule forces
  centre demand uniformly at every knot and core
  depth is non-monotonic in beta; a beta-profile
  designed against the core states (deep at
  beta = 1.045 left / 1.02 right, shallow at
  beta = 1.02 left) is unpriced and needs a
  demand-read design before any construction charge.
- A write form whose da/sigma interior jet cancels
  at pair-interior radii by construction (the
  channels the forcing read identifies), rather than
  by solve: unpriced, needs a form design.

## Incidents

Inherited p752 RuntimeWarning only; no deciding
read affected, no lost pre-charges, no guard
softened.
