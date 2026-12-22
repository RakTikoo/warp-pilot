# Phase 1117 — THE HOST-VARIABLES BUILDER:
# SCOPING MEMO

The pose in full is the registration
(`p1117_registration.md`); this memo records
what the scoping measured, cell by cell, the
anatomy, the campaign price, and the incidents
on its face.

## The pose, in brief

The design variables are the host's own
carriers (a, m, S) — 943's host as banked in
982's member — in two parametrisations of one
host family: the KNOT-VALUE form (the carriers
are CubicSplines on the host grid rg, 127,002
knots over [0, 31.75]; the variables are knot
values; a trial host is the CubicSpline rebuild
of the perturbed values — the host's own form)
and the STATE form (z[45] + pieces + shelves
through build_pieces940, the low-dimensional
generating parametrisation, held in the pose
for campaign use). σ is not a builder variable
(build980's σ base is None; the member's σ is
write-carried) — the write sector (376 writes +
3 s_redesigns) is held fixed verbatim, as are
the grid, the claim speeds, the certificate
route (that_mp987 only), and the audit sets.
The floor F = 1e-08 (target 5e-08) is posed at
construction; B rows are in the design loop
from the first evaluation; off-lattice checks
are in-design; per-leg caps in 1113's form.
DEFINEDNESS BY CONSTRUCTION: the carriers'
support is the whole grid, so every sample of
every cell sits strictly inside support at
every trial state — support-undefinedness, the
failure mode the CCW genus first had to solve,
does not exist in this genus; definedness can
still fail by Type-I loss, which the reads
judge. COMPARISON: a builder output is judged
on the member's own registered audit sets, with
983's clause-(3) comb cells as the binding test
set and the member's defended properties
(recount 0/0, Tier_M, β_op = 1.0) as the
comparison floor — inputs to nothing, floors to
everything. The scale-freeze fix is carried
(cap scales floored at working range; variable
scales from measured carrier ranges).

## Entry controls (stage 0) — ALL PASS

- EC-M1: spec identity exact (376 writes +
  3 s_redesigns).
- EC-69: the four kill cells re-selected by
  rule from 987's bank + 983's verdict; bounds
  identical to `p1113_baselines.json` at every
  digit.
- EC-B1: the zero-perturbation rebuild
  reproduces the banked carriers' value/d1/d2
  at all 28 read radii (7 per cell × 4 cells),
  all carriers, all orders — max diff 0.0. The
  builder path IS the host's own form.
- EC-M2: baseline certificate reads at the four
  cells reproduce `p1113_baselines.json` through
  BOTH the build980 path and the builder path
  (8 reads, each exactly 21 refined; None/inf
  patterns exact; all |Δ| inside the comparison
  bars).
- EC-F: foreign spend files (1049/1108/1113/
  1115) byte-identical at close.

One builder rebuild costs 0.023 s wall
(measured) — the builder's unit operations are
cheap; nothing in this phase was priced by
machinery.

## The kill-test (stage 1)

Variables per cell (registered before any
deciding read): the three carriers' knot
values at the cell's 7 certificate read radii
(samples + stencil radii, by index arithmetic)
= 21 variables; all other knot values, all
writes, all redesigns held. Solve: 1113's
FD/LP ascent (central FD, lexicographic
acceptance, D-guard rows in the LP and as an
acceptance filter, radii ladder, ≤ 12
iterations), plus the registered separability
table (one-sided probes at +h_c and +100·h_c
per variable). Deciding reads on that_mp987
judge (L) sampled_m defined and ≥ +5e-08, and
(G) floor_D within the cap allowance of the
EC-M2 baseline. One deciding read per cell was
spent (the best state; no alternate fired
anywhere — at KT-2 the best state was the
final state; at the stalled cells no probe
state satisfied the registered alternate-(b)
condition on the f64 read).

### KT-1 — the comb address (thin_sec, β = 1; baseline m undefined): (L) ✗ (G) ✓

The ascent stalls at iteration 1
(guard-reject ×4): every LP step at every
radius spends the f64 D guard. The table says
why. On the f64 route the base state defines
3 of 9 samples; a/m-knot probes raise the
defined count to 6 but LOWER the min margin
(best positive Δmin_m over all 21 variables at
either scale: +1.1e-13); the a carrier's
centre-knot response is steeply negative
(−0.478 per h_a, linear to −47.8 at 100·h_a);
and every S-knot probe is catastrophic —
defined count 0, Δmin_D −0.12 at h_S and
−1.2e3 at 100·h_S. There is no favourable
direction in the table. The deciding read of
the best (unmoved) state reproduces the
baseline: sampled_m None, floor_D −6.83e-22.
Host motion at this address does not create
the level; its strongest channel (S) spends
the D leg at ~1e10× anything it could buy.

### KT-2 — the deepest level (band_left, β = 0.1363; baseline −426.406): (L) ✗ (G) ✗

The builder MOVES — the only cell where it
does. Two accepted steps (the deltas
concentrate at the cell's right edge:
a@50480 +5.04e-05, m@50320 −1.22e-03,
m@50480 +1.22e-03; S untouched), all 9 samples
defined, f64 min margin −427.4 → −309.1; a
third iteration stalls (no-improve ×4). The
deciding read: sampled_m −308.23713410156086
(+118.17 of genuine level movement — real,
and less than the CCW genus's +319 at this
same cell), B_m still inf, and the D floor
spent to −1302.102967634854 against the
baseline's −225.03984183632403 (allowance
22.50): sampled_D unmoved (1.037e-10 vs
1.048e-10) while B_D multiplied ×5.8
(225.04 → 1302.10). The separability table
shows the mechanism: only 2 of 21 variables
have a positive level response at 100·h —
both at the cell's right-edge knot (a@50480:
+91.6; m@50480: +0.049) — and the motion that
lifts the level is precisely the motion that
inflates the D variation between the samples.
Level and variation are the same motion here.

