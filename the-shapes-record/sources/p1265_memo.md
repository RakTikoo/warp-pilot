# Phase 1265 — Memo: the quantum allowance vs the measured deficits (stage-0 scoping)

**Verdict: K2 FAIL.** At every stated size (bubble radius 1 m / 10 m / 100 m)
and every named deficit address, the established-physics quantum allowance
falls short of the measured deficit. The best device ratio anywhere in the
table is **1.35 × 10⁻⁵⁵** (D-leg dust address, 1 m bubble, bare Casimir gap) —
a shortfall factor of ~7 × 10⁵⁴. With the apparatus counted, as the ruling
requires, the net negative supply of every device is exactly **zero**. Per the
registered bars, the quantum door closes again, this time by measurement
under Rakshit's own scope. No quantum-supply construction is licensed.

## Ruling addendum (entry 2472, recorded per the steering update)

Rakshit's clarification (2026-12-21 ~17:31 PT) binds this scoping: the
quantum supply must be an **engineered drive component** — "if you are using
Casimir effect use it in a way that could be built." Casimir-class
configurations count only as stated devices (buildable geometry, real
materials at scoping strength, the apparatus's own stress-energy fully
accounted — apparatus accounting is the admission test, not a correction).
Free-space squeezed states with no device do **not** count; a squeezed state
counts only tied to a buildable device (cavity with stated mirrors, mirrors
counted as apparatus). Effect on this phase: the quantum-inequality bounds
are retained only as **ceilings** on what any device can extract — they are
bounds, not devices, and are marked as such in every table. The supply
figures are the Casimir device figures. No comparison work predated the
addendum, so no banked record is superseded.

## The standard applied

