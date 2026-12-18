# Phase 1037 — THE WIDENED FIELD WINDOWS: MEMO

Charge: ledger entry 2104 (1031's reopening (iii)), under the
kill-test discipline of Intake 62. Registration:
results/p1037_registration.md (written before any deciding
computation). Machinery: the lineage window form (1009–1028)
through the copied engine (work/p1037_engine.py, p1037_lib.py —
1028's verbatim with phase paths and the 250k cap), the banked
analytic Jacobian (1028's J_an) and banked E0 (1026's global
record), the scale gradients by 1033's provider method, the
family targets of 1031/1033 read from 1028's banked family
record (never transcribed; asserted against 1033's values).

## Stage 0 — the kill-test (1,910 screens, cap 10,000)

Controls: the analytic sigma floors reproduced from the banked
arrays at rel diff 0.0 — (5,6) 0.12669639761852736 (FD banked
0.12499581439173113, the (5,6) target-independent floor of 1021),
(5,6,7) 6.157892628348677, (4,5,6,7) 6.1550265144576315. The
widened poses assembled at the registered shapes (W-A: 21 points
× 55 columns; W-B: 25 points × 66 columns), the per-knot scale
gradients finite at all span knots, and the warm-start
window_verify round-tripped finite for both windows (W-A: bad
11, eom_bad 10, scale_bad, worst margin −183,973.62616022385 at
r = 4.298385094225001 — the global record's worst, reproduced;
W-B: bad 15, eom_bad 14, scale_bad, worst −96,329.33042951353
at r = 4.694196271567792; the smoothed knots' scales at warm
read {5: 0.0, 7: 0.058, 31: 0.0, 32: 0.121, 34: 0.121} of the
family targets through the span ratios {32: 0.0236, 34: 0.0238}
against member caps — consistent with 1033's stage-0 record).
Stage 0 PASSED; the campaign registered on the pass.

## SS1 — the deciding linear reads (analytic, warm start)

Original-width baselines (analytic, their own spans): the (7,8)
pair 6.064067027271292 (rank 6) — the plateau family; the
cluster-B pair {33,34} 0.0031057828654655617; {31,32,33,34}
0.00032446982221578935. Cluster B was never on the 6.17 plateau
at any width; the doorway span was, at every width.

W-A (F = {4,5,6,7,8}, span [3..7], 21 points): per-sector floors
phi 3.49e-10, psi 2.07e-24, **sigma 6.1488007348847304** (rank
15). Carrier: interval 6's midpoint row, r = 4.293207424675,
residual +6.1488. Stacked hard-scale floor 1.5296e-3 (ratio
units, 69 rows, rank 44), carrier an interval-6 sigma row
(r = 4.292266693305158, −1.5296e-3); scale part 4.1e-12.

W-B (F = {30,..,35}, span [29..34], 25 points): per-sector
floors phi 2.04e-10, psi 1.29e-26, **sigma
0.0003247627038351908** (rank 18). Carrier: the 33–34 midpoint
row, r = 4.693207424675 (the banked record's "interval 34"),
residual −3.2476e-4. Stacked hard-scale floor 6.9048e-5 (82
rows, rank 52), carrier a psi row at r = 4.682097463477297;
scale part 9.9e-7.

## SS1b — the ladders and the conflict anatomy

(SS1's per-interval solo floors are dimension-trivial — 3 rows
against 55–66 columns read 0.0 for every group — and are NOT
used; see incident I-1037-2. The ladders are the informative
form.)

W-A free-set ladder (fixed widened span rows): {7,8} 203.892 →
{6,7,8} 6.157419 → {5,6,7,8} 6.153963 → {4,5,6,7,8} 6.148801.
The floor is set once knot 6 is free; the destination knots add
0.14% of relief in total.
W-A row-set ladder (fixed free set {4..8}): ivals [6,7]
1.0516e-11 → [5..7] 3.4106e-11 → [4..7] 2.8194e-11 → [3..7]
6.148801. Decomposition (SS1c): base span [4..7] + interval 3's
points alone = 6.148801; + the knot-3 point alone = 2.8194e-11.
**Interval 3's points are the forbidding set at widened
width.**
W-A conflict anatomy: the min-norm motion zeroing interval 6's
midpoint sigma row alone (norm 0.00713) leaves the same
interval's offset rows at 1,176 and interval 7's rows at 3,750
(predicted) — even within interval 6 the rows conflict under a
single-row serving motion, the window form of 1033's
correction-norm anatomy.
W-A applied step (all-sector lstsq, clipped ±0.5 WIDTH, norm
3.581): verify bad 20, eom_bad 20, knot 6 → 0.31999 of target,
knot 5 → 0.00238, knot 7 → 0.00832, knot 8 → 0.22665, knot 4 →
31,392× its dust cap. The load trade, fourth measurement.

W-B free-set ladder (fixed widened span rows): {33,34}
12.487927 → {32,33,34} 0.006176645 → {31,32,33,34} 0.005896493
→ {30..35} 0.000324763. Each added knot cuts the floor;
widening works here.
W-B row-set ladder (fixed free set {30..35}): [32,33]
2.7420e-11 → [31..33] 1.1802e-11 → [30..33] 1.6236e-11 →
[29..34] 3.2476e-4. Decomposition (SS1c/SS1d): span [30..34]
alone 2.0169e-11; + interval 34's points 1.7302e-11; + knot 35
2.0169e-11; **+ interval 29's points alone 3.2476e-4** — the
residue is carried by the left-edge interval's points, the
travel's form at 3.25e-4.
W-B applied step (norm 2.482): verify bad 24, knot 33 → 0.390
of target — the load trade in miniature (a diagnostic).

## SS2 — the nonlinear stage (W-B only; W-A's branch did not fire)

Form: trust-constr, 66 variables, constraints as registered
(EOM floored ratios in [−1e-3, 1e-3] at the 25 span points,
analytic Jacobian, A1-frozen denominators; scale equalities at
{31,32,33,34}; dust caps at {29,30,35}); objective = proximity
+ the provider's hinge penalty (disclosed in the script header:
the search is margin-aware, the constraints exactly as
registered). 24 of the 25 span points are margin-active at the
warm start (hmarg < FT). Per-iteration verifies are in
p1037_stage2.json (transcribed from stage2.log; see I-1037-1):
it1–it2 return the warm record (bad 15, worst −96,329.3); it3
steps out (bad 24, worst −94,519.3); it4–it7 buy margin with
compliance (worst −82,149.7 → −34,307.8 → −14,464.8 → −8,368.94
while bad rises 24 → 21 and eom_bad to 19); it8–it21 wander the
plateau (bad pinned 21, eom_bad 18, worst between −8,368.94 and
−32,871.2, decaying at the end). No iterate beat the warm start
on the verify ranking (n_bad, scale_bad, worst margin); nothing
banked; the best state of the window remains 1009's warm
record. The run was stopped at it21 (I-1037-1).

## Incidents

- **I-1037-1 (SS2 budget stop, disclosed):** SS2 was stopped
  by the parent at iteration 21, past 1024's ~110k/window
  measure (SS2 spend ~134k of the phase's 139,996), with the
  plateau characterised (11 consecutive iterates at bad 21,
  the margin excursion decaying) — the Intake-62 discipline
  applied mid-run rather than at the registered 45-iteration
  budget, which would have consumed the phase cap on a
  characterised stall. The solver's in-memory iteration log
  was lost with the stop; the per-iteration verifies printed
  to stage2.log survive and are transcribed in full into
  p1037_stage2.json. No bank existed to lose: no iterate had
  improved on the warm start, so banks/ is empty and the
  window's best state is the banked warm record.
- **I-1037-2 (a superseded read, disclosed):** SS1's
  per-interval solo sigma floors (in p1037_floors.json) are
  dimension-trivial (every group 0.0: 3 rows against 55–66
  free columns, each point row touching only its bracketing
  knots' columns) and carry no information; the phase's
  subset anatomy is SS1b's ladders instead. Likewise the
  smallest-singular-value left vector of the sigma block is
  degenerate (exact zero rows at flat knot points; its
  loading concentrates on the knot rows) and is reported in
  p1037_floors.json but not used in the verdict.

## Spend

Stage 0: 1,910 (cap 10,000). SS1 + SS1b + SS1c/d: ~4,220.
SS2: ~133,900 (2,035/iteration charged at 1031's full-width
price plus counter deltas, mirrored per iteration and per 6
function calls, the cap guard inside the loop throughout).
**Total 139,996 / 250,000 screens, 0 audits, 0 refined.**
The unspent remainder is not carried anywhere; W-A's SS2 was
never charged because its branch condition failed.
