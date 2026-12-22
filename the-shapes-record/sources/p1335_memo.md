# Phase 1335 — The genuinely θ-dependent diagonal carrier — MEMO

**Verdict: K2 FAIL — by the map. The ladder was not spent.**
1334 closed the diagonal family on a named constraint:
converting the tail needs a tang-x leg that is a first-class
1/w² term with the priced sign, and it named "genuinely
θ-dependent" forms as the remaining diagonal possibility.
This phase posed exactly that form — per-component angular
profiles, sin²θ vs sin⁴θ split independently across the
radial, tangential-x and axial components (all 8
assignments) — and derived its delivered-direction map
analytically before any reading. **The map excludes it, on
both of the registration's questions.** (i) The tang-x leg
carries no angular-jet term at all — the e-column of its
row is identically zero in every basis — and its only
1/w² terms are locked opposite in sign to the t-leg's.
(ii) The family's maximum achievable cosine to 1271's
priced direction outside the support is **0.3168** over the
stated settings — 1334's ceiling (0.3167), moved by at most
0.0001 by any profile assignment. Per the registered K2
letter the diagonal-carrier family closes in all its
forms, and 1330's 10-point candidate stands as the family's
measured best. This is a stage-0 analytic-gate result on a
fixed host, not a construction; 1271's pass remains a
screen; BREP and 982's member remain NOT FTL-legal.
Ledger untouched.

## 1. Entry controls — banked before the gate reading
- **EC-STACK:** 3.12.3 / 2.5.5 / 1.18.1 / 1.3.0 / 1.14.0, exact.
- **EC-PRICE:** 1271's table at diff 0.0 (max dev
  min_margin 2.78e-17, D3n 8.13e-20 — 1330/1333/1334's
  values); all 54 certificates re-verified as totals.
  That_dem sourced from 1334's banked κ=0 EC rows. This is
  the control on the priced directions the map consumes.
- **EC-CANCEL / EC-JET / EC-1330: NOT RUN** — they are
  controls on the 1335 instrument, which the gate made
  unnecessary; the pose they guard was never built.
  Recorded as not-run, with the reason, in
  `p1335_entry_controls.json` (the plan's order_of_work,
  stated before the map was computed). The map is anchored
  on banked measurements independently (§2, validation).

