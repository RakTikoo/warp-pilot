# Phase 1264 memo — THE TRACKING-SIGMA HOST (MEMBER LINE, STAGE-0)

**VERDICT: K1p-INTEGRAL.** Imposing 1263's tracking relation
by construction annihilates the identity's square penalty
identically and flips the static sector's band integral
positive — the lever is real, exact, and total at the
integral level. It does not reach the pointwise audits at
all: the host reads 0/120 Type-I at both betas, with the
block perturbed at the ~1e-3 relative level against a
~31× cure deficit — materially unchanged against 1253.
The lever is integral-level only; the wall's pointwise
status is unchanged. Spend {0 audits / 64,636 screens /
482 refined} vs caps {40 / 200,000 / 6,000} — exactly the
projected total; no guard softened; no pickle. Ledger
not touched.

The question (entry 2469, on 1263's ESCAPE FORM landing):
1263 derived the exact integral identity for the ansatz.
Its static sector Q_s has a completed-square form whose
positive term (18/5)e^{−2σ}m²/(r⁴(1−2m/r)) is attained
when the σ slope tracks σ′*(r) = 3m/(5r²(1−2m/r)) (at
m′ = 0). On both banked objects the square penalty
dominates (−63,174 of the −77,471 integrated density)
because their σ′ is write-spike-carried, far from the
tracking profile; the tracking term contributes only
+86. This phase imposes the tracking relation on 1253's
smooth host and reads both levels: does the penalty
collapse, and does anything at the points change?

## 1. Novelty control — PASS

Verified against the primary records (full record in
p1264_plan.json):

- **1252's host**: σ identically zero (p1252_plan.json
  carriers; p1252_lib.py carries `'_sigma':
  _AnalyticCarrier()` with no jet function).
- **1253's host**: σ identically zero (p1253_plan.json:
  modes 0, "identically 0"; p1253_lib.py: `'_sigma':
  None`, "the base's own state").
- **The lineage's σ is write-carried**: both banked
  objects carry σ writes (p1263_plan.json); the 982
  base σ is identically zero and the member's σ writes
  are all centred at r ≤ 17.67 (p1253_grounding.json).
- **The tracking relation was never imposed**: the
  formula appears in no phase record outside 1263's
  derivation and this phase; every pre-2468 ledger hit
  for "tracking" is in an unrelated sense (solver/branch
  tracking, target tracking, pattern-tracking).

## 2. Entry controls

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy
  1.18.1 / mpmath 1.3.0 / sympy 1.14.0 — identical to
  1253's record.
- **EC-HOST redux**: PASS at diff 0.0 (reproduction).
  BREP at β = 1.0, r = 24.245, θ = π/2 via point_mp_pt:
  D3n 2.5476040827463215e-11, min_margin
  7.921318969979361e-05, s 9.095174477955067e-05,
  Type-I — exactly 1220's EC-DUST record.
- **EC-FLUX**: PASS at diff 0.0 (reproduction). 1252's
  anatomy point through the corrected-driver route: all
  nine block entries string-exact at 25 digits, D3n
  −62.127853352627085, s 3.942071219672746, non-Type-I.
- **EC-IDENTITY**: PASS at diff 0.0 on all four
  registered values — recorded as a REPRODUCTION under
  the rule pre-stated in the plan (the preserved v2
  route is the route that banked the v3 values): total
  −77,471.24887083666; Q_s part −63,772.926202264534;
  penalty −63,173.63874069927; tracking term
  +86.33603353922008. The cross term (−685.6234951044835),
  Kang at β = 1 (−14,005.589819392277), boundary flux
  (+307.267150820156), the direct-trapezoid witness and
  the closure residual also reproduce exactly. Grid
  64,636 radii, charged 64,636 screens before extraction.
- **Host verbatim**: the _S/_a/_m carriers reproduce
  1253's host jets at diff 0.0 (three radii, dps 50).
