# Phase 1273 — Genuine tangential shear vs 1271's price table — MEMO

**Verdict: K2 FAIL.** 0/54 points pass at any of 16 rungs (864
point-rungs). Unlike 1272, this form genuinely engaged the channel —
the gauge pre-check passed analytically and by measurement, and the
delivered ΔThat is O(naive) — but the delivered stress is the wrong
shape: purely (tangential-x, axial-z) off-diagonal at linear order,
orthogonal to 1271's priced diagonal shape, with diagonal delivery
exactly O(κ²) and its dominant leg the wrong sign. Per the registered
K2 letter the off-diagonal spatial carrier is priced and closed in
both its forms; the next named channel (angular-shaped diagonal
carriers) is priced in turn, parent to charge. 1271's pass remains a
screen; nothing here is a construction; BREP and 982's member remain
NOT FTL-legal. Ledger untouched.

## 1. Novelty — PASS
Ledger greps before any carrier read: "tangential shear" 2,
"tangential cross" 2, "x-z cross" 1, "tangential x-z" 1,
"shear carrier" 1, "cross-term carrier" 1, "metric shear" 1,
"off-diagonal spatial" 3, "spatial-metric carrier" 2, "gamma_xz" 0,
"xz cross" 0 — every hit on entries 2482/2484/2485, the charge chain
naming this form as unposed. Structural basis as 1272: no lineage
assembly has a channel for an independent spatial cross-term profile;
the instrument is a transcription of 1272's tcov_shear.

## 2. Gauge pre-check — GENUINE (stated before reading)
Analytic: h_ij = κf(r)(a_ib_j + b_ia_j), a=x̂, b=ẑ. The linearised
Riemann tensor is gauge-invariant, and
R_{xyzy} = −(κ/2)f″(r) ≠ 0 (f″(24.205) = −2/w²), so h is not ℒ_ξδ
for any ξ — genuine shear, unlike 1272's radial–tangential form.
Measured corroboration at the smallest rung κ=+3e-6, before the
ladder: |ΔThat|_F/κ = 275.7 at the D3n-maximum point (flat-space
naive √2·|f″|/(16π) ≈ 552; the factor ~2 is the background
γ_yy = B ≈ 2.006 in g^yy∂_y²) and 1.43 at the innermost point
(bump tail), vs 1272's gauge form at 1.34e-6. O(naive); ladder spent.

## 3. Entry controls — ALL PASS
- EC-STACK: 3.12.3 / 2.5.5 / 1.18.1 / 1.3.0 / 1.14.0, as banked.
- EC-CANCEL: κ=0, ε=+0.04, β=1.0, 120 radii through tcov_tshear +
  Gram–Schmidt frame vs 1267's banked rows — **diff 0.0,
  0 mismatches**, every field.
- EC-JET: analytic dg/d2 (incl. shear terms) vs FD of the direct
  metric at 3 points, κ=1e-4: dg err ≤ 8.1e-10, d2-diag err
  ≤ 2.1e-7, halving-invariant (FD floor; a shear-jet sign error
  would read O(κ/w²) ~ 1.8).
- EC-PRICE: 1271's table reproduced from p1271_points.json —
  best_form = argmin ρ_A and both ratios at diff 0.0; That_dem
  reproduces banked min_margin (max dev 2.78e-17) and D3n
  (8.13e-20); all 54 certificates re-verified as totals.

Route correction, stated in the plan before reading: _frame_mp_true's
tangential legs are not g-orthogonal for this carrier
(γ(eins,eout) = κf ≠ 0), so its η-That spectrum would misread at
O(κ·s) (I-993-1 class). Reads use a Gram–Schmidt-corrected frame,
genuinely orthonormal (Gram off-diagonal max 5.5e-53 over all 864
reads) and reducing mp-exactly to _frame_mp_true at κ=0. Margins are
full-4×4-spectrum; D3n is the (t, radial, tangential-x) block as
registered and does not see the axial leg — margins do, so no pass
can hide in the axial coupling.