### KT-3 — the hairline cell (thin_sec, β = 1; needed move 5.02e-08): (L) ✗ (G) ✓

The ascent stalls at iteration 1
(no-improve ×4): every LP trial at every
radius fails the true-read lexicographic
acceptance. The table is decisive about the
genus, not the ascent: ALL a-carrier and
m-carrier responses are negative (the a
centre/edge knots at −0.478 per h_a, linear);
the only positive entries in 21 variables are
two S-knot probes at +1.64e-10 — computed over
the 3 samples that SURVIVE the probe (the
probe itself drops the defined count 9 → 3),
a survivorship artefact, not a level response,
and still 300× short of the needed move. S
probes generally destroy definedness at this
address (ndef 3–7) at D costs to −1.2e2. The
deciding read reproduces the baseline at diff
0.0 (sampled_m −1.872642766418902e-10,
floor_D −7.45e-25 = baseline). At the cheapest
discriminator in the record, the host's own
carriers cannot move the level at all — their
response at this address is a definedness
response, and it is adverse.

### KT-C — the doorway control (not in the bar)

Stall at iteration 1 (guard-reject ×4); the
deciding read reproduces the baseline exactly
(floor_m −0.37299550473583537). The table
names the wall's mechanism in builder
variables: the doorway's one level-moving host
variable (S@18480, +3.37e-08) spends D at
−0.167 per h_S and −1.67e3 per 100·h_S —
~5e7× the level it buys. 1049's B_m wall
stands against the builder genus too,
unchanged at every digit.

## The anatomy, in one paragraph

Across all four addresses the same signature,
now measured on the host's own carriers: the
m level and the D variation DO NOT SEPARATE.
S-knot motion spends D at 1e7–1e10× the level
it buys (KT-1, KT-C, KT-3); a-knot motion at
the thin_sec cells is steeply level-negative;
at the one address with a genuine positive
level response (KT-2's shelf edge) the
response is real (+118 on the deciding read)
and inseparable — the same edge motion
multiplies B_D ×5.8 and still lands 308 short.
This is 1108's level-vs-variation signature,
1113's non-separability (level-vs-level across
legs), and 1115's policed paralysis, exhibited
by a fourth variable family. The conserved
quantity is a property of the member's FIELD
at the comb addresses, not of the family posed
against it: needle writes, covering writes in
both ascent forms, zone carriers, and now the
host's own (a, m, S) knot values all meet it.

## What the continuum-first route has left (stated plainly)