- **σ jets**: dσ/dr = σ′ and dσ′/dr = σ′′ verified by
  manual central FD at dps 50 with the expected O(h²)
  scaling (2.1e-17 at h = 1e-6; 2.1e-21 at h = 1e-8;
  five radii). See incident I-1264-1.

## 3. The host (stated on the record before reading)

1253's smooth all-carrier host verbatim, PLUS σ imposed
by the tracking relation from the host's own m profile:

- σ′(r) = 3m(r)/(5r²(1 − 2m(r)/r)), pointwise in the
  host's _m Taylor mode.
- Anchor and normalisation: σ(24.235) = 0 at the band's
  outer edge; σ(r) = −∫_r^{24.235} σ′*(s) ds.
- σ′′ from the logarithmic derivative of the tracking
  formula (banked in the plan; FD-verified).
- The σ′m′ cross term is whatever the host's m′ makes
  it — measured below, never assumed away.

Measured profile ranges on the band: m ∈ [6.0667,
6.0692]; m′ ∈ [0.04138, 0.04307]; σ ∈ [−7.478e-4, 0];
σ′ ∈ [0.012422, 0.012504]; σ′′ ∈ [−0.001377, −0.001370];
g = 1 − 2m/r ∈ [0.49811, 0.49914].

## 4. Read (a) — the identity on the host

Band form (the host is a band construction; the numbers
are the band's contribution in 1263's form, trapezoid
N = 6001, stability repeat at N = 12001 with relative
changes ≤ 1e-12; split consistency 8.7e-19; σ on the
grid cross-checked against the mp route to ≤ 5.2e-17):

| piece (band) | host | banked objects (global) |
|---|---|---|
| square penalty | **−6.1e-33** | −63,173.64 |
| tracking term POS | **+0.34237** | +86.34 |
| σ′m′ cross term | −0.03845 | −685.62 |
| **Q_s** | **+0.30392** | −63,772.93 |
| Kang (β = 1) | −92.31370 | −14,005.59 |
| boundary flux (band edges) | −0.13162 | +307.27 (global) |
| assembled total (band) | −92.14140 | −77,471.25 (global) |

**Limb (a) fires, in its strongest form.** The penalty
is identically zero by construction — σ′ = σ′*
pointwise, so the perfect square (σ′ − σ′*)² vanishes —
and measures −6.1e-33, float roundoff of the lambdified
form (integrand max 1.35e-34). Its share of |Q_s| goes
from the banked objects' 0.99060 to 2.0e-32, a collapse
by ~5e31 against the ≥10× bar. The harvest is net-real,
not a bookkeeping cancellation: the band's Q_s is
**+0.3039**, with the cross term at −0.0384 — 11.2% of
the tracking term — so the σ′m′ channel does not eat
the gain. (Domain honesty, on the face: the host's
pieces are band integrals; the banked objects' are
global. The share comparison is domain-free; the
absolute comparison is stated with domains named in
the verdict file. The band's assembled total is a
Kang story — the shift sector contributes −92.31 of
the −92.14 — and the lever does not act on Kang.)

## 5. Read (b) — the pointwise audits

1252's grid verbatim (120 points, θ = π/2, deciding
strength, block dump per point), both betas:

| | β = 1.0, 1264 | β = 1.0, 1253 | β = 0.1363, 1264 | β = 0.1363, 1253 |
|---|---|---|---|---|
| Type-I | **0/120** | 0/120 | **0/120** | 0/120 |
| pass | 0/120 | 0/120 | 0/120 | 0/120 |
| margins present | 0/120 | 0/120 | 0/120 | 0/120 |
| D3n min / med / max | −31.235 / −0.769 / −4.3e-4 | −31.174 / −0.768 / −4.3e-4 | −0.581 / −0.0143 / −8.1e-6 | −0.580 / −0.0143 / −8.0e-6 |
| cure ratio med / max | 0.0206 / 0.0413 | 0.0206 / 0.0410 | 0.0028 / 0.0066 | 0.0028 / 0.0055 |

