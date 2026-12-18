# Phase 996 — The Linear Stability Screen — Memo

**Subject:** 982's HD member (build form p982-hd-native-analytic; 943's member
as host + 376 writes + 3 S-redesigns), sampled at β ∈ {0, 1.0, 1.0625, 1.25}.
**Charge:** ledger entry 2052 (Intake 54). Registration:
`phase996/work/p996_registration.md` (written before any searching).
**Date:** 2026-12-16.

## Verdict

**T2 — the member fails as a steady configuration, in the EQUILIBRIUM form.**

The member is not a solution of the registered dynamical system. The
dilaton's own field equation (E2: □_{g_E}σ = 0, which the construction never
imposed — it constrained energy conditions, not the field equations) fails
materially at **all four sampled states**: the normalised residual
sup|R_σ|/S_box is **0.9999999999 at β = 0** and **1.0 on the stage-3 point
set at β = 1.0, 1.0625, 1.25**, against the registered audit-precision bar of
1e-9 — an exceedance of ~9 orders of magnitude. In the registered system the
unperturbed σ profile begins dispersing on a timescale of order **1e-3
member units** (∂_t²σ|₀ = R_σ; range 3e-4–6e-3 across the residual field),
against the registered transit scale of **31 member units**. The steady
state is therefore a fiction in the equilibrium sense, before any modal
question is reached.

**Mode form:** no growing mode is confirmed in any family. The two families
that were decided are clean (σ test field at β = 0 and at β > 0, below). The
coupled gravitational families (radial, axial, polar, Family A at β > 0)
could not be decided at screen scope with the instruments built here —
their failure anatomy and the priced successor are given in §4. Per the
registered verdict mapping, a material R_σ carries T2 (equilibrium form)
with the spectrum reported in full alongside, including its gaps; the phase
is not T1 (the equilibrium leg fails) and not T3 (the deciding equilibrium
read is complete at all four sampled states).

**Scope honesty (registered):** this is the LINEAR screen only. Nonlinear
stability is not claimed either way. A material residual does not eliminate
the member in the full theory — whether unfrozen matter response can carry
the σ equation is 994's question, not this screen's — and a clean spectrum
would not have laundered a material residual.

## 1. Registered system and entry controls

