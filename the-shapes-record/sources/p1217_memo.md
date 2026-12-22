# Phase 1217 memo — THEOREM LINE (scoping phase): THE INTEGRAL IDENTITY AND THE MAXIMIN AT THE VALLEY ADDRESS

**VERDICT: K1p POSITIVE.** The weight-discovery arm lands a
stage-0 hit at numerical strength on both sampled components —
every registered weight separates banked failures from banked
passes at the address — and the maximin arm returns a clean
scaling law (segment affinity, residuals ≤ 2.2e-9) with the
active set named. The symbolic promotion was attempted in
stage 1 and stops at a named place: it produces a polynomial
sandwich for the D leg at a point (sound on every banked
block, separating the banked pinned anchor), but the block
entries are not closed-form functions of the family
parameters, so no parameter-only F(θ) ≥ 0 is stated and K1
is not met. The promotion's completion and the SDP/Farkas
certificate are priced, not run. Spend {0 audits / 40 screens
/ 146 refined} vs caps {20 / 40,000 / 8,000} and stage-0
sub-cap {6 / 15,000 / 4,000} — inside on every axis; no
guard softened; no pickle. Ledger not touched.

## Entry controls — all pass

- **EC-LAW (method control) PASS.** The weight-discovery
  machinery, run on 1179's banked CTRL data, rediscovers the
  anchor law. (i) Identity fit: D3n vs disc/s⁴, disc
  recomputed in mp from the banked block eigenvalues at the
  9 structural points — max relative residual 3.39e-16.
  (ii) Power scan over 115 banked CTRL point reads (s, D3n):
  the spread of log10(D3n/s^p) is minimised at p = 2
  (4.59 dex, vs 6.76 at p = 1.5 and 5.98 at p = 2.5) — the
  machinery selects the s² structure from (s, D3n) data
  alone. (iii) Anchor-radii fit log10 D3n = a + b·log10 s:
  b = 2.106, max residual 2.34 dex, the residual carried by
  the relative-gap factor G = D3n/s² (range at anchors
  [8.6e-05, 3.36]). The law is leading structure, not the
  whole story — the residuals are on the record, not hidden.
- **EC-FLOOR PASS.** 1214 Arm T's mu = 0.1 envelope point
  (the point just above the EOM bar, bracketing F(1e-3))
  re-read on the corrected read: DEV 0.0014183999628892506
  and maxE 0.0017019623264566456, both at diff 0.0.
- **EC-CELLS PASS.** The 8 deciding cells on BRED3-HDN-4
  reproduce the banked base leg fields at diff 0.0 on all
  four fields, all 8 cells uncertified as banked (146
  refined).

## 1. Stage 0, arm 1 — weight discovery

Datasets: 41 banked (state, beta) profiles at the address
(1175 BREP cells over the full window, 1184 BRED2 strip,
1186 rows, 1187 tier-2 row, 1204 stage-1 SPLIT-375 cells,
1179 radial scan and per-form response points, 1205 m-scan,
plus the labelled secondary support-restricted BREP set) ×
4 components (m/D × sampled/cert) × the 8 registered
weights {1, r, r², anchor combs σ = 0.0015/0.00075, centre
Gaussian, f, 1−f}. M_w = I_w/∫w dr over each state's own
covered window (piecewise-constant on banked cell bins,
trapezoidal on banked point grids).

**HIT, on both sampled components, for every registered
weight.** (m, sampled): 30 passes / 9 fails in pool; every
pass has M_w ≥ +1.4006411733609107e-06 (the HDN-4 row
minimum — a hairline pass, stated as such) and 8 fails sit
below zero for w = 1 (BRED2 both betas, SPAN-1 row both
betas, SPLIT-375 both datasets/betas); with w = 1−f, 6
fails sit below zero. (D, sampled): 16 passes / 23 fails;
every pass has M_w ≥ +0.020468115987242394 and 8 fails sit
below zero for every weight (BREP both betas incl. the
support-restricted set, HDN-4 and HDN-16 rows both betas).
The D hit survives on cell data alone (4 passes / 12 fails
/ 8 negative) and without the response-point datasets.
The separation is one-directional, as a necessary
condition must be: some failing states have positive
weighted means (max fail M_w = +1.30 on m, +28.68 on D) —
they fail on a minimum, not on the mean. The integrands
are not sign-definite per state, so the weights are doing
real work; but with all 8 weights hitting, the signal is
in the profiles' weighted means, not in a special weight —
no Santiago weight is singled out by the data.

