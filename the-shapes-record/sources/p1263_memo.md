# Phase 1263 — SSV-type integral identity for the lineage ansatz

**Verdict: K1p ESCAPE FORM.** A symbolically verified integral identity of
SSV type exists for the lineage ansatz, but its non-density side is
sign-indefinite, with one named positive term — the mass–dilaton tracking
term — which is the escape lever. The THEOREM FORM outcome is excluded for
this ansatz: no sign-definite identity of this type exists via the
ADM/Hamiltonian route, for a structural reason (a curl obstruction) that no
choice of divergence split can remove. Scope is this ansatz class only.
No member standing moves; 982's member and BREP remain NOT FTL-legal.

## 1. Novelty control (charge item 1) — PASS

Ledger grep for "integral identity" returns only entry 2371 (the academic
survey that documented the Santiago–Schuster–Visser identity as literature)
and entry 2466 (this charge). Phase 1217's weight arm priced the
certificate's weight functional on banked data — it weighted an existing
certificate bound; it did not derive, or attempt, an identity equating a
volume integral of a density to a functional of the configuration for the
lineage ansatz. That is a different object, and the distinction is stated
in `p1263_plan.json`. SSV appears elsewhere in the record only as
literature positioning and audit framing (Phases 220, 242; entries 1044,
1675, 2140/2141). No prior attempt exists; the anti-loop rule is not
triggered.

## 2. The ansatz and the derivation path

Ansatz as banked: base metric ĝ_tt = −e^{2a(r)}, ĝ_0x = −βS(r),
ĝ_ij = δ_ij + ψ n_i n_j with ψ = B−1, B = 1/(1−2m(r)/r); physical metric
g = e^{2σ(r)}·ĝ (HD Einstein frame). The derivation follows the SSV route
through the Hamiltonian constraint: with ρ16 := 16πρ = 2·G_ab n^a n^b for
the slice normal n,

  ρ16 = R⁽³⁾[γ] + K² − K_ijK^ij,   γ = e^{2σ}γ̂, lapse e^{a+σ},

computed in sympy in coordinates (t, r, θ, φ) with the polar axis along
the boost. Two structural facts fall out immediately: the lapse gradient
a′ appears nowhere, and the only second jet in ρ16 is σ′′ with
coefficient −4e^{−2σ}(1−2m/r) = −4e^{−2σ}/B.

The angular integral closes exactly. Writing ∫ρ16 dΩ = 2·R3j + Kang
(R3j the θ-independent 3-Ricci scalar of γ in jets; Kang the angular
integral of the β² shift sector), the β² sector is first reduced to a
polynomial in μ = cos θ by exact trig reduction modulo sin²θ+cos²θ−1 and
exact polynomial division by (1−μ²) (both remainders exactly zero), which
removes the coordinate poles at the axis before integration.

The static sector then splits in the canonical SSV way,
R3j = D_s + Q_s, where D_s = (1/r²)∂_r(r²𝒜_s) is a pure radial divergence
with

  𝒜_s = −4e^{−2σ}(1−2m/r)·σ′ + 4m e^{−2σ}/r²,

chosen to carry all of R3j's σ′′ content, and the remainder is exactly

  **Q_s = e^{−2σ}·[ −10(1−2m/r)·σ′² − (4/r)·σ′m′ + (12m/r²)·σ′ ]**.

The identity, in full:

  ∫ 16πρ d³x = 4π [r²𝒜_s]₀^∞ + 4π ∫₀^∞ r² Q_s dr + 2π ∫₀^∞ r² Kang dr,

with Kang = 2β²e^{−2a−2σ}/(3r³) × [24σ′²m²S²r − 24σ′²mS²r² + 6σ′²S²r³
+ 24σ′m²S² + 16σ′m²SS′r + 8σ′mm′S²r − 12σ′mS²r − 16σ′mSS′r²
− 4σ′m′S²r² + 4σ′SS′r³ + 16m²SS′ + 8mm′S² − 8mSS′r + 2mS′²r² − S′²r³]
(full machine forms: `phase1263/work/adm_j.txt`, `R3_j.txt`,
`As_j.txt`, `Qs_j.txt`, `Kang_j.txt`; derivation record:
`p1263_derivation.json`).

## 3. Verification

- **Lineage check.** The ADM formula against the lineage Einstein route
  (p944's `analytic_derivs980` + `_einstein_from_derivs`, like-for-like
  G(n,n)) on 982's member at β = 1.0, six radii, equator: relative
  differences 1.4e-16 … 4.2e-13. Decisive.
- **Independent FD check.** A raw numpy central-difference Einstein tensor
  of the stated Cartesian metric (analytic test profiles, β = 0.8,
  no lineage code, no sympy) at 24 random points: median relative diff
  1.5e-3, max absolute diff 9.9e-4, signs agree at all 24 points.
- **Symbolic checks.** Pole-free angular form vs the original ADM
  expression at 60 random jet points: max relative diff 1.6e-15.
  Completed-square split of Q_s (§4) verified identically
  (together() numerator exactly zero). The member-window closure test
  (§5) closes to 4 decimal places.
- The redundant direct symbolic Einstein path never produced output
  (incident I-1263-2); it was not needed and not awaited.

## 4. Where the theorem form dies: the escape hatch

