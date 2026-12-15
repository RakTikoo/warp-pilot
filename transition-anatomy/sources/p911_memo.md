# PHASE 911 — THE WIDE SHELF

## D3 — THE WIDE SHELF SATURATES

No member is carried. 908's A1 member remains the
standing best, undisturbed. The wide shelf was executed
in full — the ladder past both window edges, the cross
refinements, the extended form on six rungs — and it
reaches strictly better states that it cannot carry:
the on-lattice doorway block falls 78 → 26 at full
floors (r1/r2/r4) and the off-lattice doorway zone
falls 228/230 → 80/79, but every extension that covers
the right-hand target radius creates a NEW bad radius
off-lattice (guard (a), a pre-set bar, not amended),
and the left-hand target radius cannot be covered at
full floors at any depth. Under the registered
standard the write saturates here; the two
obstructions are named below with their addresses.

DESK: NO DATA CONTACT. No ledger append (coordinator
rule). Registration: work/p911_registration.md
(E-911-1..9, amendments A-911-1 and A-911-2 filed
in-phase, on the record).

## Entry control — PASS, diff 0.0

908's carried member re-derived through its own build
path (build905): the z grid, pieces, step legs
(0.9824561403508771 / 0.9822874493927125), objectives,
signature and floors reproduce the banked member
record exactly, and the fresh battery reproduces the
confirmed record — gate debt 208 (doorway 78,
band_left 26, band_right 52, cf_17p4 52), β1-exact
debt 208 with the doorway block 78, F8 refined exactly
1.0, F9 worst +8.211979711590172e-08, eigenvalue read
equal and clearing. The cross-form control also
passes at diff 0.0: the new instrument (build911, the
905 shelf build with the registered-window assertion
removed) at the A1 shelf spec reproduces build905's
state, gate map and eigenvalue read exactly. All 27
registered checks true (p911_entry_check.json).

## The ladder (L1 = 0.9526061696608257 throughout)

| rung | shelf joins | doorway gate/β1 | floors911 | β1 dense worst |
|------|-------------|-----------------|-----------|----------------|
| W0 = A1 | 4.3456185899, 4.5856185899 | 78 / 78 | holds | +8.212e-08 |
| W1 | 4.3131185899, 4.6681185899 | 52 / 52 | holds | +8.212e-08 |
| W2 | 4.3106185899, 4.6706185899 | 52 / 52 | holds | +8.212e-08 |
| W3 | 4.3078185899, 4.6756185899 | 51 / 48 | F3/F5/F8/F9 spent | −2.279 |
| W4 | 4.3056185899, 4.6806185899 | 25 / 24 | F3/F5/F8/F9 spent | −0.564 |
| W5 | 4.3028185899, 4.6846185899 | 18 / 19 | F3/F5/F8/F9 spent | −3.797 |

Per-radius anatomy (the join anatomy, re-read at each
extension as the brief ordered):

- The middle radius 4.6156185899 clears at minimal
  cover (W1) and stays clear — deep interior there.
- The right radius 4.6656185899: 26/26 at W1/W2
  (0.0025/0.005 inside the join — inside is not
  enough), 25 at W3, fully clear from W4 (0.015
  inside).
- The left radius 4.3156185899: 26/26 at W1/W2, then
  26/25/18 (gate) at W3/W4/W5 — classification clears
  only as its margin collapses (obstruction 1).

Neighbouring blocks held at every rung: band_left 26,
band_right 52, cf_17p4 52 on-lattice at both scopes
(β1 band_left 28 where the artefact pair sits, within
the registered {26, 28}).

## The refinement (Amendment A-911-1)

The ladder's anatomy is one-sided — every margin
failure attains at the left radius or below the piece
edge, none at the right radius once it clears — so
A-911-1 (filed after the ladder, before any
refinement read) replaced the registered centre rule
with the cross pairs, deepest full-floors left depth
× clearing right depths:

| rung | shelf joins | doorway gate/β1 | floors911 |
|------|-------------|-----------------|-----------|
| r1 | 4.3106185899, 4.6806185899 | 26 / 26 | holds |
| r2 | 4.3106185899, 4.6846185899 | 26 / 26 | holds |
| r3 | 4.3106185899, 4.6756185899 | 51 / 51 | F3/F5/F8/F9 spent |
| r4 | 4.3131185899, 4.6806185899 | 26 / 26 | holds |

r3 isolates the right side at W3's depth with the
left held safe — and spends the same four floors,
its β1 worst (−1.78 nanaware; −0.2357 in the
dense-step table) attaining at the RIGHT radius
4.6656185899. The depth sickness is per-radius, on
both sides, not a left-only artefact.

## Obstruction 1 — the left radius has no depth

r = 4.3156185899 sits 0.0156185899 above door_a
(a = 4.300000000000001). That is its whole budget.
At depths the floors survive (≤ 0.005 inside, W1/W2)
it reads 26/26 — the join's stencil footprint still
covers it. Deeper, classification partially clears
(25 at W4, 18 at W5) but the radius's own DEC
collapses under the straddle of the compressed first
sub-ramp: −2.2786697994305185 at W3 (0.0078 inside),
−0.5637424748890508 at W4 (0.010 inside), and at W5
the failure moves to the refined radius just below
the piece edge (4.2956185899, β1 worst
−3.797006900976762; the radius's own dense-step DEC
−0.003320475436314265). F3 (gate Tier M −0.0090 /
−0.0220 / −0.0032 at W3/W4/W5), F5, F8 and F9 spend
at every depth past W2. No left depth both clears
the radius and holds the floors. The budget is set
by door_a's position — the geometry coordinate, not
the shelf's — so this radius is outside the wide
shelf's write class.

