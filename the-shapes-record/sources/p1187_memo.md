# Phase 1187 memo — THE HDN-4 TIER-2 MINI-ROW:
# IS THE D DUST A COVERAGE ARTEFACT? (CONTINUUM LINE)

**VERDICT: K2 FAIL** (registration §6). The tier-2
row (80 cells, dr = 0.0015 over the 1186 row span)
floor-certifies nothing: 0/80 at floor, design and
sign tiers, both betas. The row minimum of
sampled_D barely moves — 9.638790987445573e-15
vs the tier-1 row minimum 9.553375237356398e-15,
a lift of 1.009× (β = 1.0: 1.009×; β = 0.1363:
0.997×) against the K1p limb's ≥10× — so K1p is
not met, and the stage-1 gate (≥ 1 floor-certified
row cell) never opened: no strip, no recount, no
acceptance ran, and the HDN-4 placement's guard
remains UNREAD, not clean. BREP stands;
BRED3-HDN-4 remains a kill-test object, not a
successor candidate. But the row's anatomy splits
the D question into three, and only one of the
three is a coverage artefact (§1). Spend
{0 audits / 0 screens / 1,485 refined} vs caps
{20 / 30,000 / 15,000}; stage 0 {0 / 0 / 1,485}
vs sub-cap {4 / 10,000 / 4,000} — inside on every
axis; no guard softened; no pickle. Ledger not
touched. Phase 1185 untouched.

## Entry controls — both pass, diff 0.0 (147 refined)

- EC-1: HDN-4's tier-1 row reproduced at 6 banked
  cells on BRED3-HDN-4 (per beta: min sampled_m,
  max sampled_D, min sampled_D), every leg field
  identical. The tier-1 sampled_m minima
  (+1.4006411733609107e-06 at β = 1.0,
  +4.222652757885819e-06 at β = 0.1363) and both
  endpoints of the tier-1 sampled_D range at both
  betas reproduce exactly.
- EC-2: BRED2's same-row baseline reproduced at
  2 banked row-0 cells (θ [0, π/10], one per
  beta), diff 0.0: sampled_m =
  −43.95667145758032 (β = 1.0),
  −43.956671693370716 (β = 0.1363) — the
  "−43.957 in every column" baseline.

## 1. The row — one span, three different refusals

Row: r [24.215, 24.220] in sub-rows
[24.215, 24.2165], [24.2165, 24.218],
[24.218, 24.2195] (dr = 0.0015) and the closing
[24.2195, 24.220] (dr = 0.0005), × 10 θ cols,
both betas; 80 cells, all fully inside the
support. Refusal modes: B-bound ×60, sampled-D
×20. No banked Gate-69 A1 break falls in any
cell of this row at either beta (the row's
breaks_in_cell total is 0), so the row carries
no retrodiction load either way.

| sub-row | valleys/anchors inside | min sampled_D | min sampled_m | B_D | B_m | worst slack_min | mode |
|---|---|---|---|---|---|---|---|
| [24.215, 24.2165] | V[0] sliver, L[1], V[1] | 30.94 | 10.15 | 4103 | 193.5 | −4072 | B-bound |
| [24.2165, 24.218] | V[2] | 7.78 | 1.828 | 154.2 | 34.93 | −146.5 | B-bound |
| [24.218, 24.2195] | V[3] | 1.189 | 4.982 | 23.65 | 94.71 | −89.72 | B-bound |
| [24.2195, 24.220] | none | 9.64e-15 (β=1.0) | 1.421e-06 | 15.47 | 13.16 | −15.47 | sampled-D |

(Sampled/B values identical at both betas in
sub-rows 1–3 to the digits shown; sub-row 4's
β = 0.1363 sampled_D minimum is 2.949e-12.)

- **The m leg stays solved.** sampled_m is
  positive in all 80 cells (row minima
  +1.4209503662386125e-06 at β = 1.0,
  +4.215722170119197e-06 at β = 0.1363, both in
  sub-row 4). HDN-4's m-clean interior is not a
  tier-1 sampling fluke; it survives the finer
  grid unchanged in character.
- **In spike cells, the dust WAS a coverage
  artefact — at the sampled level.** Every cell
  of sub-rows 1–3 contains a valley or anchor
  spike within its sample grid, and those cells
  read sampled_D = 1.19…30.94, eight to nine
  orders of magnitude above F = 1e-08, where
  the tier-1 row read 9.6e-15…3.2e-12 in the
  same columns. The tier-1 grid's 0.0025-spaced
  r-samples straddled the ±0.0002 HDN supports;
  the tier-2 grid (0.00075 sample spacing) lands
  within 0.000132 of each valley.
