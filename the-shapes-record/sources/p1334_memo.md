# Phase 1334 — The direction-varying diagonal carrier — MEMO

**Verdict: K2 FAIL.** No stated setting beats 1330's 10-point
control, and no setting converts any point outside the support
[24.20375, 24.20825]. Per the registered K2 letter the
diagonal-carrier family rests on the direction fact, now
measured for the anisotropic form: **splitting the carrier
into independent radial and tangential component profiles
does not rotate the delivered direction.** As the host
actually delivers them, both diagonal bases point in the
same [1, 0, −½, −½] family everywhere; the priced direction's
rotation — tang-x leg ≈ 0 on the support, ≈ +0.71 in the
tail — is not in this family's delivered cone at any scale
that matters. At priced scale the tail delivery is in fact
anti-aligned under every setting (best cosine −0.266 over
680 in-scale outside rows). 1330's candidate stands exactly
where it stood: a genuine metric carrier paying 10 of 54
priced points. This is a stage-0 screen result on a fixed
host, not a construction; 1271's pass remains a screen;
BREP and 982's member remain NOT FTL-legal. Ledger
untouched.

## 1. Entry controls — ALL PASS (banked before the pose)
- **EC-STACK:** 3.12.3 / 2.5.5 / 1.18.1 / 1.3.0 / 1.14.0, exact.
- **EC-CANCEL:** amps_t = amps_r = 0, ISO bumps, 120 radii
  vs 1267's banked rows — **diff 0.0, 0 mismatches**.
- **EC-JET:** per anisotropic setting (both bases active
  with distinct bumps; pure radial), analytic dg/d2 vs FD
  of the direct metric at 3 points: dg err ≤ 8.8e-10,
  d2-diag err ≤ 2.1e-7, halving-invariant (the FD floor;
  a G-term jet sign error would read O(1)).
- **EC-PRICE:** 1271's table at diff 0.0 (max dev
  min_margin 2.78e-17, D3n 8.13e-20 — 1330's values); all
  54 certificates re-verified as totals.
- **EC-1330:** the isotropic reduction (amps_t = amps_r =
  [κ], ISO bumps both, so Fr − Ft is an exact mp zero and
  every radial-basis term vanishes identically) re-reads
  1330's 38 banked pass rows through this phase's route —
  **every field at diff 0.0**. The generalised instrument
  is 1330's instrument.