## Obstruction 2 — covering the right radius creates a new one

The irr-family radius r = 4.700973929 sits 0.0135
above the ramp top s_lo = 4.6875, clean on the A1
baseline at both scopes. Covering 4.6656185899
requires the right join above 4.6656185899 — inside
4.700973929's stencil footprint (the footprint's
reach lies between 0.0354 and 0.05 by these reads:
A1's join at 4.5856185899, 0.1154 away, leaves it
clean; every join from 4.6681185899 up flips it).
Every right-covering extension read under the
extended form flips exactly 3 of its 26 directions
at BOTH scopes (w1, w2, r1, r4), rising to 7 gate /
6 β1 at the deepest join (r2, w5; x2 =
4.6846185899). The failure is a function of x2
alone: r1 and r4, differing only in x1, read the
identical 3/3. Guard (a) — no new bad radius, the
no-displacement bar of E-911-5 — therefore fails on
all six extended rungs, and no rung is
carriage-eligible. (a) was deliberately NOT amended:
the 3 directions are new classification debt created
by the write, displacement in miniature, and the
programme's rule is that debt is cleared, not moved
(905's B1 accounting). Also reported under (a)'s
growth list, not a failure: the below-edge mid
radius 4.2906185899 deepens on every extension
(20 → 25 gate, 23 → 24 β1) as the first sub-ramp
compresses — growth at an already-bad radius.

## The guards, and Amendment A-911-2

Guard (c) as filed (out-of-block == 52, blocks
re-derived from the CANDIDATE's anatomy) mis-measured
its stated purpose: on r1 it read 81, of which 26
points were the unchanged mid radius 4.6906185899
reclassified purely because the candidate's doorway
block had shrunk. A-911-2 (filed after r1's extended
read, before any selection) corrected (c) to the
baseline's extended blocks, the 793 instrument-repair
form. Corrected, (c) PASSES on all six rungs: the
only bad points outside the baseline blocks are the
cluster radii themselves (mid 24.1906185899, irr
24.200973929) at exactly 26 per family per scope —
the genuine cluster shell is untouched, and nothing
leaked past the write's support. The remaining
guards pass everywhere they were read: (b) the zone
total collapses 228/230 → 80/79 (gate/β1; 84/81 at
W5); (d) no unexplained negatives — every flagged
point adjudicated exact-clean or in-block (4
adjudications per scope at W5, all resolved); (e)
in-scope blocks held exactly. Both (c) values, as
filed and corrected, are banked per rung in
p911_guards_correction.json and carried in the
verdict record. The correction changes no outcome:
guard (a) refuses every rung on its own.

## F11 — not read, and why

F11 is owed on a selected candidate; the selection
is empty (no floors-holding rung passes the guards),
so no threshold read was run and none is owed under
E-911-6. For the record: the threshold address
r* = 4.5156185899 is strictly interior to the shelf
on every rung read (≥ 0.15 from either join), so the
interior half of F11 holds throughout; the onset
half was not put at risk on a state that cannot be
carried. 908's Stage-2 read stands undisturbed: the
β>1 onset is GONE at r* on the standing best (A1),
which this phase did not modify.

## The best reached state (NOT carried)

r1 — shelf [4.3106185899, 4.6806185899,
L1 = 0.9526061696608257] on the A1 member, rung-2
geometry: on-lattice gate debt 156 (doorway 26 = the
left radius alone; band_left 26, band_right 52,
cf_17p4 52), β1-exact 158 (doorway 26; band_left 28
with the artefact pair), step legs
0.9868421052631579 / 0.9866734143049932, zone 80/79,
cluster 52 per scope untouched, all floors911 held
with spent []. It is refused on guard (a) alone:
3 directions at irr 4.700973929, each scope. r2 and
r4 read identically on-lattice (r2's new-radius cost
is 7/6; r4's is 3/3).

## What a future charge would have to change

Two named directions, neither in this phase's write
class: (i) a right join placed in the gap
(4.6156185899, ~4.651) — covering the middle radius
only — paired with the left at W2's depth, targeting
doorway 52/52 with guard (a) clean IF the join sits
below 4.700973929's footprint reach; this phase's
reads bound that reach only to (0.0354, 0.05), so
the gap's viability is unmeasured, not established.
(ii) The left radius's budget is door_a's position;
clearing it is a geometry question (the door_a
march's territory — 890's endpoint pricing and
910's charge), not a shelf question.

## Spend and incidents

112 / 150 audits, 17,650 / 20,000 screens, 139 /
4,000 refined evals — inside all caps. No banked
record of any other phase was modified; 910's
running work was not disturbed. One internal
incident, corrected before any deciding use: the
first A-911-2 recompute compared radius keys as
strings and reported the corrected (c) as failing
on a trailing-zero key form ('24.2009739290'); the
leakage sets themselves were exactly the cluster
radii, the comparison was repaired to float keys
and re-run; the banked p911_guards_correction.json
is the repaired run, and the superseded first run
is accounted for here.