## 2. The analytic map (derived before reading; the gate)
Carrier: γ_ij += A_x(θ)Ft(r)δ_ij + (A_r(θ)Fr(r) −
A_x(θ)Ft(r))n_i n_j + (A_z(θ)Ft(r) − A_x(θ)Ft(r))ẑ_iẑ_j
on 1267's host — frame profile (A_r Fr, A_x Ft, A_z Ft),
each A ∈ {sin²θ, sin⁴θ}. The two profiles differ at the
reading plane only in the u² Taylor coefficient
(−c/R², c = 1 vs 2), so a component scalar's jet is
F0 + F1 v + (F2/2)v² + (F1/(2R) − e/R²)u² + (F1/(2R))w²
with e := cF0. The three basis maps (legs
[t, radial, tang-x, axial] × jets [F0, F1, F2, e]),
derived from abstract jets and **verified entry-by-entry
against an independent object-level sympy linearisation —
96 checks, 0 failures** (`p1335_map_check.py`; the c = 1
reductions reproduce 1334's M_T/M_R exactly):

- M_T (δ): t [0, −2/R, −1, 2/R²]; radial [0, 1/R, 0,
  −1/R²]; **tang-x [0, 1/(2R), 1/2, 0]**; axial
  [0, 1/(2R), 1/2, −1/R²].
- M_R (nn): t [1/R², 1/R, 0, 1/R²]; radial [−1/R², 0, 0,
  0]; **tang-x [0, −1/(2R), 0, 0]**; axial
  [0, −1/(2R), 0, −1/R²].
- M_Z (ẑẑ): t [0, −1/(2R), −1/2, 1/R²]; radial
  [0, 1/(2R), 0, −1/R²]; **tang-x [0, 0, 1/2, 0]**; axial
  [0, 0, 0, 0].

Validation against banked measurements: the equal-profile
reduction reproduces 1330's cosines at both anchor points
(+0.8153 and −0.3166, predicted = measured), and the
c = 1 settings reproduce 1334's direction map at all 54
points (max |Δcos| 2.8e-16 over 6 settings).

**Question (i) — the tang-x leg.** Its e-column — the
angular-jet column, the only place per-component profiles
enter the map — is **identically zero in all three
bases**: splitting the angular profiles by component does
not add, remove or re-weight any tang-x term at linear
order. Its 1/w² (F2) coefficients are +1/2 (δ) and +1/2
(ẑẑ) against t-leg coefficients −1 and −1/2, and the nn
basis has no F2 column: wherever a 1/w² tang-x term
exists it is anti-aligned with the t-leg's, while the
priced tail direction needs tang-x/t ≈ +0.9, same sign.
The e-terms that profiles do move sit in the t, radial
and axial rows at 1/R² class — (w/R)² ≈ 1e-7 relative
beside the bumps' 1/w² terms.

**Question (ii) — the family's reach.** Over the stated
ladder grid at the 44 outside points, the maximum cosine
is **0.3167** (c_r = 1 assignments) / **0.3168** (c_r = 2)
— the profile split moves 1334's ceiling by ≤ 0.0001,
and the maxima are independent of c_x and c_z to four
decimals. The formal span supremum is 0.7054 (c_r = 2,
r = 24.18725) — and it is a cancellation residue, not a
direction of the family: at every top outside point the
two basis deliveries are the same line (|cos(D_t, D_r)| =
1.0000), the achieving ratios are 1e2–1.4e4 with
projection coefficients ~(0.01–0.08, 200–450), and inside
the amplitude envelope the "rotated" direction is
delivered at scale_ratio ≤ 1.4e-4 of priced scale —
SCALE-class by the family's own miss rule, the same
negligible-residue class 1334 banked for its 16 aligned
rows. Incident I-1335-2 records that the plan's
span-based gate definition was the flawed instrument
here and that the gate is read on the achievable-settings
maximum; both numbers are banked in
`p1335_direction_map.json`.

## 3. Incidents
- **I-1335-1:** the first verification run flagged 34/96
  symbolic mismatches, every flagged pair string-identical
  — the check sympified the maps' strings into an
  assumption-free R symbol distinct from its own R, so
  differences could not cancel. Fixed with
  sympify(locals=…); re-run 96/96 agree. No map entry
  changed.
- **I-1335-2:** the plan's gate-family definition (full
  span; gate on the span-projection maximum) was flawed,
  as §2 shows: the span is degenerate at the points that
  matter. Recorded on the verdict's face; the gate read
  on the achievable-settings maximum (0.3168), the
  quantity 1334's map reported. The correction precedes
  any pose spend — no ladder read had run.

## 4. Spend
{0 audits / 108 screens / 0 refined} vs caps {40 /
120,000 / 6,000} — exactly the plan's map-branch
projection (EC-PRICE 108 screens; the map work is
analytic on banked records, no charge, 1334 precedent).
One append-only spend file verified as this phase's own
before first charge. The unspent ladder branch would
have added up to 4,062 refined. **No instrument reads
were run and no driver was launched.**

## 5. What remains
The diagonal-carrier family is closed in all its forms:
isotropic (1330/1333), radial/tangential split (1334),
genuinely θ-dependent (here). The structural reason is
now a map fact, not a measurement summary: at linear
order a diagonal γ delivers a tang-x leg slaved to the
second radial jet with the opposite sign to the t-leg,
and angular shaping — shared or per-component — does not
reach that leg at all. 1330's candidate (10 of 54 points
paid by a genuine metric carrier) stands as the family's
measured best; its open items are unchanged (carrier
realisation, other angles, the β sweep, the continuum
defence). The off-diagonal tensor structures that could
carry a first-class tang-x term are separately decided
(1272 gauge, 1273 wrong shape, 1331 plane-gauge). No
successor is charged here. BREP and 982's member remain
NOT FTL-legal at every outcome.