Decided: repairs (closed); zone-scale design
(1108, V3); member-scale writes, blind ascent
(1113, S2) and variation-in-objective ascent
(1115, K2); the host-variables builder in the
knot-value form at cell scale (this phase,
S2). NOT posed: (a) the builder in its STATE
form (z/pieces/shelves — window-scale host
redesigns rather than knot values; held in
this phase's pose, untested by this kill-test,
which used the knot-value form) — the one
unposed parametrisation of the same host
family, with the measured reason to doubt it
discriminates (the wall has tracked the field
across four genera, not the parametrisation)
stated, not suppressed; (b) band-joint builder
poses — the campaign form priced below, whose
premise (a separable response at a cell) is
what this test measured absent; (c) a changed
base — a different host/member altogether,
which is outside Gate-69's reopening condition
as posed (a successor to THIS member); (d) the
certificate's own terms (F, the B form), which
are not design variables under the standing
discipline. Gate-69's reopening condition —
a successor designed against the continuum —
has now been attempted in every form the
programme has named except (a), and (a) is a
parametrisation of the host this test's
anatomy gives no positive reason to expect
relief from.

## The campaign price (stage 2; p1117_price.json)

Measured units: one cell certificate read 21
refined (identical to 1113's — the builder's
read is the same certificate); f64 solve
incl. separability 1,998 points/cell (20
screens/cell); deciding reads 1 per kill-test
cell; this kill-test in full: 252 refined /
80 screens / 0 audits (entry controls 168 of
the refined; the marginal 4-cell test 84
refined). Campaign, on 1113's census and
per-cell certificate price (126 refined/cell,
6 reads) with the builder's own lines added:
Tier 1 (1,040 cells) 131,040 refined / 31,200
screens; off-lattice guard +25% (32,760);
entry controls 500; the state-form equivalence
control (40 cells, both parametrisations)
5,040 refined / 1,200 screens; Gate-69
re-entry at 983's recorded cost (28 audits /
10,366 screens / 6,023 refined); source-image
allowance 5,000 refined. **Tier 1 totals:
28 audits / 180,363 refined / 42,766 screens.
Tier 1+2: 28 / 1,408,863 / 276,766.**
Coupling measured: adjacent cells share
exactly the boundary knot; a knot value's
spline influence decays over ~±10 fine knots
(±0.0025) against cell widths 0.01–0.07 —
nearest-neighbour coupling only, so per-cell
solves become per-band joint solves: the
solve lines carry the ×2–3 risk factor 1113
stated for host variables, STATED, not folded
into the totals. The member-wide completion
bound restates at ~6.2M refined (same per-cell
certificate price). A successor kill-test (any
re-pose — e.g. the state form at the same
cells and bar) prices at ~250 refined /
100 screens.

## Incidents

- **I-1117-1 (registration clarification,
  stage 0):** the registration's variable radii
  were stated as radii; the certificate
  computes its read radii in float arithmetic,
  landing within ~1e-15 of the grid knots
  (e.g. 2.6525000000000003 vs the knot 2.6525).
  The variable subsets are therefore defined
  by INDEX arithmetic on the grid (offsets
  0, N/4, 3N/8, N/2, 5N/8, 3N/4, N over the
  cell's N knot intervals, N divisible by 8 at
  all four cells) — the same 7 radii to within
  float representation. No subset, cell, or bar
  changed.
- **A-1117-1 (registration amendment, before
  stage 1):** the scale rule as first
  registered (h_c = max(L_c, 1e-6·W_c, 1e-12))
  produced, at KT-2/KT-C, boxes exceeding the
  carrier's own global range (stage-0 record:
  box_S = 131.96 against W_S = 1.0376) — a
  scale set from a local extreme, the defect
  the scale-freeze fix exists to prevent.
  Amended before any stage-1 read: h_c =
  max(1e-6·W_c, 1e-12) at every cell (u_c =
  100·h_c, box_c = 300·h_c); L_c is measured
  and reported but no longer sets a scale.
  The bar, the cells, and the variable subsets
  are unchanged.

## Spend

0/20 audits, 80/3,000 screens, 252/1,200
refined, 7,992 f64 points. Within every cap.
Nothing here changes 982's member's standing
or Gate-69's refusal.
