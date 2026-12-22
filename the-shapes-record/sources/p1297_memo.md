# Phase 1297 — the cone flank: does azimuthal rotation couple into the flux slot?

**Verdict: K1p.** The parent's registered prediction holds. The cone
flank obeys 1296's flat-face law at both χ and both peak signs well
inside the stated strength: the implied coefficient c_cone agrees with
c_flat(90) to at most **0.048%** (the stated bar was 2%), against
predictions of −1.398192 / +1.397938 (χ = 30°) and −2.421653 /
+2.421214 (χ = 60°). The azimuthal rotation is not an independent
carrier. The one refinement the reads add — measured, not predicted —
is that the flank's flux differs from the flat face's by a small
additive term that is exactly the chain-rule completion of the law
itself:

> **flux02_cone(χ, w) = c · sin χ · ( S″(ξ) + S′(ξ) · inv_Rls(w) ),**
> c = −0.014095,

i.e. the azimuthal Hessian enters only as S′·κ_az — the second
derivative of the profile in the azimuthal direction — with the law's
own coefficient (implied k = −0.014095 ± 0.000005 across all six
reads). At the peaks this term is 1.5e-4 (χ = 30°) to 4.6e-4 (χ = 60°)
of the S″ term, because κ_az ≈ 0.024–0.072 ≪ |S″/S′| ≈ 154 at the
peak surfaces. With this term included, the orientation law is
complete for this family: any wall patch's flux is priced by its χ,
its S″, its S′·κ_az where the normal rotates azimuthally, and its
1/R_ls where the bend plane contains the motion. Scoping reads on a
stated geometry at sampled strength; a priced law is not a legal
shape. BREP and 982's member remain NOT FTL-legal.

## Entry controls (all pass)

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 /
  mpmath 1.3.0 / sympy 1.14.0 — exact match.
- **EC-1289**: all 19 rows of `p1289_reads.json` reproduced through
  `p1289_lib.audit_box`, max abs diff **0.0**.
- **EC-1296**: all 12 angle-table rows of `p1296_reads.json`
  reproduced through `p1296_lib.audit_cfg` with 1296's exact input
  strings, max abs diff **0.0** (named rows: χ = 0 at w = 0 — the
  flux-free column — and χ = 60° at the +peak).

## The route (as stated in p1297_plan.json before running)

