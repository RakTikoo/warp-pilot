# Phase 1179 memo — THE IN-PLANE D3n KILL-TEST (CONTINUUM LINE)

**VERDICT: K1 PASS (kill-test positive).** The pinned leg is
a property of the member's write *placement*, not of the
write forms' reach and not of any symmetry: three of the
four proven forms lift in-plane D3n at the worst pinned
radius from 2.55e-11 to at or above the floor F = 1e-08
with the other legs unbroken, and the strongest form (the
M2 pair at its banked amplitude) lifts it to 0.376 — ten
orders of magnitude — with margins *healthier* than the
resident state at that point. The pinning's mechanism is
named by the structural read (§3): between the resident
writes' anchor radii the spatial block's own scale
collapses to near-vacuum, and D3n, which carries a factor
s², collapses with it. The margin-redesign campaign is
priced at §5 and **not run**. Spend
{0 audits / 0 screens / 241 refined} vs caps
{20 / 60,000 / 8,000} and stage-0 sub-cap {4 / 20,000 /
2,000} — inside on every axis; no guard softened; no
pickle. Ledger not touched. Phase 1178 untouched.

## Entry controls — both pass, diff 0.0

- EC-1: 1175's maximal inside-support cells re-run through
  p986 `cell_certificate` on BREP reproduce the banked legs
  identically at both betas (sampled_D =
  2.530212460890881e-11 at β = 1.0 /
  2.3714170457692515e-11 at β = 0.1363; 21 refined each).
- EC-2: 1173 SAMPLE-B probe 0 re-read on BREP reproduces
  all banked mp_rep fields at diff 0.0
  (D3n = 0.24759655606779885).

## 1. What the CTRL reads showed first (premise corrected)

The stage-0A control reads at θ = π/2 corrected the
registration's premise before any form was applied. In-plane
D3n on the repaired member is **not** uniformly pinned
across the window: at r = 24.22 it reads 0.2476 and at
r = 24.24 it reads 0.8775 (both betas), while at
r = 24.245 it reads 2.55e-11 and at r = 24.25, 2.32e-09.
The radial scan (85 radii, θ = π/2, β = 1.0) shows the full
structure: D3n is O(0.01–150) in narrow spikes (width
≲ 5e-4) centred on the resident writes' anchor radii —
the 1158 centres sit at spacing 0.0015 across the window —
and sits at a dust background of ~3–4.5e-14 almost
everywhere between them. The certificate's sampled_D is a
min over each cell's 3×3 grid, and the grid radii fall
between anchors in every inside cell; that is why 1175's
sampled side read dust in all 200 inside cells even though
healthy in-plane points exist inside the window. Two
refinements of entry 2294's framing follow: (i) the
near-vanishing is radial (anchor vs inter-anchor), not
directional — at fixed r the block spectrum is essentially
direction-independent (the off-plane probe point P3 and
the in-plane point P4 at r = 24.22 have block eigenvalues
agreeing to ~1e-6 relative; the 1173 probes happened to sit
at anchor radii); (ii) one anchor, r = 24.245, is itself
pinned (2.55e-11 at every θ) — its resident write content
after the 1158 rework carries almost no block scale at its
own centre (s = 9.1e-05).

## 2. Stage 0A — per-form response (θ = π/2, both betas)

At the worst pinned radius, r = 24.245, β = 1.0
(CTRL D3n = 2.5476146630040813e-11, min_margin 7.92e-05):

| form | k | D3n | min_margin | ≥ F, legs ok |
|---|---|---|---|---|
| SPAN | 1 | 2.422e-08 | 9.51e-05 | yes |
| SPAN | 4 | 3.210e-07 | 1.39e-04 | yes |
| HDN | 1 | 1.579e-09 | 1.07e-04 | no (< F) |
| HDN | 4 | 1.662e-08 | 1.89e-04 | yes |
| HDN | 16 | 2.259e-07 | 5.16e-04 | yes |
| M2 | 1 | 3.759e-01 | 2.82 | yes |
| M2 | 4 | 6.014 | 11.29 | yes |
| AMP | 2 | 1.344e-10 | 1.49e-04 | no |
| AMP | 4 | 6.112e-10 | 2.89e-04 | no |
| AMP | 8 | 2.601e-09 | 5.68e-04 | no |

At r = 24.25 (CTRL 2.320e-09): SPAN-1 3.672e-08,
HDN-4 2.694e-08, HDN-16 2.597e-07, M2-1 0.376 — all ≥ F
with margins ≥ 0 and Type-I holding. β = 0.1363 tracks
β = 1.0 throughout (full 88-row table in
p1179_response.json). At the already-healthy radii
(24.22, 24.24) all forms leave D3n O(0.1–10) and margins
positive; M2-1 at 24.24 *lowers* D3n to 9.60e-03 (from
0.877, still ≫ F, margins fine) — noted because a redesign
must re-verify anchor radii it perturbs, not just valleys.
**AMP is the one form that fails the bar**: rescaling the
resident writes (k ≤ 8) never reaches F at a pinned radius.
What lifts the leg is a *new anchor at the read radius*,
not more amplitude on the existing lattice.

## 3. Stage 0B — the structural read (the forcing, named)

Block dumps at named points (full records in
p1179_structural.json; at every point the discriminant
from `cubic_disc_mp` equals the eigenvalue gap product
∏(λi−λj)²/s⁴ exactly — the read is self-consistent):