## 4. Pose as stated before reading
1267's spin-cancelled host verbatim (ε=+0.04, β=1.0, θ=π/2, dps 50)
plus γ_ij += κf(r)(a_ib_j + b_ia_j), a=x̂, b=ẑ,
f = sech²((r−24.205)/0.0075) (1272's profile verbatim) — the
tangential–axial cross-term γ_xz at the reading plane; z-reflection
broken by the carrier. Ladder κ = ±{3e-6, 1e-5, 3e-5, 1e-4, 3e-4,
1e-3, 3e-3, 1e-2}: 1272's 12 rungs verbatim plus two extension rungs,
because diagonal delivery is O(κ²) at the reading plane (analytic
note in plan) and the extension documents whether cosine rotates
toward diagonal before margin collapse. Sample: **all 54** cancelled
points. Measures and miss rule verbatim 1272. The angular-amplitude
radial–tangential second arm was **not** posed (stated in plan
before reading).

## 5. Reads — 0 passes; shape orthogonal, pair reopens mid-ladder
864 point-rungs: **passes 0**; Type-I 736/864; D3n ≥ F at 830
(34 failures: the two banked dust points × 16 rungs + 2). Miss
anatomy by the pre-stated rule: **SHAPE 736, PAIR 128**.
- **Shape**: max |cosine| = 0.0141 anywhere (κ=1e-2, scale_ratio
  35.7, min_margin −3.76), and it is *negative* — anti-aligned.
  Among the 110 rows with scale_ratio in [0.5, 2], max |cosine| =
  0.0010, best min_margin −0.245. Cosine grows ∝ κ (κ² diagonal vs
  κ off-diagonal); |cosine| = 0.5 extrapolates to κ ~ 0.35, an O(1)
  cross-term at scale_ratio ~350.
- **Diagonal anatomy**: exactly O(κ²), sign-even in κ
  (diagmax/κ² = 308 at the D3n-maximum point). At κ=1e-2 there,
  delivered diag = [−0.0242, −0.00334, +0.0308, −0.00334] vs priced
  [0.190, 0, 0.0150, 0]: the tangential leg delivers with the right
  sign but the dominant t-leg delivers negative — the priced shape
  needs +ρ_A there. Reaching priced leg-0 magnitude needs
  κ ≈ 0.025, where ΔThat_xz ≈ 4.8 and margins are catastrophic.
- **Pair**: non-Type-I at |κ| ∈ [1e-4, 1e-3] (2/54, 15/54, 47/54
  points respectively; im_over_scale up to 0.19) — the t–x flux
  coupling to the x–z shear reopens the complex pair — closing
  again at |κ| ≥ 3e-3 with margins hugely negative (best
  min_margin −3.9e-3 at 3e-3, −1.09e-2 at 1e-2, both at the
  innermost point; band points far worse, e.g. −2.16 at the
  D3n-maximum point, κ=1e-2).
- Best min_margin anywhere: −1.153e-3 (innermost point, κ=3e-4;
  banked deficit −1.368e-3; D3n dust 6.97e-9 < F there at every
  rung, so it could not pass regardless). Reads exactly even in κ
  (z-reflection), as required.

## 6. Spend and incidents
{0 audits / 108 screens / 992 refined} vs caps {40 / 120,000 /
6,000}; projected {0 / 108 / 990}. One append-only spend file
verified as this phase's own before first charge; guard inside
charge() on every path; tranche-banked resumable driver.
- **I-1273-1**: first gauge-precheck run crashed on a float-key
  mismatch (banked radius 24.207749999999997 vs decimal literal
  24.20775) after charging 2 refined, no rows banked. Fixed by
  tolerance lookup reading at the banked radius; re-run re-charged
  2 (992 vs 990 projected). No deciding read affected.

## 7. What remains
The off-diagonal spatial carrier is priced and closed in both posed
forms: radial–tangential is gauge (1272); tangential is genuine
shear but delivers stress orthogonal to the priced shape, with
wrong-sign dominant diagonal leg (1273). Next named channel per the
registered K2 letter: angular-shaped diagonal carriers — parent to
charge. Honest remainder: the angular-amplitude radial–tangential
variant was not posed and is **not** convicted by this anatomy —
with angular dependence, linear-order diagonal ΔG is not excluded by
the reading-plane argument; it needs its own registration if pursued.
1271's price table stands as the target: ΔT tangential
counter-streaming shaped at ρ_A ≈ 1.0–1.2× local block scale, pair
held closed. BREP and 982's member remain NOT FTL-legal at every
outcome.
