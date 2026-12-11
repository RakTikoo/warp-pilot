# GATE-68 — R4 VERIFICATION APPENDIX
## The rotating member at beta = 0.1363 (eps = 2e-3)
### Phase 792. Standalone limits statement.

This appendix states plainly what the
Gate-68 verification does and does not
establish. It is part of the gate record
(registration SS8).

(1) LAYER. The gate verifies an
existence-layer snapshot: the four
energy conditions (NEC, WEC, SEC, DEC)
for the constructed metric's total
stress, at gate scope, at the single
speed beta = 0.1363 (with the beta = 0
rung of record reproduced at entry).
Formation (test-ladder layer 2), motion
and stability (layer 3), and causality
(layer 4) are NOT addressed by this
gate. Nothing here shows the
configuration can be formed, moved, or
kept stable.

(2) COVERAGE. The deciding sets are
finite: the gate-scope set (111,780
points per spacing at h = 0.0375 and
h = 0.01875), the dense continuum read
over the window [0.8656185899326059,
27.5] with a refined 0.01-step window
around its worst point, the gap maps'
49 polish starts, and the red team's
1,000-point Latin-hypercube sweep plus
81 polishes. Between-grid behaviour is
bounded by the h-ladders and Richardson
reads of record, not proven. Polish
endpoints are counted only at
significant endpoints (max|That| above
the gate threshold 3.1128563784788377
e-07); the attack and map polishes
characteristically drift to the vacuum
noise floor (margins ~1e-9 to 1e-14 at
scales ~1e-10 and below), and those
endpoints are recorded as coverage, not
as bottoms or breaks.

(3) THE METRIC IS SPLINE TABLES. The
metric is defined by float64 spline
tables (the construction's own
definition). The 50-digit mp panel
verifies the deciding points against
those same tables at 50 digits; it
does not verify an analytic profile.
The symbolic second path (R2) derives
the Einstein tensor of the ansatz from
the definition and agrees with the
finite-difference instruments under
the registered bands at the points
checked; its panel evaluation is
factored at the Ricci stage.

(4) THE y[0] FLAT DIRECTION. The
verified object is the built metric.
The parametrisation carries a
coordinate (y[0] = -2.6807457821931766
e11) along which the built metric is
insensitive (a flat parametrisation
direction, disclosed since Phase 668).
The gate certifies the metric, not the
parameter vector.

(5) NO MATTER MODEL. The stress tensor
is the Einstein tensor / 8 pi of the
constructed metric. The gate certifies
the four conditions for that total
stress. It does not exhibit a matter
model or Lagrangian realising the
profile; the decomposition question
belongs to the supply/mating leg, not
this gate.

(6) SPEED. beta = 0.1363 is subluminal.
No superluminal, formation, or
traversability claim is made or
implied. THE MEMBER IS NOT BETA =
1-LEGAL: its registered sweep (Phase
789) is defended at beta in {0,
0.1363} and breaks from beta = 0.25
(SEC -7.47879114767253e-05 at
r = 10.25, Type-I fraction 0.574); its
beta = 1 face reads Tier M
-4.1253800277616187e-04 (SEC at
r = 12.25, Type-I 0.0267). The gate's
scope is the single speed
beta = 0.1363; no acceleration-path
claim is made (the path requirement —
one fixed vector legal on the whole
registered beta sweep — is NOT met by
this member).

(7) THE ROTATION DOSE. The verified
object rotates at eps = 2e-3 under
Phase 788's closure (the lapse held
fixed, g_tt following the total
shift). The dose ladder of record
(Phase 789): eps = 1e-3 defends
(+2.305559e-07), eps = 2e-3 defends,
the SEC-at-7.0 onset sits between
2e-3 and 5e-3, eps = 5e-3 fails
(-1.966380e-05) and eps = 1e-2 fails
(-3.345458e-06). The gate verifies
the eps = 2e-3 member only; it does
not verify a rotating family. Under
the closure the lapse is the
subject's own (alpha^2 is
eps-independent by construction —
verified symbolically in R2). The
member's y is the Gate-67 object's y
verbatim; the verified object is the
closed rotating metric built from it,
a different metric from Gate-67's.

(8) MASS. The mass parameter as
constructed (M = 6.112885737848832 in
the construction's units, read from
the builder at gate time) carries no
feasibility claim.

(9) NO NOVELTY WORDING. No claim of
novelty, priority, or first-of-kind
is made or implied by this gate. The
claim gate's literature check for the
rotating member is a separate parent
charge after this gate (the Gate-67
pattern); it has not run. Nothing in
this gate or its memo may be quoted
as a novelty claim.

(10) COVERAGE AND INSTRUMENT NOTES
(recorded, not deciding items of the
member's anatomy):
- Panel coverage points: MP5 (shell
  point r = 29.0 x DIRS162[68], scale
  2.4e-10, nonsignificant): the
  repaired classifier RAISED
  ZeroDivisionError inside its Riesz
  projector product (a root difference
  vanishing at 50 digits at that
  point). Recorded as a raise at a
  coverage point (the Gate-67 MP5
  precedent). MP6 (shell point
  r = 29.0 on +x, scale 3.8e-10,
  nonsignificant): all three paths
  (wa, audit4, symbolic, mp) agree its
  margins are ~-1.0e-10 to -4.8e-10 —
  the profile tail's reading at the
  exact shell edge, two orders below
  the significance threshold; recorded
  as a coverage note. MP7 (r = 3.0,
  scale 1.3e-08, nonsignificant)
  concurred. MP8 (the attack's deepest
  endpoint, scale 5.0e-10,
  nonsignificant) was undecided at
  gate precision.
- The red team's 60 polish endpoints
  are all nonsignificant; 2 are
  non-Type-I at h = 0.01875 at scale
  ~1e-14 (deep-vacuum noise tensors
  inside the cavity). Recorded as
  coverage.
- THE CLASSIFIER DISCREPANCY (the
  gate's blocking item, stated in
  full in the memo): at the deciding
  panel points MP1/MP2 (the binding
  point, r = 27.1049) and MP4 (the
  dense worst point, r = 27.1356) the
  repaired classifier returns the flag
  'no_unique_timelike_eigenvector'
  and no margins. Its own charpoly
  roots at those points are real and
  match two independent float64
  eigenanalyses; the flag's mechanism
  is identified in its projector
  arithmetic: the first surviving
  Riesz-projector pivot column at the
  largest root is a ~1e-10-norm
  multiple of a healthy spacelike
  eigenvector, so its UNNORMALISED
  eta^2 (~1e-18 to 1e-20) falls under
  the classifier's absolute GRAM_TOL
  (1e-15) and is misread as a null
  root; the same columns normalised
  give eta^2 = +0.999999999999 at
  those roots, and the full signature
  pattern is one timelike / three
  spacelike with every |eta^2| >=
  0.34. The panel's deciding-point
  concurrence and R3(b) are blocked
  by this instrument discrepancy, not
  by any reading of the member. The
  resume point is stated in the memo.

DESK: NO DATA CONTACT.
