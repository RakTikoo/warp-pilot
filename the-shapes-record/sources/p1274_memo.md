# Phase 1274 — Memo: the heavy core (a compactness scan on the spin-cancelled host)

**Verdict: BETWEEN BARS** — reported as such, not forced.
Compactness moves the trade-off, but sideways: the best margin over
the pair-closed set improves monotonically to 4.81× the banked
baseline at u = 0.90 (past the 2× K2 line, short of the 10× K1p
line), while the closed set's median block scale falls 4.5× and its
D-leg health falls with it. No point passes at any rung.

## Novelty control — PASS

Ledger greps (compactness scan, mass scan, m-direction, u = 2,
0.5014, heavy core, interior mass, anchor raising) return no pose of
a compactness/interior-mass scan on the smooth spin-cancelled host.
Distinguished on their face: 1264 (σ-tracking pose, _m FIXED at the
banked jets — the m-direction explicitly unscanned); 1146
(near-trapping negative on the doorway joint of a constant-
compactness core with slaved lapse — a different construction, not
this host's wall band); 1268 (diagonal-carrier JET amplification
with the anchor values held verbatim — jets moved, the mass value
never moved); Phases 26/50 (prescribed TOV thick shells, compactness
M/R₁ = 0.80 — a different object class on the subluminal line).

## Entry controls — ALL PASS at diff 0.0

- EC-STACK: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 /
  mpmath 1.3.0 / sympy 1.14.0 — matches the banked record.
- EC-HOST (REPRODUCTION, same path): control host (Δ = 0, 1253's
  verbatim builder) at ε = 0, both betas, 240 rows through
  `p1267_lib.read_rot` vs 1253's banked grid — diff 0.0,
  0 mismatches on every compared field.
- EC-CANCEL (REPRODUCTION): control host at ε = +0.04, both betas,
  240 rows vs 1267's banked ε = +0.04 rows — diff 0.0,
  0 mismatches.
- Spend through the ECs: 480 refined, exactly the plan's projection.

## The pose (as stated in p1274_plan.json before running)

1253's host verbatim except the _m Taylor anchor a0 raised by a
constant Δ (value shift; jets a1, a2 verbatim), with
u = 2·m(r_c)/r_c at r_c = 24.205. From the banked jets,
m(r_c) = 6.0679345871745854873196 and u_banked =
0.5013786066659438535277505 (registration label 0.5014).
Δ = 1.1935654128254145126804 / 2.4038154128254145126804 /
3.6140654128254145126804 / 4.8243154128254145126804 for
u = 0.60 / 0.70 / 0.80 / 0.90. Rotation: 1144's carrier as 1267
posed it, ε ∈ {0, 0.01, 0.02, 0.04, 0.06}. Reads: 1252's 120-point
grid, θ = π/2, β = 1.0, dps 50, 1 refined per point through
1267's `read_rot` verbatim.

## The reads (β = 1.0)

The pair closes **only at ε = +0.04, at every u** — 0 Type-I points
at ε ∈ {0, 0.01, 0.02, 0.06} for all five u values. The cancelling
ε does not move with u at the ladder's resolution, despite
B = 1/(1−u) growing from ~2.0 to ~10.

At ε = +0.04 (pair-closed set = Type-I points):

| u | Type-I | passes | D3n-healthy | best min_margin | median s |
|---|---|---|---|---|---|
| 0.5014 (ctrl) | 54 | 0 | 52 | −1.368055e-03 | 2.731625e-02 |
| 0.60 | 54 | 0 | 50 | −1.084536e-03 | 2.189820e-02 |
| 0.70 | 54 | 0 | 47 | −7.962740e-04 | 1.640442e-02 |
| 0.80 | 54 | 0 | 43 | −5.053590e-04 | 1.091064e-02 |
| 0.90 | 52 | 0 | 37 | −2.841580e-04 | 6.130269e-03 |

Best-margin improvement vs the exact banked baseline
(−0.0013680554064962967, recomputed from 1267's rows):
1.26× / 1.72× / 2.71× / 4.81×. The best-margin point is the
innermost radius r = 24.17525 for u ≤ 0.80, moving one grid step
out (24.17625) at u = 0.90.

**β = 0.1363 control** at the best rung (u = 0.90, ε = +0.04,
selected by the plan-stated rule): 0/120 Type-I, 0 passes — the
cancellation remains a β = 1 phenomenon at every compactness.

**Failures: none.** No route or host failure at any rung; the scan
has no boundary failure to bank. Max 2m/r on the grid at u = 0.90
is 0.9010 (innermost radius), inside the regular range.

## Verdict basis

- K1p NOT met: no rung has ≥ 12/120 passes (0 everywhere), and the
  best margin improvement is 4.81× < 10× (the ≥ −1.37e-4 line is
  not reached; best is −2.84e-4, with 52 ≥ 28 closed points).
- K2 NOT met: its letter requires no ≥ 2× margin improvement at
  any u; the improvement is 2.71× at u = 0.80 and 4.81× at
  u = 0.90.
- Hence BETWEEN BARS by the registration's own clause.

## Anatomy

The m-direction is the first direction since 1267 in which the
best cancelled-point margin moves materially at all — and it moves
monotonically, unsaturated at the scan's edge (last step ×1.78).
But the gain is bought exactly where 1267's anti-correlation says
to look for the bill: the closed set's typical scale collapses
(4.5×) and its D-leg health erodes (52 → 37 healthy) as the best
point improves. The value-carried ρ source (1263's tracking term,
∝ m²) does reach the pointwise margin at the best point — 1264's
zero-transfer result was a fixed-m statement — but it reaches it as
a best-point effect on a weakening set, not as set-wide strength.
The trade-off moves with m; it does not break.

## Reporting note (no deciding read affected)

`median_s` is the standard median over the pair-closed (Type-I)
set, per the registration ("the median block scale over it");
baseline 0.02731624932204018. Phase 1268 quoted 0.02481 for the
same banked rows — that figure is the median over ALL 120 rows at
(ε = +0.04, β = 1.0), verified by recomputation. No bar uses the
median.

## Spend and incidents

Spend {0 audits / 0 screens / 3,360 refined} vs caps
{40 / 120,000 / 6,000} — exactly the plan's projected total
(EC 480 + scan 2,760 + control 120). One append-only spend file,
verified as this phase's own before first charge; the cap guard
read the cumulative file inside every charge path; no guard fired.
Incidents: none.

## What remains

The best-margin trend is monotone and unsaturated at u = 0.90, but
u > 0.90 runs toward the trapping edge (2m/r → 1) where the host's
B diverges; no extrapolation is charged or implied. Whether the
margin gain survives composition with a scale-holding channel, and
whether the D-leg's fall with u becomes the binding wall at higher
compactness, are new-registration questions. 1271's price table
stands as the target; its pass remains a screen. BREP and 982's
member remain NOT FTL-legal; no member standing moved.