- **Healthy anchor** (24.24, π/2): block eigenvalues
  (−7.070, 0.838, 1.43e-06), s = 7.07, D3n = 0.877.
- **Inter-anchor dust** (24.2225, π/2): eigenvalues
  (−2.867e-06, −1.371e-06, 1.95e-10), s = 5.66e-06,
  D3n = 3.37e-14. The physical spectrum there is
  ρ = 2.87e-06 with pressures ±1.4e-06 — the point is
  near-vacuum.
- **Pinned anchor** (24.245, π/2): eigenvalues
  (−9.072e-05, −5.724e-06, −2.912e-07), s = 9.10e-05,
  D3n = 2.55e-11.
- **Same point under M2-1**: s = 4.30, eigenvalues
  (−4.304, −0.740, −3.12e-07), D3n = 0.376; the two
  tangential pressures agree to 9 digits
  (−0.7404709757 / −0.7404709748) and the discriminant is
  nevertheless healthy — tangential near-degeneracy does
  **not** drive D3n in this block.

The forcing, stated plainly: **D3n = disc/s⁴ scales as s²
at fixed relative-gap structure, and between the write
anchors the block scale s collapses by ~6 orders of
magnitude (5.7e-06 vs 7–15), suppressing D3n by ~1e-13 to
the dust background. The relative eigenvalue gaps are
O(0.06–0.99) at every point dumped — there is no anomalous
relative degeneracy, no eigenvalue coincidence, and no
symmetry-forced component vanishing behind the pinning.**
The member's stress in the window lives in narrow shells
on its write lattice; between shells the field is
near-vacuum, and an s⁴-normalised discriminant of a
near-vacuum block is dust. Entry 2294's "directional"
anatomy is superseded by this one: the contrast the
certificate saw was anchor vs inter-anchor, sampled
through a grid that falls between anchors. The continuum
wall inside the support is therefore **not** a structural
property of the member family — it is the D-leg shadow of
the same comb structure Gate-69 found in the m leg, and it
yields to anchor placement.

## 4. Side finding (carried plainly; constrains §5)

The CTRL radial scan found four pre-existing in-plane
points at θ = π/2, β = 1.0 inside the window that are
Type-I with **all EC margins negative**: r = 24.2440
(dec −22.67), r = 24.2455 (dec −13.55), r = 24.2495
(dec −6.32), r = 24.2565 (dec −3.29). These are pointwise
violations at non-audit radii on the repaired member,
adjacent to anchors; no test write caused them (they are
CTRL reads). The repaired member's defence stands on its
registered audit and acceptance sets, which do not include
these points — but any redesign certificate over the
window will meet them on the m leg's sampled side.

## 5. The margin-redesign campaign, priced (not run)

From the measured response (M2 pair, k = 1 — the strongest
form, margins improving at lifted points):

- **Construction**: M2 pairs (centres at valley radius
  ± 0.00075, shared width 0.0015, banked narrow-group
  jets) anchored at the inter-anchor valley radii across
  the support window (~29 anchor spacings of 0.0015).
  Direct placement, no solve. Placement verification at
  this phase's measured 8 refined per (radius, both
  betas) form read: ≲ 0.5k refined. The four §4 radii must
  be repaired or explicitly excluded from the claim.
- **Tier-1 deciding read**: the 1175 fine certificate
  (r[24.17,24.27], dr 0.005 / dth π/10, both betas) on the
  redesigned builder — 400 cells at 1175's measured
  16.9 refined/cell ≈ **6,800 refined**. It decides the
  D leg's new sampled side and the m leg at coarse
  spacing.
- **Tier 2, if B binds** (on CTRL, B_m ≥ 1.814 at
  dr 0.005 and D-leg B reached 2886 in spike cells; an
  anchor-filled field changes B's structure, in an
  unmeasured direction): certificate at dr ≈ 0.0015 on
  1175's measured Taylor basis ≈ **79,000 refined**.
- **Total ≈ 86k refined** across tiers, inside a fresh
  cap set; tier 1 decides whether tier 2 is needed. What
  K1 does **not** show: that the lift covers a whole cell
  grid (the campaign's tier-1 question), or that B
  collapses on the redesigned field. Those are the
  campaign's deciding reads, priced above — the kill-test
  question (can any form lift the pinned leg pointwise
  with legs unbroken, and what forces the pinning) is
  answered.

## 6. Measured rates

mp point read (dps 50, sound route): ~0.1 s/read
wall-clock in these drivers; cell certificate 21 refined
per cell at dr 0.005 (EC-1), matching 1175's 16.9–17.9
band. Form builders cost 8 refined per (form, radius,
both betas) read set.

## Incidents

- I-1179-1: inherited p752 RuntimeWarning (log of a
  negative argument, guarded in the lineage lib) appeared
  in driver logs; no deciding read affected.
- Registration deviation, recorded on the face: the
  structural set gained P6 (24.245, π/2 — the pinned
  anchor) and P7 (24.2225, π/2 — inter-anchor dust) after
  the CTRL reads showed the registered P1 (24.24, π/2) is
  anchor-healthy rather than pinned; P1–P5 were all read
  as registered. Stage 1 (scaling extension) was not
  invoked: the K1 bar was met at stage 0, and the
  amplitude ladders already in hand price the campaign.

Ledger not touched.
