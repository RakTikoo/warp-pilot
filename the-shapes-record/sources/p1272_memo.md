# Phase 1272 — Off-diagonal spatial carrier vs 1271's price table — MEMO

**Verdict: K2 FAIL on the registered letter, with a decisive caveat.**
0/54 sampled points pass at any rung. But the carrier form stated
before reading — radial–tangential shear
γ_ij += κ f(r)(n_i a_j + a_i n_j), a = x̂ — turns out to be
**linear-gauge-suppressed**: h = ℒ_ξδ for ξ = (κ/2)(∫f dr) a, so the
linear ΔG cancels against the flat part of the metric and only the
coupling to ψ/shift/rotation survives. The measured ΔThat is
~10⁻³ of the priced scale at the largest rung and almost purely
off-diagonal (cosine vs the priced diagonal shape ≤ 4.3×10⁻⁴).
This form is priced and closed decisively; **the off-diagonal
channel in genuine shear form is not priced by this phase**, and
closing the channel on this evidence would be unsound. 1271's pass
remains a screen; nothing here is a construction; BREP and 982's
member remain NOT FTL-legal. Ledger untouched.

## 1. Novelty — PASS
Ledger greps before any carrier read: "shear carrier" 0,
"cross-term carrier" 0, "metric shear" 0; "off-diagonal spatial" /
"spatial-metric carrier" 1 each, both entry 2482 (this charge).
Structural basis: every lineage assembly carries
γ_ij = δ_ij + ψ(r)n_i n_j (optional conformal e^{2σ}); the builder
interface is four radial scalars (_a/_m/_S/_sigma); rotation
(1144/1267) and radial shift (1270) modify only g_0i/g_tt. No
assembly has a channel for an independent spatial cross-term
profile. Near hits distinguished in the plan (1266 shaping, 1267–70
shift-covector channels, 1271 algebraic screen).

## 2. Entry controls — ALL PASS
- EC-STACK: 3.12.3 / 2.5.5 / 1.18.1 / 1.3.0 / 1.14.0, as banked.
- EC-CANCEL: κ=0, ε=+0.04, β=1.0, 120 radii through tcov_shear vs
  1267's banked rows — **diff 0.0, 0 mismatches**, every field.
- EC-JET: analytic dg/d2 (incl. shear terms) vs FD of the direct
  metric at 3 points, κ=10⁻⁴: dg err ≤ 8.1×10⁻¹⁰, d2-diag err
  ≤ 2.1×10⁻⁷, halving-invariant (float-point FD floor; a sign error
  in the shear jets would read O(κ/w²) ~ 0.35, not 10⁻⁷).
- EC-PRICE: 1271's table reproduced from p1271_points.json — 54
  points, best_form = argmin ρ_A and both ratios at diff 0.0;
  That_dem from EC-CANCEL rows + banked p_z reproduces banked
  min_margin (max dev 2.78×10⁻¹⁷) and D3n (8.13×10⁻²⁰); all 54
  certificates re-verified as totals (Type-I, margins ≥ 0,
  D3n ≥ 10⁻⁸).

## 3. Pose as stated before reading
1267's spin-cancelled host verbatim (ε=+0.04, β=1.0, θ=π/2, dps 50;
g_tt/shift verbatim; σ≡0) plus γ_ij += κ f(r)(n_i a_j + a_i n_j),
a = x̂, f = sech²((r−24.205)/0.0075) (1270's bump). At the reading
plane this is the radial–tangential cross-term γ_xy; z-reflection
preserved. Ladder κ ∈ {±3×10⁻⁶, ±10⁻⁵, ±3×10⁻⁵, ±10⁻⁴, ±3×10⁻⁴,
±10⁻³}, fixed in the plan (nominal scale κ/(8πw²) ≈ 707κ brackets
the priced ρ_A 9.8×10⁻⁴–0.19). Sample: **all 54** cancelled points
(innermost r=24.17525, D3n-maximum r=24.20775 included). Shape
measure, stated in the plan: ΔThat (full 4×4, true frame) vs priced
diag(d): relFrob, cosine, scale_ratio; miss rule PAIR > SHAPE
(cosine<0.5) > SCALE (ratio outside [0.5,2]) > MARGIN-RESIDUAL.

## 4. Reads — 0 passes; shape and scale both miss everywhere
648 point-rungs: **passes 0; Type-I 648/648** (pair never reopens);
D3n ≥ F at 624 (the 24 failures are the two dust points × 12 rungs,
as banked). Miss anatomy by the pre-stated rule: **SHAPE 648/648**.
Underneath the rule, both failures are total:
- **Shape**: max |cosine| = 4.25×10⁻⁴. ΔThat is almost purely
  off-diagonal; the priced shape is diagonal. Cosine is
  scale-invariant in the linear regime, so no amplitude fixes this.
- **Scale**: max scale_ratio = 9.96×10⁻⁴ at |κ|=10⁻³ (median
  3.2×10⁻⁵). Linear extrapolation to scale_ratio ~1 needs κ ~ 1 —
  an O(1) metric cross-term, outside any small-carrier regime —
  and shape would still fail.
- Best min_margin over all reads: −1.368×10⁻³, the innermost
  point's banked deficit, essentially unmoved at every rung.
- Anatomy: |ΔThat| is linear in κ with coefficient ~1.34×10⁻⁶ at
  the innermost point (vs naive 707 from κf″/8π — suppression
  ~5×10⁸); at the D3n-maximum point, κ=−10⁻³: ΔThat diag
  ~5×10⁻⁸, off-diag max 1.08×10⁻⁴, priced d = [0.190, 0, 0.0150, 0].

**Why (I-1272-1):** h_ij = κf(r)(n_i a_j + a_i n_j) = (ℒ_ξδ)_ij with
ξ = (κ/2)(∫f dr) a — a radial-dependent translation along the boost
axis. Against the flat part of γ the carrier is pure gauge at
linear order; the residual ΔG is only its coupling to ψ, the shift
and the rotation. The same argument convicts any fixed-axis
n–a symmetrised form (incl. radial–axial). Genuine shear needs a
tensor structure that is not a symmetrised gradient: tangential
x–z cross-term κf(r)(a_i b_j + b_i a_j), b = ẑ, or radial–tangential
shear with angular-dependent amplitude. Neither has been posed.

## 5. Spend and incidents
{0 audits / 108 screens / 774 refined} vs caps {40 / 120,000 /
6,000} — exactly the projected total. One append-only spend file
verified as this phase's own; guard inside charge() on every path;
records banked per tranche; driver resumable.
- **I-1272-1**: the coordinator's stated form is linear-gauge-
  suppressed (above). Discovered from the reads' anatomy; no
  deciding read is invalid — the reads are correct for the stated
  form — but the form never engaged the channel the registration
  meant to price. Recorded here and on the verdict's face.

## 6. What remains
The stated form is closed. The channel is not: a genuine shear form
(tangential x–z, or angular-amplitude radial–tangential) needs its
own registration — parent's call whether that precedes the next
named channel (angular-shaped diagonal carriers). 1271's price
table stands as the target: ΔT tangential counter-streaming shaped
at ρ_A ≈ 1.0–1.2× local block scale, pair held closed. BREP and
982's member remain NOT FTL-legal at every outcome.
