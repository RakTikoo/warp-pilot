# Phase 1331 — Angular-amplitude radial–tangential shear vs 1271's price table

**Verdict: K2 FAIL — pure gauge at the plane by the gauge pre-check. The ladder was not spent.**

1272's radial–tangential shear was pure gauge in plain form. 1273's memo (§7) named the
one honest remainder of that family: shape the shear's amplitude in θ, which breaks the
exact gauge form. This phase posed exactly that variant — and the registration's gauge
pre-check (analytic argument plus smallest-rung measurement, run *before* the ladder)
convicts it at the reading plane. The radial–tangential shear family is now closed in all
three posed forms.

## 1. Novelty control

Ledger grep for "angular-amplitude" / "angular amplitude" / "angular-shaped": **0 hits**
as a posed carrier before this phase. 1273's memo named the variant as the unposed honest
remainder of the shear family; 1331 is that pose. The pose is new; its plane content, it
turns out, is not.

## 2. The pose (stated in `p1331_plan.json` before any reading)

On 1267's spin-cancelled host verbatim (ε = +0.04, β = 1.0, θ = π/2, dps 50):

γ_ij += κ f(r) A(θ) (n_i a_j + a_i n_j), a = x̂,
f(r) = sech²((r − 24.205)/0.0075) (1272 verbatim),
A(θ) = sin²θ = (y/ρ)² — A(π/2) = 1 (full strength at the reading plane), A = 0 on the
boost axis, half strength at θ = π/4 (angular half-width π/4), A′(π/2) = 0, A″(π/2) = −2.

Jets analytic (A_,a = A′ e_a/ρ; d2A[b][a] = A″ e_a e_b/ρ² − A′(e_b m_a + e_a m_b)/ρ²).
Route: 1273's Gram–Schmidt-corrected frame verbatim. Ladder (had it run): 1273's 16 signed
rungs ±{3e-6 … 1e-2} over all 54 cancelled points; measures and miss rule verbatim 1272/1273.

## 3. Entry controls (all banked in `p1331_entry_controls.json` before the pose)

| Control | Result |
|---|---|
| EC-STACK | exact match (py 3.12.3, numpy 2.5.5, scipy 1.18.1, mpmath 1.3.0, sympy 1.14.0) |
| EC-CANCEL | **diff 0.0** — 120/120 κ=0 rows reproduce 1267's banked rows on every field |
| EC-JET | analytic angular jets at the FD floor: dg ≤ 8.11e-10, d2-diag ≤ 2.04e-7, halving-invariant, 3 radii |
| EC-1272a | **diff 0.0** — profile ≡ 1 collapses `tcov_ashear` onto 1272's `tcov_shear` on all 16 Tcov entries (2 points × 2 κ) |
| EC-PRICE | all_ok — 1271's table reproduces; max devs 2.78e-17 / 8.13e-20 / 2.78e-17, identical to 1272/1273's banked values |
| EC-1272b | **FAILED on its stated bar** — incident I-1331-1 (§6) |

## 4. The gauge pre-check — analytic leg

Write h_ij = κ f(r) A(θ)(n_i a_j + a_i n_j). With F′ = f and ξ = κ F(r) A(θ) a,

h = ℒ_ξ δ − κ F(r) · sym(∇A ⊗ a):