- **Gauge pre-checks:** isotropic basis at κ=+3e-6:
  |ΔThat|_F/κ = **477.67** at r = 24.20775 and **2.470**
  at r = 24.17525 (1330's banked 477.7 / 2.47) — GENUINE.
  Radial basis at a_r=+3e-6: |ΔThat|_F/|a_r| = **0.0229**
  at r = 24.18225 and **0.0340** at r = 24.17525 —
  GENUINE by the plan's stated line (≥ 0.01; ~17,000×
  1272's gauge floor). The radial basis's delivery is
  real but small: the host suppresses it ~3.7× below the
  flat-background map's prediction (0.086 / 0.116) — a
  scale fact, recorded here; §4 shows it cannot change
  any verdict.

## 2. The analytic map (stated in the plan before reading)
Carrier: γ_ij += sin²θ · (Ft(r) δ_ij + (Fr(r) − Ft(r))
n_i n_j) — frame diagonal (Fr, Ft, Ft); pose family Ft =
a_t·sech²((r−24.205)/0.0075) (support bump), Fr =
a_r·sech²((r−24.186)/0.0125) (tail bump), so the bases'
relative weight varies with r. The delivered-direction
map was computed analytically at linear order before
reading (`p1334_direction_map.json`; basis maps M_T, M_R
exact rational in R, derived by hand and verified
entry-by-entry against an independent sympy
Taylor-polynomial linearisation — all 24 entries agree).
Its structural facts:
- **M_R has no Q″ column.** The radial nn-basis delivery
  carries no 1/w² term anywhere; its legs are 1/R and
  1/R² effects (the jets of the n field itself). Its
  tang-x leg is −Q′/(2R) only — zero at the tail bump's
  centre; its radial leg is the pure value term −Q/R².
- The map reproduces 1330's banked isotropic rows
  exactly (support: direction [1, 0, −0.5, −0.5], cosine
  0.8153 = measured; far tail: cosine −0.3166 =
  measured, directions agreeing to 4 digits).
- **Prediction stated before reading:** maximum
  predicted outside-support cosine over all 44 settings
  +0.3167 (pure radial); joint family −0.289; the radial
  basis reaches priced scale in the tail at the top rung
  (predicted |ΔThat| 0.00116 at the dust point) — so the
  expected tail anatomy was SHAPE at scale, not SCALE.

## 3. Reads — the same 10 points under every setting
2,376 rows (44 settings × 54 points): **342 pass rows,
all in the joint family, all at the same 10 support
points** — the distinct pass set of every passing setting
is exactly 1330's 10 points, and the best setting's count
is 10, the control, never more. The support passes are
robust across the whole a_r range (36 settings carry pass
rows; the radial component's perturbation does not break
them). The pure-radial settings pass nothing anywhere:
with a_t = 0 there is no 1/w²-strength delivery, as the
map said. Miss anatomy: outside the support SHAPE 1,920 /
SCALE 16 — **zero PAIR rows and zero non-Type-I rows in
the whole tail**: the pair is never the obstruction
there, so the between-case (pair-blocked conversion) does
not arise. Inside: PASS 342, MARGIN-RESIDUAL 18,
SHAPE 72, SCALE 8.

## 4. The characterisation (the deciding reads)
- **The radial basis delivers the same direction.** At
  the pre-check points the measured pure-radial delivered
  diagonals are [1, −0.002, −0.594, −0.596] (r =
  24.18225) and [1, −0.001, −0.739, −0.740] (r =
  24.17525) — the [1, 0, −½, −½] family with
  host-enhanced tangential legs, not a rotated
  direction. Anisotropy changes the mixture's weights;
  as delivered, there is effectively one direction to
  mix. (The flat map's basis-R direction differs in
  detail — it is the flat-background linearisation; the
  measured cosines are the deciding reads, and the
  map's qualitative prediction — no tail conversion,
  SHAPE at scale — is what the reads test.)
- **At priced scale the tail is anti-aligned.** Over
  the 680 outside-support rows with scale_ratio in
  [0.5, 2], the best cosine to the priced shape is
  **−0.266**. The priced rotation is not merely
  unreached; at the amplitudes where the carrier
  delivers priced-scale stress in the tail, it delivers
  it in the opposite-signed shape.
- **The only aligned tail rows are negligible.** 16
  outside rows reach cosine ≥ 0.5 — all SCALE-class,
  scale_ratio ≤ 0.0066 (deliveries 150–9,000× below
  priced scale, at the smallest radial rungs near the
  tail bump's centre, where subleading host-coupling
  terms dominate a near-vanishing vector). Their
  min_margins are ≈ −0.019. They convert nothing.
- **Scale is not the obstruction either.** The dust
  point under R(ar=1e-2) reads scale_ratio 0.26 with
  cosine +0.151; correcting the host's measured ~3.7×
  suppression would put it at priced scale near
  a_r ≈ 4e-2 — with the direction still at cosine
  ≈ 0.15, far under the 0.5 SHAPE line. The best
  outside min_margin anywhere is **−0.00128** (dust
  point, R(ar=−1e-2)) — the point's own deficit scale,
  never crossed, as in 1333.

**Answer to the registration's named question:** the
priced rotation is NOT among the directions this form
can deliver. The diagonal-carrier family — isotropic
(1330/1333) and anisotropic (here) — delivers one fixed
direction family, [1, 0, −½, −½] up to sign and
host-level leg reweighting, while 1271's priced direction
rotates from ≈[1, 0, 0, 0] on the support block to
≈[0.71, 0, 0.71, 0] in the tail. Converting the tail
would need a carrier whose delivered tang-x leg is a
first-class 1/w² term with the priced sign — a different
tensor structure (off-diagonal or genuinely
θ-dependent), not another diagonal profile split.

## 5. Spend and incidents
{0 audits / 108 screens / 2,550 refined} vs caps {40 /
120,000 / 6,000} — exactly the plan's projection (EC 174
= 120 + 12 + 38 + pre-checks 4; reads 2,376). One
append-only spend file verified as this phase's own
before first charge; guard inside charge() on every
path; reads banked per tranche as JSONL appends with
fsync; drivers detached under setsid. **No incidents.**

## 6. What remains
Per the K2 letter the diagonal-carrier family rests on
this characterisation. 1330's candidate (10 of 54 points
paid by a genuine metric carrier) stands; its open items
are unchanged in kind — carrier realisation (what field
sector carries a θ-shaped diagonal γ) and scope (other
angles, the β sweep, the continuum defence). This phase
adds the directional constraint in its sharpest form:
any successor carrier must deliver a tang-x pressure leg
at 1/w² strength with r-dependent sign structure
following 1271's priced rotation; no diagonal γ —
isotropic or component-split — does. No successor is
charged here. BREP and 982's member remain NOT FTL-legal
at every outcome.