1289's `_tcov_mp_box` verbatim, driven through 1296's `audit_cfg`,
with the cone's chain-rule geometry given directly. Cone: apex at the
origin, axis = the motion (x); flank generator at azimuth 0
ĝ = (−sin χ, cos χ, 0); the w = 0 read point is p0 = R_REF·ĝ
(R_REF = 24.205). Signed distance to the flank
d(p) = x cos χ + ρ sin χ, ρ = √(y²+z²), so n = ∇d = (cos χ, sin χ, 0)
at the read point (1296's convention) and the level-set Hessian is
H = (sin χ/ρ_axis)·ê_φê_φᵀ — pure azimuthal curvature
κ_az = sin χ/ρ_axis, zero along the slant (along the slant the normal
does not rotate at all). At signed offset w,
ρ_axis(w) = R_REF cos χ + w sin χ and
inv_Rls(w) = sin χ/ρ_axis(w): 0.023853 (χ = 30°) and 0.071558
(χ = 60°) at w = 0 — bracketing the spherical route's 1/ξ = 0.0413,
so the azimuthal curvature is exercised at the family's standing
strength. With Q = I − ĝĝᵀ (the projector perp to the straight
direction — the cylinder/edge pattern), Q − nnᵀ = ê_φê_φᵀ exactly,
so inv_Rls·(Q − nnᵀ) = H exactly (verified at dps 40 before running:
max discrepancy ~4e-43). χ = 90° is not posed on the cone (in this
placement ρ_axis → 0; the transverse case is 1296's χ = 90° flat row
and 1287's cylinder), and χ = 0 is 1296's flat front face.

Independent validation, no chain-rule helpers anywhere: an explicit
finite-difference Einstein tensor (1296's `tcov_fd`, 1289's 5-point
stencils, h = 2e-6) on the cone metric as a function of position —
ξ(p) = R_REF + d(p), n(p) = ∇d(p) pointwise, carrier values only — at
χ ∈ {30°, 60°} × w ∈ {0, +peak}. All four FD points pass the stated
1e-6 bar by ~8 orders: max abs diffs 2.5e-15, 4.6e-15 (χ = 30°) and
4.3e-15, 1.5e-14 (χ = 60°).

## The cone table (β = 1.0, all-carrier host)

| χ | w | flux02 | im/s | s | Type-I | D3n | flat-face flux02 (1296) |
|---|---|---|---|---|---|---|---|
| 30° | −peak | +1.398155 | 0.99991 | 1.398 | no | −7.81 | +1.397938 |
| 30° | 0 | +7.579e-04 | 0.0392 | 9.349e-03 | no | −9.3e-10 | +4.331e-04 |
| 30° | +peak | −1.397975 | 0.99997 | 1.398 | no | −7.82 | −1.398192 |
| 60° | −peak | +2.422339 | 0.99974 | 2.422 | no | −23.44 | +2.421214 |
| 60° | 0 | +2.773e-03 | 0.0368 | 2.806e-02 | no | −5.7e-09 | +1.084e-03 |
| 60° | +peak | −2.420528 | 0.99992 | 2.421 | no | −23.43 | −2.421653 |

(Margins are not returned for non-Type-I rows on this extraction, as
in 1296's oblique rows.) The peak rows are the flat law's character
unchanged: non-Type-I at im/s ≈ 1.0, s = |flux02|. The w = 0 rows are
non-Type-I with a small flux, like the flat faces' w = 0 rows.

## The law comparison

Implied c_cone(χ, sign) = flux02/(S″·sin χ) at the peaks, against
1296's per-sign c_flat(90) (+peak −0.0140966, −peak −0.0140941):

| χ | sign | c_cone | rel. dev. |
|---|---|---|---|
| 30° | +peak | −0.0140952 | +9.9e-05 |
| 30° | −peak | −0.0140970 | −2.1e-04 |
| 60° | +peak | −0.0140903 | +4.4e-04 |
| 60° | −peak | −0.0141009 | −4.8e-04 |

All four inside the stated 2% by a factor ≥ 40. The residual
deviation is systematic, not noise: at fixed χ the cone's flux02 is
shifted from the flat face's by the same amount at both peak signs
(+2.17e-4 at 30°, +1.13e-3 at 60°), and the shift at all six reads —
including w = 0, where S″ = 0 and the shift is the whole difference
beyond the flat residual class — is

δ = c · S′(ξ) · sin χ · inv_Rls(w),  implied c = −0.014095 ± 0.000005

(`p1297_analysis.json`). This is the chain rule, not a new carrier:
for a profile S(d(p)), the second derivative along the azimuthal
direction is S″(∇d·ê_φ)² + S′(ê_φᵀHê_φ) = S′·κ_az, and the flux slot
reads it with the same coefficient as the S″ term. So the azimuthal
rotation couples only in the way any Hessian must — through the
profile's own second directional derivative — and the completed law
above prices it exactly. No third carrier exists on this record.

## Bars

- **K1p conditions, all met**: FD validation passes at all four
  points (bar 1e-6, measured ≤ 1.5e-14); the flank obeys the
  flat-face law at both χ and both peak signs within the stated
  strength (max rel. dev. of the implied coefficient 4.8e-4 vs the
  2% bar). Azimuthal rotation is inert as an independent carrier,
  and the orientation law — completed by the S′·κ_az term, which is
  the S″ carrier's own chain-rule form in the azimuthal direction —
  is complete for this family. Door 2's geometry question is fully
  priced.
- K2's trigger (a peak deviation beyond the stated strength) is
  absent at every read.

## Incidents

None. Spend landed exactly on the plan's projection.

## Files

- `p1297_registration.md`, `p1297_plan.json` (route, geometry
  derivation, charge table and the stated strength, written before
  running), `p1297_entry_controls.json`, `p1297_cone.json` (FD
  validation + the 6 reads), `p1297_reads.json`,
  `p1297_analysis.json` (the δ decomposition),
  `p1297_verdict.json`, `p1297_spend.jsonl`; drivers in
  `phase1297/work/`. Final spend {0 audits / 800 screens /
  41 refined} vs caps {40 / 120,000 / 3,000}.