the plain part is the Lie derivative (1272's gauge), and the angular shaping leaves a
remainder proportional to ∇A. That remainder is genuinely curved **off** the plane — its
linearised Riemann is nonzero wherever A′(θ) ≠ 0, so the variant is *not* globally pure
gauge. But the price table is read entirely at the plane θ = π/2, and there the sympy
computation (arbitrary radial jets F₀, F₁, F₂; scripts `p1331_gauge_sympy.py`,
`p1331_gauge_check.py`, `p1331_gauge_check2.py`) gives:

- R_xzxz = −(κ/2)(F₁r₀ − F₀)·A′(π/2)/r₀²
- R_yzyz = −(κ/2)F₀·A′(π/2)/r₀²
- R_xyxy = −(κ/2)(F₁r₀ − F₀)·A′(π/2)/r₀²
- every other component 0; **F₂ never appears, and A″(π/2) enters no component at the plane.**

The plane's linearised Riemann is **linear in A′(π/2)** and vanishes for *any* profile
peaked at the plane — A″ is free. Machinery validated three ways: 1273's h_xz = f carrier
reproduces its nonzero Riemann (F₂/2 class); 1272's plain A = 1 reproduces all-zero; a test
profile with A′(π/2) = −1 reproduces exactly the predicted A′-linear components; and a
generic peaked profile A = 1 + q·x²/ρ² (A″ = 2q arbitrary) gives all-zero. For the stated
A = sin²θ, A′(π/2) = 0: **the variant is plane-gauge at linear order for every radial
profile** — its only plane delivery is 1272's background-coupling residual plus O(κ²).

## 5. The gauge pre-check — measured leg (κ = +3e-6, both pre-check points)

| Point | sin²θ \|ΔT̂\|_F/κ | profile-one \|ΔT̂\|_F/κ | cosine | scale ratio |
|---|---|---|---|---|
| innermost r = 24.17525 | 1.3378e-6 | 1.3378e-6 | −2.1e-7 | 3.0e-9 |
| D3n-max r = 24.20775 | 0.16593 | 0.16593 | +1.0e-6 | 2.6e-6 |

Conviction line (1273 verbatim): coefficient < 1 at both points → **convicted at both**.
The innermost coefficient matches 1272's banked plain-form figure (1.34e-6); the D3n-max
coefficient is 1272's memo-anatomy class (~0.108 off-diag at κ = 1e-3). The two profiles'
diagnostics agree digit-for-digit at float64 print precision — at the plane, the angular
shaping changes nothing measurable. Against the naive scale for a genuinely curved carrier
of this radial profile (|f″|/16π = 707.36 at the bump centre; 1273's carrier measured
275.7), the sin²θ plane delivery is six to eight orders of magnitude too small, and what
little arrives is orthogonal to the target (cosine ~1e-6). Both banked sin²θ rows read
pass = False, miss = SHAPE, with min_margin exactly the κ = 0 deficits (−0.0013680554,
−0.2152009345): the carrier moved nothing.

Per the registration, the ladder (862 further refined) was **not spent**.

## 6. Incidents

**I-1331-1 — EC-1272b bar mis-stated (coordinator's error, recorded, not amended).** The
plan required the profile-one smallest-rung coefficient < 1e-3 at *both* pre-check points,
extrapolating 1272's innermost banked figure (1.34e-6) to the D3n-max point — where 1272
banked no smallest-rung row and its memo anatomy already implied a ~0.1-class coefficient.
Measured there: 0.16593, so the control fails as stated. The reproduction it guarded is
established independently: EC-1272a's Tcov identity at diff 0.0 and the innermost match to
1272's banked 1.34e-6. No phase conclusion depends on EC-1272b. Rule reinforced: a control
bar must come from a banked row at the same point and rung, or be labelled an extrapolation.

## 7. Spend

{0 audits / 108 screens / 138 refined} against caps {40 / 120,000 / 6,000} — exactly the
plan's no-ladder projection (EC 134 refined + pre-check 4 refined + EC-PRICE 108 screens).
The unspent ladder would have added 862 refined.

## 8. What remains

1271's price table stands unpaid by every shear form: plain radial–tangential (1272,
gauge), tangential–axial (1273, genuinely curved but wrong shape and sign, diagonal only at
O(κ²)), angular-amplitude radial–tangential (1331, plane-gauge). The A′-linearity result
prices any future radial–tangential pose: to deliver at linear order *at the plane*, the
amplitude's peak must sit off-plane (A′(π/2) ≠ 0) — no such pose is registered here.
Programme standings are unchanged: 982's HD member and the BREP successor stand as
candidates, neither FTL-legal. Phase 1330 (angular-shaped *diagonal* carriers vs the same
table) is a different family and is unaffected by this verdict.