A quantum supply counts only inside its established licence (entry 2470):
Casimir-class configurations at their known coefficients; QI-bounded sampled
negative energy (Ford–Roman; Fewster's sharp free-field bounds); apparatus
stress accounted. Nothing beyond established physics; nothing exotic at
large scale. This phase changes no audit — it scopes an allowance.

## (i) The deficit ledger

Conversion, stated on the record before computing (`p1265_plan.json`):
size = physical bubble radius R_b ∈ {1, 10, 100} m (centre to wall mid at
r_w = 24.21846875 code units); code length unit L = R_b / 24.21846875;
ρ_phys [J/m³] = δ_code × (c⁴/G) / L² with c⁴/G = 1.2102555643382063e44 J/m
(scipy CODATA). Basis: the lineage defines That = G_code/(8π)
(`phase998/work/p998_lib.py:276`), so with Einstein's equation the 8π cancels
and T_phys = That_code × c⁴/(G L²). Margins and block components are
eigenvalue combinations of That, i.e. in these units.

| address | deficit (code) | what it is | source |
|---|---|---|---|
| D1 valley m dip | 16.165849 | \|min sampled_m\|, pair background SR2, β = 1.0, r = 24.21846875, θ = π/2 — the m leg's local stress shortfall between grid nodes | 1259 anatomy; entry 2467 |
| D1b SR1 split dip | 9.522505 | \|min sampled_m\|, SR1 on the split base, r = 24.216875 (secondary address) | 1259 control; entry 2467 |
| D2 D-leg dust | 0.003078 | inter-anchor point P7 (plain BREP, r = 24.2225): s = 5.66e-06, D3n = 3.37e-14 vs floor F = 1e-8; δ = s·√(F/D3n) − s via 1179's D3n ~ s² law. **Necessary-scale only** — a supply must also carry the discriminant's gap structure, which raw density does not by itself provide | 1179 structural record |
| D3 left-edge gap | 98.825466 | r = 24.2066185899, β = 1.045, worst dir: gap \|M00−M22\| = 1.621333 vs cure line 2\|M02\| = 100.446800 (M02 = 50.223400). Flux-limb equivalent: M02 excess 49.4125 | 1237 anatomy; cure line per 1244/1249 |

Deficit densities (J/m³): D1: 1.148e48 / 1.148e46 / 1.148e44 at
R_b = 1 / 10 / 100 m. D1b: 6.760e47 / 45 / 43 (×10⁰ pattern: e47, e45, e43).
D2: 2.185e44 / e42 / e40. D3: 7.015e48 / e46 / e44. (All scale as R_b⁻².)

Device gap widths (the region a device must fill; also the plate separation
d — the allowance-favourable choice, since smaller d maximises the Casimir
density): D1: 7.74e-06 / 7.74e-05 / 7.74e-04 m. D1b: ×2 of D1. D2: 6.19e-05 /
6.19e-04 / 6.19e-03 m. D3: 8.26e-06 / 8.26e-05 / 8.26e-04 m.

## (ii) The allowance — engineered devices only, every figure sourced

- **A1 — Casimir parallel-plate device (EM, ideal conductor).**
  ρ_gap = −π²ħc/(720 d⁴), π²ħc/720 = 4.3337e-28 J·m. Stated device: two
  conducting plates, separation d = deficit width, gap centred on the deficit
  address. Source: figure stated in the charge (entry 2470 / registration);
  Casimir 1948 primary. The ideal-conductor coefficient is the upper
  envelope — real-material (Lifshitz, finite-conductivity) corrections only
  reduce |ρ|; direction stated, no factor invented.
- **A2 — scalar-plate variant** = ½ × A1, derived from A1 by the
  two-polarisation mode count (marked derived, not cited). Immaterial at
  these shortfalls.
- **A3 — apparatus accounting (the admission test).** Plates are gold
  (canonical Casimir experimental material; 19300 kg/m³, CRC), thickness
  t_p = d each (stated choice; thicker plates only worsen the accounting).
  Plate rest-energy density ρ_m c² = 1.7346e21 J/m³. Device-period net
  density (gap + two plates) = **+1.156e21 J/m³ > 0 at every address and
  size**: counted with its apparatus, the device is a net *positive*-energy
  object — its accounted net negative supply is 0. The plates must also be
  held against the Casimir attraction pressure |P| = π²ħc/(240 d⁴)
  (derived by differentiating the sourced E/A = −π²ħc/(720 d³)) — an
  ordinary engineering stress, not the binding constraint; the rest-energy
  accounting is.
- **B — cavity device** (buildable cavity, stated mirrors, dimension =
  deficit width): its *sustained* negative density is the Casimir-class
  figure at that dimension (= A1 numerically); any transient squeezed excess
  is bounded by channel C and cannot be sustained in a steady configuration.
- **C — QI ceilings (NOT devices; inadmissible as a standalone supply under
  the addendum; reported as the ceiling on any device).** Ford–Roman
  Lorentzian: ⟨ρ⟩ ≥ −3/(32π²τ₀⁴) (survey report §1). Fewster–Eveson sharp
  form: ⟨ρ⟩_f ≥ −(1/(16π²))∫((√f)″)²dt (survey §1), evaluated here for the
  normalised Lorentzian f: the integral is J/(πτ₀⁴) with
  J = ∫(2u²−1)²(1+u²)⁻⁵du = 0.662680, giving the coefficient
  1.336e-3 per τ₀⁴ (Ford–Roman: 9.499e-3 — FE is ~7× tighter for this
  sampling function; both computed from the sourced formulas, nothing
  invented).
- **Steadiness, stated honestly:** the configuration must persist, so it
  samples any free-field negative energy for unbounded time. The QI bound
  scales as τ₀⁻⁴ and tends to **exactly zero** as τ₀ → ∞: QI-licensed
  *sustained* free-field negative density for a stationary bubble is nil.
  Even the most generous finite choices fail on their own: at region
  light-crossing sampling (cτ₀ = deficit width) the Ford–Roman ceiling is
  the same order as the Casimir device figure; at bubble light-crossing
  (cτ₀ = 2R_b) it is ~21 orders smaller still. Static Casimir devices are
  the separate, boundary-carried case — channels A/B, apparatus included.
- **Excluded by sign:** Boyer's spherical-shell Casimir energy is positive
  (Boyer 1968) — not a supply. **Corroboration, not a ratio input:**
  Pfenning–Ford 1997 (survey §3) — an R = 100 m bubble needs total negative
  energy ~ −6×10⁶² v_s kg with wall thickness ≲ a few ×10² Planck lengths;
  an independent literature statement consistent with this scoping's
  outcome.

## (iii) The comparison — ratios (allowance ÷ deficit)

Every ratio scales as **R_b⁻²** (deficit density ∝ R_b⁻²; device density
∝ R_b⁻⁴ because d ∝ R_b): larger bubbles are strictly worse; 1 m is the
most favourable size at every address. Bare-gap device ratios (A1; A2 = ½×,
B = A1):

| address | R_b = 1 m | 10 m | 100 m |
|---|---|---|---|
| D1 valley m dip | 1.05e-55 | 1.05e-57 | 1.05e-59 |
| D1b SR1 dip | 1.12e-56 | 1.12e-58 | 1.12e-60 |
| D2 D-leg dust | **1.35e-55** | 1.35e-57 | 1.35e-59 |
| D3 left-edge gap | 1.33e-56 | 1.33e-58 | 1.33e-60 |

QI-ceiling ratios (not devices): Ford–Roman at region sampling runs
0.69× the A1 ratios; Fewster–Eveson ~0.10×; at bubble sampling both are
~21 orders lower; at τ₀ → ∞ both are 0. Apparatus-accounted ratios (A3):
**0 everywhere** — the device-period net is positive. Full 72-cell table:
`p1265_comparison.json`; allowance figures: `p1265_allowance.json`;
deficits: `p1265_deficits.json`.

## Verdict basis

K1p required some (address, size) with a device-admissible ratio ≥ 1,
support costs accounted. The maximum device ratio is 1.348e-55 — short by a
factor of ~7.4e54 — and the support-cost accounting independently sets the
net supply to zero. **K2 FAIL** on the registered bars. The shortfall
factors are banked per size and address above; they are the deliverable.
Consequence per the bars: the quantum door closes again, by measurement
under Rakshit's own scope; no quantum-supply construction may be scoped;
the classical line (1264's lever) remains the live route. BREP and 982's
member remain NOT FTL-legal; no standing moves; no audit changes.

## Spend, incidents, remains

Spend {0 audits / 1,680 screens / 100 refined} vs caps {40 / 120,000 /
8,000}. Charge table as stated in `p1265_plan.json` before running (stage 1:
25 refined × 4 addresses — covering all deficit extraction reads, including
the plan-preparation reads; every banked figure was re-extracted
programmatically from the banked files by the driver; stage 2: 96 allowance
figures × 10 screens; stage 3: 72 comparison cells × 10 screens). The cap
guard read the cumulative spend file before every stage block; no guard
fired. Incidents: none. What remains: nothing in this phase — the scoping
is complete and the ratios are the deliverable. Any future reopening would
need a deficit ~55 orders of magnitude smaller or an allowance outside
established physics; neither is on the record.