**Static sector.** Q_s's quadratic form in (σ′, m′) has matrix
[[−10(1−2m/r), −2/r], [−2/r, 0]] with determinant −4/r² < 0: indefinite
wherever 2m < r. This is not an artefact of the chosen split. Any
admissible divergence adjustment 𝒜_s → 𝒜_s + φ(m, σ, r) shifts Q_s's
linear coefficients (L_M, L_G) by −(∂φ/∂m, ∂φ/∂σ), a gradient, whose
curl vanishes; the banked split has (L_M, L_G) = (0, 12m e^{−2σ}/r²)
with curl 12e^{−2σ}/r² ≠ 0. So **no admissible split kills both linear
coefficients** — a value×jet cross term survives every split. Completing
the square at m′ = 0:

  Q_s = −10(1−2m/r)e^{−2σ}(σ′ − σ′*)²
        + (18/5)·e^{−2σ}·m²/(r⁴(1−2m/r))
        − (4/r)e^{−2σ}σ′m′,

with the **named positive term (the design lever)**

  **+(18/5)·e^{−2σ}·m² / (r⁴(1−2m/r))**, attained at the tracking slope
  **σ′*(r) = 3m / (5r²(1−2m/r))**, m′ = 0.

Numeric exhibit, exact: at (r=10, m=2, σ=0.05, m′=0, σ′=σ′*=0.02),
Q_s = +0.0021716098032863026, equal to the predicted maximum to all
printed digits; at σ′ = −σ′*, Q_s < 0; at σ′ = 0, Q_s = 0 for any m′
(every Q_s term carries σ′).

**Shift sector.** Kang is also sign-indefinite on jet space: 902
positive / 3098 negative of 4000 random samples (seed 7), with an
explicit positive exhibit banked in `p1263_checks.json`. Its S′² part
alone combines to −(2/3)β²e^{−2a−2σ}S′²(1−2m/r) ≤ 0, but the cross
terms defeat definiteness. Contrast with Natário: there the shift
sector is the whole story and integrates to a negative square
(−(1/32π)∫ω²); here it is one of three channels and is not definite,
and the static sector independently fails definiteness.

**Conclusion.** Both independent channels fail sign-definiteness, so no
SSV-type theorem with a sign-definite side exists for this ansatz via
this route. The continuum wall is **not** a theorem for the lineage
ansatz. The escape hatch is exact and named: a dilaton profile whose
slope tracks σ′*(r) where m ≠ 0 harvests a positive contribution to the
integrated Eulerian density, against a square penalty for deviating
from the tracking slope and a sign-free σ′m′ cross term. This is a
lever on a volume integral, **not** a construction: it says nothing
about pointwise energy conditions at any point, and no standing changes.

## 5. Evaluation on the two banked objects (β = 1.0)

Each piece integrated at its own quadrature strength (boundary exact;
Q_s and Kang are first-jet integrands, band-stable to 0.05% / 0.045%
under density ×4; the totals assembled through the identity — see
`p1263_evaluation.json` for method and the non-converged direct
trapezoids, which are reported as error witnesses only):

| term | 982 member | BREP |
|---|---|---|
| ∫16πρ d³x (assembled) | **−77,471.25** | **−77,471.46** |
| boundary flux 4π[r²𝒜_s] | +307.27 | +307.27 |
| ∫Q_s part (×4π∫r²·) | −63,772.93 | −63,773.14 |
| — positive tracking term | +86.34 | +86.34 |
| — square penalty | −63,173.64 | −63,173.85 |
| — σ′m′ cross term | −685.62 | −685.62 |
| ∫Kang part (β=1) | −14,005.59 | −14,005.59 |
| ∫Kang part (β=0.1363, β² scaling) | −260.19 | −260.19 |

BREP's jets are identical to the member's outside the needle window
(max difference 0.0 on the sampled radii); its window contribution
differs only through Q_s (−0.212), the 𝒜_s flux across the window being
identical by compact support (verified at the edges). The direct
trapezoid of BREP's window density integral is aliased at every density
tried (+62,556 / +49,379 / −10,713 at ×1/×2/×4) — sub-grid write spikes;
the assembled value is the banked one.

**Reading.** On both standing objects the integrated Eulerian density
at β = 1 is large and negative, and the decomposition attributes it:
the dilaton square penalty (−63,174) dominates. The standing objects
do **not** exploit the lever — their σ′ is write-spike-carried, nowhere
near the smooth tracking profile σ′*(r), so they collect only +86.3 of
positive tracking term against −63,174 of penalty. This is a statement
about the volume integral of the slice-normal density on these two
objects; it neither moves nor contradicts their pointwise audit
standings, which are adapted-frame statements at anchor sets.

## 6. Spend, incidents, scope

Spend: **0 audits / 83,720 screens / 0 refined** against caps
{40 / 120,000 / 8,000} (append-only file
`phase1263/results/p1263_spend.jsonl`, guard read inside every charge
path). Incidents I-1263-1…4 are recorded in `p1263_verdict.json`:
the v1 coarse-grid evaluation (superseded), the stillborn direct
symbolic check, the SIGTERM'd term-wise angular integration
(superseded by the exact μ-polynomial reduction), and a JSON
serialisation failure whose contents are banked in
`p1263_derivation.json`.

Scope, binding: ansatz-scoped only — not a general impossibility or
possibility statement about warp configurations. The Natário-class SSV
identity is literature (Santiago–Schuster–Visser), cited as such. The
lever names a profile-design target for one volume integral; it is not
a construction, not a pointwise result, and not FTL legality. 982's
member and BREP remain NOT FTL-legal at this outcome, as at every
outcome of this phase.