System (from 989's KK derivation): Einstein–dilaton,
ds₅² = e^{−σ}g_E + e^{2σ}dy², A = −1/2, B = +1,
S = (1/16π)∫√−g_E[R_E − (15/4)(∂σ)²]. Equations: (E1) G_E = 8π(T_σ + T_ext),
8πT_σ = (15/4)[∂_μσ∂_νσ − ½g_μν(∂σ)²]; (E2) □_{g_E}σ = 0. Supplies frozen:
T_ext := G_E/8π − T_σ on the background. Linearised: δG_E = 8πδT_σ,
δ(□σ) = 0, variables (δa, δm, δS, δσ) only.

| Control | Result |
|---|---|
| EC-996-1 u_max (comparison, bar 1e-9) | **PASS** — 0.5479737825017656 vs banked 0.5479737825015497 (diff 2.16e-13) |
| EC-996-2 thin-SEC β=1 (reproduction, bar 0.0) | **PASS** — 3.411783620131172e-14 reproduced exactly via that_mp987. See the amendment note in §6: this is an adapted-frame read at a wrapped point; it stands as an entry control, decides nothing in 996, and its underlying margin value is flagged for phase 998's re-audit |
| EC-996-3 Φ range (comparison, bar 1e-9) | **PASS** — 0.9733984173224646 / 1.0261634034906297 reproduced at diff 0.0 |
| EC-996-4 system derivation | **PASS** — sympy: T_σ coefficient 15/4, □σ = 0, ∇·T_σ ∝ (□σ)∂σ; numeric leg: identity verified on the atlas, max rel diff 6.95e-15 over 4,515 material points |
| EC-996-5 frozen-metric box ≡ B3 ℓ=0 SL coefficients | **PASS** — a1/a2 − f′/f = 0, a_om/a2 − w/f = 0, ω-independent part 0 (exact, symbolic) |
| EC-996-6 (added in flight, disclosed) B3 potential on analytic Schwarzschild | **PASS** — reproduces f[ℓ(ℓ+1)/r² + 2M/r³] at max diff 1.73e-18 |

All deciding reads went through sound routes only (that_mp987 / the p900
instrument lineage for metric reads; new spectral instruments built and
controlled inside this phase). that_mp962/that_mp980 were not used (retired,
entry 2044). Exterior: the member's tail is the exact Schwarzschild
extension, M_adm = 6.112885737848845 (a1 vs Schwarzschild max diff 6.49e-13).

## 2. The equilibrium read (deciding)

R_σ(r; β) := □_{g(β)}σ, computed from carrier jets and metric functions
directly (spherical formula at β = 0; Cartesian (g, dg) route at β > 0,
validated against the spherical read at β = 0 with max rel err 6.93e-14).

| β | sup\|R_σ\| | sup\|R_σ\|/S_box | where |
|---|---|---|---|
| 0 (full atlas, 21,040 radii) | **252,100.00093116096** | **0.9999999999080057** | r = 4.29135 (a doorway σ-write core); ratio max at r = 4.2892185899 |
| 0 (stage-3 point set) | 797.737 | 0.9798 | r = 12.5 |
| 1.0 (stage-3 point set) | 760.006 | 1.0 | r = 12.5, θ = 0 |
| 1.0625 (stage-3 point set) | 757.203 | 1.0 | r = 12.5, θ = 0 |
| 1.25 (stage-3 point set) | 749.488 | 1.0 | r = 12.5, θ = 0 |

RMS at β = 0: 14,057.95. The residual is the full σ″ of the narrow writes
(at the peak point σ = 5.75e-5, σ′ = −4.763, σ″ = 252,089.96 — no
cancellation: the ratio ~1.0 says the residual is the whole local term
scale). The stage-3 point set (94 σ-write centres + 40 audit radii ×
θ ∈ {0, π/4, π/2}) undersamples the narrowest peaks, which is why its sup is
smaller; the normalised ratio — the registered deciding quantity — is ~1.0
on both sets at every β.

## 3. The spectrum — decided families

### B3: σ test field on the fixed background, β = 0 — CLEAN, decided

Deciding instrument: the Sturm–Liouville form of the separated equation
(coefficients f = e^{A−B+2C}r², w = e^{B−A+2C}r², Ṽ = ℓ(ℓ+1)e^{A+B} — no
background derivatives enter), Prüfer counting + two-grid spectra. Controls:
flat space counts 0/0/0; a manufactured SL bound state recovered exactly
(grid eigenvalue −0.99999958 vs constructed −1; Prüfer count jumps by
exactly 1 across it); the sympy □→SL separation identity verified.

**n_bound = 0 for ℓ = 0, 1, 2** (Prüfer count 0 at R_out = 35, 45, 60; both
grids show zero negative eigenvalues). Margins (Prüfer deficits Δθ):
ℓ = 0: **π/2 exactly** (the ω² = 0 solution is ψ = const — the threshold is
at maximal distance); ℓ = 1: 3.115; ℓ = 2: 3.129. Least positive grid
eigenvalues (finite-box continuum edge, not bound states): +1.24e-3,
+3.47e-3, +7.20e-3. Consistent with the Killing-energy argument.

### Family C: σ test field at β > 0 — CLEAN, decided (test-field scope)

The certificate's hypotheses verified at β ∈ {1.0, 1.0625, 1.25}: ∂_t
everywhere timelike on the stage-3 grid (g_tt max = **−0.2834052340971331**,
at r = 2.4656185899, θ = 0 — the axis, where the shift term vanishes; the
equatorial plane was sampled); g^tt < 0 everywhere on the grid
(max −0.0034990), and analytically g^tt = −1/(Φ(E + β²S²(1 − u·cos²θ)))
with E, Φ > 0 and (1 − u·cos²θ) ≥ 1 − u_max = 0.452 > 0; no horizon
(988's cone scan + u_max < 1); asymptotically flat (exact Schwarzschild
tail). Hence **no growing σ test-field modes at β > 0**. Scope: test field
only — this does not cover coupled gravitational modes at β > 0.

## 4. The spectrum — families not decided at screen scope (priced)

The coupled gravitational eigenproblem about this background resisted three
independent discretisations. The background is **not a solution** of the
registered system (§2), so the linearised operator is not self-adjoint in
the usual inner product — ω² need not be real, and naive spectral
instruments misbehave. The failure anatomy:

- **Radial (Family A at β = 0).** (i) The master-ODE reduction is faithful
  (divisions by c01[β̂], min 7.69e-5, and c11[p], min 0.00384 — zero-free),
  but its Sturm–Liouville conversion is void: the ω² weight Q = a_om/a2
  changes sign 234 times on the atlas (range −611 to +804) and
  P = a1/a2 spikes to 3.1e7 at r = 2.29, overflowing the integrating factor
  (I-996-7). (ii) Two finite-difference pencils returned eigenvalues pinned
  at the Arnoldi shifts (−3e7, −1e7, −1e6 clusters; complex pairs) —
  shift artefacts, withdrawn (I-996-8). (iii) An Evans-function shooting
  scan (Γ = √(−ω²) ∈ [0.001, 700]) found 24 sign-change brackets on the
  atlas mesh, bisected to ω² ∈ [−224,776, −1.99e-6] — but a refined-mesh
  rescan (atlas + midpoints) produced a **different, non-coincident
  bracket set (28 changes)**: the determinant's zeros are not
  grid-converged, and all 24 roots are withdrawn as artefacts. The same
  Evans march on the smooth B3 ℓ=0 problem gives zero sign changes — the
  instrument is sane where coefficients are smooth; the radial
  coefficients (with σ″-scale spikes) defeat it at these resolutions.
  The near-threshold candidates from two superseded instruments
  (Γ ≈ 0.0014 vs Γ ≈ 0.0063) disagree with each other, have extent
  ≫ R_out ≤ 60, and are non-eliminative either way (τ ≥ 159 ≫ 31). The
  deep sector Γ > 700 was never separately decided.
- **Axial B1 (ℓ = 2, β = 0).** Symbolic extraction is banked and clean
  (`work/p996_axial_coefs.json`: (t,φ) carries h0,h0′,h0″ at ω⁰ and h1,h1′
  at iω; (r,φ) carries h1 at ω⁰+ω²; (θ,φ) held back as the check
  equation). The quadratic companion pencil's eigenvalues pinned at
  **every one of the nine Arnoldi shifts** (Im ω ≈ 4000, 1000, 200, 50,
  10, 2, 0.5, 0.05 at the matching shifts) — the discretised system is
  near-singular along grid-scale directions; all candidates withdrawn as
  artefacts. No axial verdict.
- **Polar B2 (ℓ = 1, 2, β = 0).** Not attempted: the same coupled-system
  discretisation problem is expected, and the phase's remaining budget was
  spent establishing that fact on the radial and axial families rather
  than reproducing it a third time.
- **Family A at β > 0.** Not decided: the FD-Jacobian extractor route was
  designed with a validation gate (reproduce the β = 0 radial spectrum)
  that cannot be passed while the β = 0 coupled spectrum is undecided.

**Priced successor (one phase):** a constraint-projected spectral
discretisation (Chebyshev collocation on write-patch subdomains) or a
first-order evolution of the linearised system, starting from the banked
symbolic coefficients (`work/p996_radial_coefs.json`,
`work/p996_axial_coefs.json`). Estimated 40–60k screens-equivalent plus the
extractor's Jacobian validation (~10k screens) for the β > 0 families.
This remainder does not block the verdict: the equilibrium read already
decides T2, and any growing mode a successor finds would add the mode form
to a verdict that already stands.

**Remainder explicitly not covered** (registered): non-ansatz-preserving
angular gravitational modes at β > 0; nonlinear stability (either way).

## 5. Spend

One append-only file (`results/p996_spend.jsonl`), cap guard first, totals
from the cumulative file only. **Final: 1 audit / 98,720 screens / 26
refined**, against caps of 150 / 150,000 / 15,000. (The stage-3 rerun after
I-996-9 is charged in full.)

## 6. Amendment — entry 2055 / incident I-993-1 (frame warning)

Application recorded in `work/p996_amendment_2055.md`. **Non-application to
every 996 deciding quantity, with reason:** all spectral/eigenvalue
quantities in this phase are computed from the metric and field profiles
directly (the SL, grid and Evans systems derive from the (A, B, C, σ)
profiles via the sympy engine; R_σ from carrier jets + metric functions and
from the Cartesian (g, dg) route; Family C from coordinate-component sign
reads). No deciding quantity passes through an adapted-frame Type-I/D3
read, so the lineage frames were never used and phase 993's rebuilt frame
was not needed. **EC-996-2 is** an adapted-frame energy-condition read at a
wrapped point (r = 2.5906185899, inside the σ-write region); per clause (3)
of the amendment the reproduction stands as an entry control, it decides
nothing in 996, and **the underlying margin value is flagged for phase
998's re-audit**.

## 7. Incidents (on the face)

- **I-996-1:** stage-0 d3 finite-difference check invalid (h = 1e-4 vs
  narrowest write width 2e-4; PPoly d3 jumps at knots). No deciding read
  rested on it; superseded by the stage-1 adaptive check (PASS).
- **I-996-2:** first B3 Liouville potential used μ = e^{B/2+C}r from a
  wrong product f_c·w (correct: e^{4C}r⁴, μ = e^C r); produced 2 spurious
  "bound states" per ℓ. Caught by the Schwarzschild known-case check
  (EC-996-6) before any deciding use; those counts VOID.
- **I-996-3:** grid-march Prüfer counts garbage for ℓ ≥ 1 (−7.9e7 "bound
  states") — RK4 march fails at the centrifugal origin singularity;
  superseded by adaptive integration.
- **I-996-4:** Liouville-potential grid spectra aliased on the spiky
  C″ = σ″ term (counts 2/2/0 across grids); potential route demoted — the
  derivative-free SL route is B3's deciding instrument.
- **I-996-5:** SL-Prüfer fixed-step march unstable at the regular centre
  (f ~ r² stiffness): flat-space ℓ=2 control wound 14 spurious turns.
  Fixed by adaptive DOP853 integration; controls then pass exactly.
- **I-996-6:** the stage-2d axial "master equation" (eliminating h1 via
  eq_rφ into eq_tφ) is ω-free — that pair is the Bianchi-dependent
  constraint, not the wave equation; stage-2d axial coefficients VOID
  (the U, V saved there remain valid as eq_rφ's pointwise solution). The
  dynamical axial equation is eq_θφ.
- **I-996-7:** radial SL conversion void (Q sign changes ×234; P spikes
  3.1e7; integrating factor overflows, log f → 11,777). Stage 2e crashed on
  the resulting NaNs.
- **I-996-8:** both radial FD pencils (master-ODE and unreduced-system)
  returned shift-pinned eigenvalues and are withdrawn as deciding
  instruments; the Evans determinant's zeros then also failed mesh
  refinement (§4), withdrawing the stage-2i/2j root set.
- **I-996-9:** stage 3's first run initialised the g_tt accumulator to
  +1.0, so its g_tt_max read was the initialiser, not data. Caught on
  inspection (the β = 0 row is impossible: g_tt = −ΦE < 0 strictly),
  fixed, and stage 3 rerun in full; the rerun's spend is charged. No
  deciding read used the bad value.

## 8. What this means for the member

The member's standing from the audit-set programme is untouched (this
screen neither adds to nor subtracts from the Gate-69 position). What 996
adds: **as a configuration of the Einstein–dilaton system the construction
actually lives in, the member is not an equilibrium** — its σ profile
violates its own field equation at O(1) normalised size at every sampled
speed, and would disperse ~1e-3 member-time units after release, ~4–5
orders of magnitude inside one transit. Any future member that aims to be
a steady state must impose E2 (or exhibit the matter response that carries
it — 994's question) at construction time, not only the energy conditions.
The σ test-field sector, by contrast, is genuinely stable at all four
sampled states (B3 + Family C): the instability is in the background
itself, not in its scalar perturbations.