**The cert components are empty of passes.** (m, cert):
0 passes / 14 fails (2 BREP states excluded — their m
profile is undefined in the outside-support bins, where
the leg does not exist; classified FAIL, integral does
not exist, exclusion on the record). (D, cert): 0 passes /
16 fails. At certificate strength there is no banked pass
at this address at all, so no weight can separate there.
The weight method, at this address, characterises the
sampled side only.

## 2. Stage 0, arm 2 — the maximin record

t(θ) = min(centre slack s, cell slack q), assembled from
banked records only (18 joint points, 14 centre-only
points, 6 named gaps — S1's and RAY's cell slacks and the
ray probes' q were never read; named, not filled).
**Every banked joint point has t < 0. The best is
t = −22.468444404215738** (L16, split background, the 1205
soft solve's best-t point, at s = −2.988, q = −22.468);
L15's best is −36.99132721394777 (same form). The best
centre-feasible points are the SPLIT-375 seeds
(t = −77.727 / −65.436). **Active set: wherever s > 0 the
centre binder is the D leg (D3n — β = 1.0 at the J3 S2
controls, β = 0.1363 at the split seed); wherever q is
read the binding component is q on the m leg (B_m-bound
at L15's sub-row, sampled-m/B_m at L16's).** The pattern
is not the Visser–Kar–Dadhich one: t* over the searched
spaces is attained at searched points and bounded away
from zero (by 22.47), not an unattained infimum at 0 —
and the record is solver strength, not a proof over the
family, so the K1 maximin limb is not claimed.

Scaling, where the records support it:
- **Segment affinity (clean law).** On the segment
  S2 → 1197 Powell endpoint, s(λ) is affine at both
  centres: slope −8.741792326032236 (L15) /
  −2.529244864241141 (L16), max residual 3.9e-10 /
  2.2e-9 over the scanned rows. The centre/cell trade
  along the searched direction is exactly linear.
- **Ray power fit fails.** Along the S2 amplitude ray,
  log-log slope ~16 with residuals ~5 dex: the ray
  passes through a discriminant near-zero at λ ≈ 1
  (s(1) = 1.2e-08), and no power law exists there.
- **Amplitude response at the pinned anchor** (24.245,
  β = 1.0): D3n ~ k^b with b = 1.79 (HDN, 3 points, max
  log residual 0.085), 1.86 (SPAN, 2 points), 2.00 (M2,
  2 points), 2.14 (AMP, 3 points, residual 0.022) —
  response scalings coherent with D3n = G·s², s ∝ k.
- **Spacing direction:** no law — centre s rises with δ
  (0 → 0.00086 → 0.0901 → 0.1405) while q is
  non-monotone in δ at both centres (bracket table in
  the maximin record).

## 3. Stage 1 — the promotion attempt and its stop

The discriminant of the spatial block is a polynomial:
sympy verifies disc = e1²e2² − 4e2³ − 4e1³e3 − 27e3² +
18e1e2e3 identically (degree 6 in the block entries).
Since s⁴ ≤ ||M||_F⁴ ≤ 81s⁴, the point condition
D3n ≥ F admits a **polynomial sandwich**:
P_nec(M) = disc(M) − F·||M||_F⁴/81 ≥ 0 (necessary) and
P_suf(M) = disc(M) − F·||M||_F⁴ ≥ 0 (sufficient).
Verified in mp on the 9 banked structural blocks: both
soundness directions hold on every block, and P_nec
separates 3 of the 4 banked D-failures (the pinned
anchor and both inter-anchor dust points violate it;
AMP8, D3n = 2.6e-09, sits inside the factor-81 gap, as a
necessary condition permits).

**The promotion to F(θ) stops there**, for named
reasons: the block entries are not closed-form functions
of θ (the SET is assembled through the HD wrap, measured
non-affine in the base derivs at 1211 — additivity
residual 1.14e-04/3.14e-03 — and the wrap is tabulated
profile machinery, not a symbolic map); the window
integrand disc/s⁴ carries the max-functional s, which no
divergence + sum-of-squares decomposition in the banked
handles absorbs; the m integrand is a non-smooth minimum
over margins (the binder switches legs and betas across
the banked record); and the binding component q involves
the variation bound B, not a polynomial or integral
functional of θ in any banked handle. The condition
therefore stays a block-entry condition at a point, not
a parameter-only F(θ) ≥ 0 — **the arm closes with the
obstruction named; K1 is not met.** Completion is priced
(stage-1 record): derive the jet→block symbolic map at
the two centres (affine in the added jets — 1194's exact
cancellation; the work is the background block's θ
dependence), verify (~50 refined), substitute into the
sandwich, and hand the polynomial to the SDP step.

**Scaling conjectures with priced deciding tests**
(stage-1 record): segment affinity at both centres —
one out-of-sample read at λ = 0.525 (predicted
s = −4.589191336116612 at L15 from the affine form; 2 refined;
~44 refined with the reduced cells for the joint read);
amplitude laws — HDN k = 8 at 24.245 (1 refined).

**SDP/Farkas certificate, priced** (stage-1 record):
slice θ = (λ_ray, μ_segment), box λ ∈ [0.5, 2.5],
μ ∈ [0, 1]; block affine in θ on the slice; constraints
= centre margins (linear in θ — the LP/Farkas part is
one exact LP dual) + the sandwich's necessary D
polynomial (degree 6). Gram dimensions: 10 (2 params,
degree 6), 20 (3 params), 455 (full 12-jet centre
problem, SDPB-feasible). Expected cost once formulated:
seconds–minutes per box; formulation + verification
~50 refined; a 16-box carve ~16 SDP runs + ~100 refined.
Scope limit on the record's face: the certificate would
decide the CENTRE problem on the slice; the joint
problem's q is not polynomial in θ, so no SDP at this
slice decides the joint problem.

## 4. Verdict basis

K1 not met: no closed-form parameter-only F(θ) ≥ 0
(the promotion stops at the block-entry sandwich, §3),
and the maximin record does not prove t* ≤ 0 unattained
at theorem-record strength (it is a solver-strength
record whose best t is attained and bounded away from
zero). **K1p met on both limbs independently:** a
stage-0 hit at numerical strength (sign-definite weights
separating banked states on both sampled components,
§1) with the promotion step priced (§3); and a clean
maximin scaling law (segment affinity, residuals
≤ 2.2e-9) with its deciding test priced (§3). Between
bars not applicable (K1p's letter is met).

## 5. What remains

- The promotion completion (jet→block symbolic map at
  the centres, ~50 refined of verification) feeding the
  priced SDP/Farkas slice — the only priced route from
  this phase's hit to a certificate.
- The deciding tests of the segment-affinity and
  amplitude conjectures (1–2 refined each; ~44 for the
  joint segment point) — cheap enough that a successor
  should run them before building on the laws.
- The cert-side weight question is vacuous by absence:
  it reopens the day any state at this address banks a
  cert-component pass.
- The joint problem's q (B-bound) remains outside
  every polynomial/integral handle this phase touched;
  any future certificate route must polynomialise B or
  change the question.
- The pose-side analogue at the offset block (the
  registered wild remainder) is untouched.
- BRED3-HDN-4's recount/acceptance guard remains
  UNREAD (carried open item since 1186; this phase did
  not touch it).
- BREP stands; no successor candidate arises from this
  phase.

## Incidents

- I-1217-1: the first EC driver run crashed in my
  adjudication code after the EC-FLOOR charges had
  landed (KeyError: deciding_read_corr returns
  E_over_sc, not max_E). Fixed and re-run in full;
  both runs' EC-FLOOR charges stand (40 screens
  total, precedent I-1206-1); no deciding read
  affected — the re-run reproduced diff 0.0.
- I-1217-2: inherited p752 RuntimeWarning in the
  EC-FLOOR run (standing; no deciding read affected).

## Records

p1217_entry_controls.json (EC-LAW fit and residuals,
EC-FLOOR, EC-CELLS) · p1217_stage0_weights.json (full
weight-scan table: 112 (state, beta, component) rows ×
8 weights, pools, hits) · p1217_stage0_maximin.json
(18 joint points, centre-only points, gaps, fits,
bracket table) · p1217_stage0.json (gate record) ·
p1217_stage1.json (discriminant identity, polynomial
sandwich with verification rows, promotion obstruction,
scaling conjectures with priced deciding tests,
SDP/Farkas pricing) · p1217_spend.jsonl.