**Limb (b) does not fire.** No Type-I point appears at
either beta (bar: ≥ 12/120); no point carries margins
(1253's baseline carries none either, so the ≥10×
worst-margin clause has no finite baseline, as
operationalised in the plan before running). At the
EC-FLUX radius side by side (β = 1.0, r = 24.20025):
D3n −31.235 vs −31.171; flux 2.7959 vs 2.7930; gap
0.17963 vs 0.17943; cure ratio 0.032124 vs 0.032122.
The σ imposition perturbs the block at the ~1e-3
relative level; the failure is the same flux dominance
at 100% of points — the flux pair still exceeds the
diagonal gap by a factor ~24–31 everywhere.

## 6. Why the lever does not transfer (measured)

Two parts, both on the record:

1. **Size.** On this host the tracking profile is
   small: σ′* scales as m/r², and with m ≈ 6.07 at
   r ≈ 24.2 the imposed σ is at most 7.5e-4 deep with
   σ′ ≈ 0.0125 and σ′′ ≈ −0.0014. The wall block is set
   by the _S jets (|S′| up to 1.93) at O(1); the σ jets
   enter two to three orders of magnitude below, and
   the measured block perturbation is ~1e-3 relative
   against a ~31× cure deficit.
2. **Kind.** The lever is a perfect square inside a
   volume integral: it annihilates the penalty
   identically and flips the band's static-sector
   integral positive. The pointwise block at the wall
   is flux-carried by the shift profile's own jets
   (1253's anatomy — the gap is a property of the _S
   profile's jet structure), a channel the identity's
   Q_s does not price pointwise. The transfer is now
   measured at zero on this host, not merely unproven.

## 7. Verdict basis

K1p requires both limbs. Limb (a) fires overwhelmingly
(share collapse ~5e31×; net band Q_s positive; cross
term 11.2% of the harvest). Limb (b) does not fire
(0/120 Type-I at both betas; pointwise statistics
materially unchanged). The registered form for exactly
this outcome is **K1p-INTEGRAL**: the lever is real and
integral-level only; the wall's pointwise status is
unchanged; a pointwise-targeted successor may be
scoped only with a stated mechanism for the transfer.
None is stated here and none is charged by this phase.

## Incidents

- **I-1264-1** (check-instrument artefact; no deciding
  read affected): mp.diff returns exactly 0.0 for the
  quad-based σ function in this environment, so the
  banked entry-control check's d(σ) row read −σ′. Both
  derivative relations were re-verified by manual
  central FD at dps 50 with the expected O(h²) scaling
  (p1264_entry_controls_addendum.json). No deciding
  read uses mp.diff; the host jets are the analytic
  formulas themselves.
- **I-1264-2** (caught before any deciding read): the
  first host identity evaluation used a float-grid σ
  with the anchor sign flipped. The registered mp
  cross-check caught it immediately (magnitudes agreed
  to all digits, signs opposed); the grid builder was
  fixed and the evaluation re-run. The wrong-sign run's
  values (I_Qs +0.30347, POS +0.34185, CROSS −0.03839)
  differ from the corrected ones at ~0.15%, as expected
  from e^{−2σ} with |σ| ≤ 7.5e-4. The pointwise route
  uses the mp carrier (correct sign throughout) and
  was never affected. The banked evaluation is the
  corrected run.

## What remains

Nothing charged remains in this phase. For the parent's
map: (i) the tracking lever is confirmed real, exact
and total at the integral level on a smooth host —
penalty identically zero, band Q_s = +0.304, cross term
11.2% of the harvest; (ii) its pointwise transfer on
the smooth host is measured at zero — 0/120 Type-I at
both betas, block perturbed ~1e-3 relative against a
~31× deficit, anatomy unchanged; (iii) the lever's size
on any host scales as m/r² through σ′* — a host whose m
content sits at smaller r or with larger m/r would
carry a larger σ, but no such host is registered here
and the transfer question would remain the same in
kind. Scope restated: one host, one imposed relation,
kill-test depth; no outcome establishes pointwise
compliance anywhere. BREP and 982's member remain NOT
FTL-legal at every outcome. The ledger was not touched;
the verdict is ready to enter through the parent.
