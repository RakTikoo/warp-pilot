# PHASE 1013 — THE CENTRELINE IN 999's FORM, AT THE ANCHOR — MEMO

Charge: ledger entry 2071 (entry 2068's posed
follow-on (a); trigger: 999's form validating —
supplied by 999's landing, entry 2071 part 1).
Zone: ANCHOR, extended span [23.5936, 25.2626],
K = 46 knots, h = 1.669/45. Ladder (997/1006's):
{0, 0.1363, 0.25, 0.5, 0.75, 0.9, 1.0, 1.0625,
1.125, 1.25}; floor F = 1e-08, target F_T = 5e-08.
Host: 982's member. All deciding reads through
993's TRUE adapted frame (p997_lib route; p998_lib
the reference instrument). NO ledger append
(absolute). DESK: NO DATA CONTACT.

## VERDICT: C2 — THE CENTRELINE EXITS IN THE NEW FORM TOO

1006's centreline problem, re-posed in 999's
jet-native quintic Hermite parameterisation — where
there is no consistency manifold at all, the nodal
jet table being the whole unknown and any table
inducing a C2 field by construction — has the
same value as in 997's integrated parameterisation:
the best verified dense depth over the whole
campaign is t*_Hermite = -1.000 (the non-Type-I
floor, attained by several independent paths), and
no path of the nineteen epigraph solves, from any
init, on either sampling grid, verifies above it.
Against the same pointwise Chebyshev radius
rho_min = 0.58183 (1006's, a property of the island,
spot-re-read here at diff 0.0), the measured cost
is rho_min - t* >= 0.58183 + 1.000 = 1.582 of
normalised depth — IDENTICAL to 1006's measured
lower bound, digit for digit at the precision the
two campaigns share. The anchor bound is therefore
form-independent at the two parameterisations
tried: removing the consistency constraint does
not move the number, because in this form the same
price is collected by the dense field itself —
nodal data deep at the knots induces between-node
jets that exit the island, and the max-min balance
lands on the same Type-I floor, with the same
pinch signature (the attaining point non-Type-I
with D3n = -4.95e-07, against 1006's -3.67e-07).
Scope: anchor zone only, Level-1 scope (the
E-997-2g-widened pert box, W''' hinge bounds, the
E-997-2c taper rows), the HD build family on 982's
host, K = 46. No member banks; no gate arises.

## 1. THE RE-POSED FORMULATION AND ITS GOVERNING EQUATIONS

Definitions (registration section 2, restated). A
jet is x in R^11 in 997's FULL_KEYS order, an offset
from 982's member at one radius. The normalised
depth is 1006's, unchanged: c(r, x) = min over the
ladder and the 26 directions of min(em, d3n), em
the deciding EC margin (the margin if Type-I, else
-1), d3n = D3/s^4, both through the true adapted
frame. The unknown is the nodal table y in
R^{46x11} on 1006's knots. On each interval the
induced field is 999's quintic Hermite field: per
profile the jet triple at r is x_p(r) = B(t)
[y_k^p ; y_{k+1}^p], B the 3x6 Hermite basis matrix
(rows H*(1,h,h^2), H'/h*(1,h,h^2), H''/h^2*(1,h,h^2));
for S the pair (s1, s2) with the value pinned to 0
at nodes (999's design space; the deciding route
reads no S-value offset). Globally x(r) = A(r) y
with A(r) supported on the two nodal blocks of r's
interval; every component of x(.) is continuous;
at a node x(r_k) = y_k EXACTLY (999's node
exactness, re-verified as EC-A). Path depth
T(y) = min over the span of c(r, x_y(r)); the
centreline is argmax T(y) under 1006's Level-1
side conditions, inherited unchanged.

GOVERNING EQUATIONS (registration section 3, the
derivation). At an interior optimum with active
set A = {(r_i, beta_i, d_i, kind_i)}:

(i) KKT / centring with LOCAL support: weights
w_i >= 0, sum w_i = 1, sum_i w_i grad_y c_i = 0
with grad_y c_i = A(r_i)^T grad_x c_i — which
decomposes into per-node balance equations, each
node pulled only by active points in its two
adjacent intervals. Contrast 1006: there
grad_theta = L^T grad_x couples every active
constraint to all upstream knots through the
trapezoid double integral. Here the coupling is
finite-range; no correction propagates along the
path, and no consistency residual accumulates —
the trapezoid identity that forbade sustaining
997's spike jets imposes nothing. What replaces
it is the basis's own price: a nodal excursion is
paid inside its two intervals at the (jump)/h and
(jump)/h^2 rates of the midpoint jets (at t = 1/2,
d2 receives -1.5 (d1_k - d1_{k+1})/h - 0.25
(d2_k + d2_{k+1}); the d1-difference enters at
40.4x for this span's h).

(ii) R-stationarity (no analogue in 1006): at an
active point interior to an interval,
partial_r c + grad_x c . x'(r) = 0 — the active
points are free in the continuum and must be
stationary in r; at a node, one-sided forms.

(iii) Arc form: on an arc of constant active set,
equidistance (a), r-stationarity (b) and centring
(c), with saturated side rows adjoined (d),
differentiate to an index-1 DAE for
(dy/dt, dr_i/dt, dw/dt). Arc boundaries: a new
constraint reaching t anywhere in the span; a
weight reaching 0; an active point reaching a
node; an active point splitting or coalescing.
Boundary conditions are the taper rows. This BVP
is the candidate formula for the curve in this
form; the epigraph campaign below is its
discretised shadow, in the same relation as
1006's solves to its arc form.

(iv) The pinch: if t* <= 0 the centreline exits
in this form too, and the pinch address with its
active constraint is a property of the (island,
form) pair. Section 6 is that pinch.

NUMERICAL FORM: epigraph least-squares at level
t (997's compressed hinge on em_opt and d3n, plus
the linear W'''/taper/anchor/box rows), the FD
Jacobian pushed through the sparse Hermite eval
map (Jacobian FD restricted to radii carrying an
active entry per rung; the map agrees with
HermiteField induction to 1.07e-08 absolute on
jagged test data — relative ~1e-12 at the induced
scale; residuals and all verifications use the
field itself, the map enters only the Jacobian).
Solves on knots+midpoints (91 radii) and on
knots+midpoints+quarters (181 radii); dirs even
13 in solves, all 26 in verification; the final
incumbent also verified at 361 radii (eighths).

## 2. ENTRY CONTROLS (stage 0) — ALL PASS AT DIFF 0.0

EC-A (999 form spot check): node exactness —
999's banked doorway guide field read at its own
nodes, and a synthetic field on the anchor knots
read through this phase's induction: max diff
EXACTLY 0.0 in both.
EC-B (1006's EC-2, through the Hermite reading —
each pert as the centre node of a 3-node Hermite
field): at 24.2156185899 worst margin
0.5494167449774902, worst D3n 1.116066292366139;
at 24.500973929 worst margin 0.9332902572817992,
worst D3n 0.7015380402601903 — 1006's banked
digits at diff 0.0 on both.
EC-C (991's island jet P* at R_NUC, beta = 1,
through the Hermite reading): depth
0.5525728845260331, diff 0.0 against 1006's
stage-0 depth_init.

## 3. THE STARTING LANDSCAPE (stage 1, dense reads at 91 radii)

The candidate nodal tables, induced through the
quintic and verified in the deciding form:
- 1006's best manifold path (as nodal data):
  depth -1.000, floor pairs 275/910, worst D3n
  -0.0206 — the same floor value as its own
  reading, with fewer floor pairs (275 vs 403):
  the quintic induction of the same table is a
  different, somewhat cleaner field.
- 1006's free centreline (the pointwise centres
  as nodal data): depth -39.0962, floor 440/910 —
  the centres are not a jet field and the quintic
  detonates between nodes, as at the doorway.
- the 991 pool PL path: depth -520.638.
- zeros (the bare member): depth -1.000, floor
  39/910 — bad only at the front addresses.

## 4. THE CAMPAIGN (stages 2, 2b, 2c, 2d, 2e)

Nineteen epigraph solves. The first (stage 2,
t = 0.05 from 1006's best path, one large step)
is incident I-1013-1 (section 7): it reduced its
own cost while worsening the verified depth; the
campaign was re-formed as small target steps
(anchor weight 0.01) with per-solve deciding-form
verification. The chain then walked the level
from -0.90 to 0.00 on the 91-radii grid (stage
2b/2c): the verified depth stayed at exactly
-1.000 at every step while the floor set was
driven down 275 -> 113 -> 17 of 910 pairs (best
91-grid path c4_t-030: depth -1.000, floor 17/910,
worst D3n -0.00113541 — against 1006's best
path's 403/910 and -0.0386). A 26-dir solve at
t = -0.50 changed nothing (floor 17/910, depth
-1.000); the bracket solve at t = -0.99 landed
at -1.09187 (floor 40/910).

Stage 3 then showed the 91-grid incumbent's
depth collapses at the quarter points (-4.30943,
floor 424/1810) — knots+midpoints is not dense
enough for this form — so the deciding chain was
re-run on the 181-radii grid (stages 2d/2e), in
two basins. From the c4 point the chain improved
-4.31 -> -1.90 (d4, t = 0.00) without reaching the
incumbent; from 1006's best path (the 181-grid
incumbent at -1.000, floor 872/1810) the chain
e1/e2/e3 (t = -0.90/-0.50/0.00) drove the floor
set 872 -> 256 -> 247 -> 246 of 1810 pairs at
unchanged depth -1.000 (e1 read -1.00078 — a
genuine Type-I margin below the floor value,
showing the -1.000 readings are floor-attained,
not a cap of the depth function). The comparison
control: 1006's best path read at 181 radii in
ITS OWN C1-Hermite reading also gives depth
-1.000 (floor 683/1810) — the floor persists
across sampling densities in both forms; it is
not a sampling artefact in either.

No solve, from any init (1006's best path, the
free centreline, the pool path, the c4 chain
point), at any target in [-0.99, +0.05], on
either grid, in 13- or 26-dir form, produced a
path verifying above -1.000.

## 5. THE BEST PATH AND ITS VERIFICATION

Incumbent: e3_t000 (the stage-2e chain's t = 0.00
endpoint, from 1006's best path on the 181 grid).
Verified in the deciding form:
- 181 radii (knots+midpoints+quarters), 26 dirs,
  full ladder: depth_min = -1.000, worst margin
  -1.000, worst D3n -0.0589, floor pairs 246/1810,
  depth-negative radii 162/181.
- 361 radii (eighths): depth_min = -1.000, floor
  pairs 405/3610 — the minimum is stable under
  sampling refinement; it is the Type-I floor,
  not a grid effect.
Its nodal table is banked in
results/p1013_centreline.json.

## 6. THE PINCH (stage 3b, NaN-aware)

The incumbent's depth attains its minimum at
r = 23.66778 (a quarter point, second interval
from the span's left edge) at beta = 0.1363: the
induced SET there is non-Type-I, with D3n =
-4.953761923400287e-07 — THE ACTIVE CONSTRAINT IS
THE TYPE-I CONDITION ITSELF (at a non-Type-I
point the EC margins are undefined, so no EC key
binds). This is 1006's pinch signature restated
in the new form: their attaining midpoint read
D3n = -3.67e-07 at r = 23.61214, beta = 0.25. The
worst D3n of the incumbent is -0.0589 at
r = 25.19769, beta = 1.25 (the right tail, as in
997/1006). As there, there is no single wall
point to attack: 162 of 181 radii are
depth-negative and 246 (radius, beta) pairs sit
at the floor; the optimised path is outside the
island almost everywhere, less deep in bulk than
any predecessor (floor pairs cut by 3.5x against
1006's best at matched sampling) and still
exiting at the same level.

## 7. WHAT THE COMPARISON ESTABLISHES

- Pointwise: the island is deep everywhere
  (rho(r) >= 0.582, 1006; the centres are not
  re-litigated — EC-B/EC-C re-read the island's
  banked points at diff 0.0).
- Integrated form (1006): t* <= -1.000; cost
  >= 1.582, collected by the trapezoid identity
  against spike jets.
- Hermite form (this phase): t* <= -1.000; cost
  >= 1.582, collected by the dense field against
  between-node jets — with NO consistency
  constraint anywhere in the formulation.
The equality of the measured cost at the two
parameterisations is the phase's result: the
anchor obstruction is not an artefact of 997's
integrated parameterisation (its reopening's
first arm), nor of the Hermite form; it is a
property of the island's geometry over this span
in the HD family on 982's host, at Level-1 scope,
K = 46. Together with 997 D2 and 1001 D2 this
closes the fixed-shape past-c attack at the
anchor in the third parameterisation tried.
REOPENING: unchanged in kind — a form or host
whose deep jets are induced-field-consistent at
depth (a host whose island centres vary on the
span's own scale, or a class change of 1004's
genus), or a carrying pose (992, running).

## 8. SPEND AND INCIDENTS

Spend (one append-only file p1013_spend.jsonl,
mirrored after every stage; per-stage files; the
cap guard read the cumulative files before every
stage and before every stage-2d/2e solve):
audits 0/200; screens 91,326/150,000; refined
0/20,000. All within caps. Included in the
accounting: 119 screens of pre-stage timing
smoke and 474 of Jacobian diagnostics (tags
smoke/diag), no deciding read in either.

I-1013-1: stage 2's first solve (t = 0.05, one
large step, max |dy| = 178) reduced its cost
1596.67 -> 1384.06 (hinge part 1524.7 -> 1353.3)
while the verified dense depth WORSENED from
-1.000 to -1.915: the sum of compressed hinges
is not the min — bulk gains on the seen (even)
dirs were bought with the worst points and the
unseen odd dirs. Remedy, applied from stage 2b
on: small target steps, anchor weight 0.001 ->
0.01, per-solve deciding-form verification, and
the incumbent ranked on verified depth. The
s1 record stands in the solve table as banked.
I-1013-2: two driver crashes, no deciding read
lost — the first stage-2 launch died on a
flat/table shape error in lin_rows (fixed before
any solve banked); the relaunched driver banked
s1 and then died on a truth-value error in the
chaining line (fixed in 2b's restructure; s1's
record was re-used, not re-run).
I-1013-3: the stage-2b chain's plateau rule
(two consecutive missed targets) stopped that
chain early at c2; the continuation was run as
stage 2c under the incumbent-restart rule
instead. Recorded so the chain's shape is not
misread as a solver verdict.

## FILES

work/p1013_registration.md (formulation,
governing equations, controls, caps);
work/p1013_lib.py, p1013_problem.py; stage
scripts 0/1/2/2b/2c/2d/2e/3/3b, record compiler
p1013_record.py; results/p1013_centreline.json
(the centreline record: controls, candidates,
all nineteen solves, the best nodal table, its
verifications, the pinch, the comparison),
results/p1013_verdict.json, stage records
p1013_stage0/1/2/2b/2c/2d/2e/3/3b.json,
results/p1013_spend.jsonl + per-stage spend
files. NO ledger append (absolute).

VERDICT: C2 — THE CENTRELINE EXITS IN THE NEW
FORM TOO. The measured cost in this form:
rho_min - t*_Hermite >= 0.58183 + 1.000 = 1.582,
the same as 1006's — the anchor bound is
form-independent at the two parameterisations
tried (997's integrated form; 999's Hermite
form). The pinch: r = 23.66778 at beta = 0.1363,
active constraint the Type-I condition itself
(D3n -4.95e-07 at the attaining point). No
member banks; no gate arises.