- **Those cells refuse on B instead.** The
  certificate's variation bound prices the
  spike-to-dust swing inside the cell: B_D =
  4103 / 154.2 / 23.65 across sub-rows 1–3
  (tier 1: 147.3 uniformly), B_m up to 193.5.
  Of the 60 B-bound cells, 40 bind on the D leg
  and 20 on the m leg (sub-row 3 binds on B_m:
  sampled_m 4.98 vs B_m 94.71). No spike cell
  is close: the best spike-cell slack is
  −22.46. And B shows no collapse law under
  this refinement step — it rose 28× in
  sub-row 1 (147.3 → 4103, where the finer grid
  resolves the sharpest spike edge) and fell
  6.2× in sub-row 3. Position-dependent, not a
  scaling.
- **In spike-free cells, the dust is the field,
  not the grid.** Sub-row 4 contains no valley
  and no anchor; its samples sit ≥ 0.0006 from
  the nearest spike centre, in the s-collapsed
  inter-anchor zone of entry 2298. sampled_D
  there is 9.64e-15…3.2e-12 — tier-1 values,
  unmoved. This is the row minimum, and it sets
  the row-level lift at 1.009×. No grid density
  fixes this: the certificate bounds the field
  between samples, and the field between spikes
  is dust (1175's fine certificate and 1179's
  85-radius scan both read the true profile, not
  an undersampling). Only placement density —
  spikes spaced closer than their width, so no
  point of the window is inter-anchor — changes
  that profile, and §1's B anatomy says even
  then the spike cells' B wall stands in the
  way. No density scaling, of grid or of
  placement, is identified by this read as a
  route to certification.

## 2. What this decides, separated

- **The anchor-placement line's state, updated:**
  m is solved by HDN (both tiers, all 80 cells);
  D's sampled side is solved by coverage wherever
  a spike is in the cell; D certification is
  blocked by (a) the variation bound inside
  spike cells — now the binding refusal in
  60/80 cells — and (b) the true inter-anchor
  dust profile in spike-free territory. "D a
  density question unsolved" (entry 2311) stands,
  sharpened: the density that matters is no
  longer the grid's.
- **What has NOT been shown:** any certified
  cell (none, at either tier); B's behaviour at
  dr = 0.0005 in spike cells (one probe priced
  in §3, not run); the HDN placement's guard
  (recount + acceptance never ran on
  BRED3-HDN-4 — stage 1 stayed closed, so its
  audit-defence and acceptance state are UNREAD,
  not clean); the other 7 rows at tier 2.

## 3. What remains (priced from this phase's rates)

Measured this phase: tier-2 cells 16.7
refined/cell (1,338 refined / 80 cells);
tier-1 cells 18.3 refined/cell (1186); point
reads 1 refined each.

- **Logical — the B-scaling probe** (the one
  scaling question this row leaves open): a
  dr = 0.0005 row over sub-row 3's span
  r [24.218, 24.2195] (3 sub-sub-rows × 10 cols
  × 2 betas = 60 cells ≈ 1.0k refined) — does
  B_D in the best spike-cell family collapse
  toward sampled_D (1.19, B_D 23.65)? A probe,
  not a route: a positive answer still leaves
  sub-row 3's B_m (94.71 vs sampled_m 4.98),
  sub-row 1's B_D (4103), and sub-row 4's dust.
- **Logical — the solve-not-placement route**
  (1181 §6 / 1184 §5 / 1186 §3, still standing,
  anatomy updated): re-solve the placed writes'
  jets against both legs jointly over the
  support interiors, interior points in the
  objective per the acceptance-set rule
  (entry 2248) — and, per this phase, the
  objective must price intra-cell variation
  (the B anatomy: flatten the spike-to-dust
  swing), not only lift sample minima.
  Stage-0 design: one valley
  (V[2] = 24.2178685899, in sub-row 3, the best
  spike-cell family), the HDN-4 group's 12 jet
  components as variables, objective over the
  row's cell sample points inside V[2]'s
  support plus 26-dir probe points at
  V[2] ± {0.00005, 0.0001, 0.00015}; at this
  phase's 1-refined-per-point rate a solve of
  2–5k point reads prices at ≈ 2–5k refined
  (estimate, from the read rate; the solve's
  own screen count is the construction phase's
  to register).
- **Wild — the on-equation carrier** (1184 §5):
  a carrier whose interior jet is m-neutral by
  construction — an on-equation field over the
  support (the 994/1040 realisation form), ECs
  read off a field satisfying the equations
  instead of imposed by bump jets. Stage-0
  design: realise one valley's field in the
  93-knot-class form, read its interior with
  this phase's row segment over that valley's
  columns (≈ 0.2k refined of reads at this
  phase's rates; the realisation solve itself
  prices from 1040's banked per-firing record
  at charge time). After this row the bump
  family's ledger reads: m refused in three
  placements (resident, M2, SPAN) and passed in
  one (HDN); D passed at samples wherever a
  spike is covered and refused on the bound
  that prices the spike's own swing — the wild
  route changes the object, not the placement
  or the grid, and stays registered behind the
  two logical reads.

## Incidents

- Inherited p752 RuntimeWarning (log of a
  negative argument, guarded in the lineage lib)
  appeared in driver logs; no deciding read
  affected. No other incidents; no lost
  pre-charges; every run completed in a single
  process (resumable partials banked but never
  needed).

Ledger not touched.
