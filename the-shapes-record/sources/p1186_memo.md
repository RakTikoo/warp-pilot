# Phase 1186 memo — THE MINI-CERTIFICATE KILL-TEST:
# SCREEN THE CARRIERS BY THEIR INTERIORS (CONTINUUM LINE)

**VERDICT: K1p POSITIVE** (registration §6, depth
limb). Judged by their interiors, the three untested
screen-passers split by family. The SPAN family still
violates m inside its supports (SPAN-1: sampled-m in
20/20 row cells, depth −10.99 — 4.0× shallower than
SPAN-4's −44.0, not the ≥10× the limb asks). **The
HDN family does not violate m anywhere in the row:**
on BRED3-HDN-4 and BRED3-HDN-16 the m leg's sampled
side is positive in all 20 cells (row minimum
+1.40e-06 at β = 1.0, +4.22e-06 at β = 0.1363), so
the interior m depth falls from SPAN-4's strip
minimum −44.00227148660968 past the ≥10× threshold
−4.400227148660968 to no violation at all, at the
named HDN parameters (narrow group, width 0.0002,
jets ×4 and ×16). The HDN rows instead refuse on the
D leg's sampled side (sampled_D ~1e-12–1e-15 in
20/20 cells) — so no cell floor-certifies (K1 not
met), the rows are not B-bound-only (the K1p
B-bound limb not met), and K2's premise (every
carrier's interior violates m) is false for HDN.
Stage 1 did not open (no stage-0 pass under §4; the
depth limb does not open stage 1), so no strip
re-read or guard re-read ran; no builder is adopted
and BREP stands. Spend {0 audits / 0 screens /
1,188 refined} vs caps {20 / 30,000 / 8,000}; stage 0
{0 / 0 / 1,188} vs sub-cap {4 / 10,000 / 3,000} —
inside on every axis; no guard softened; no pickle.
Ledger not touched. Phase 1185 untouched.

## Entry controls — both pass, diff 0.0 (90 refined)

- EC-A: BRED2's strip refusal reproduced at the 4
  banked per-beta sampled-m extreme cells (all leg
  fields identical; strip range
  [−44.00227148660968, −37.75851332068058] reproduced
  at its endpoints; min cell sampled_D ≈ 2.4e-09,
  max cell ≈ 4.05e-04).
- EC-B: SPAN-4's screen pass at its worst valley
  V[0] = 24.2148685899 reproduced exactly (valley +
  both flanking anchors, both betas; worst valley
  D3n 2.981384920153598e-07).

## 1. The rows — one row, three carriers, two families

Row: r [24.215, 24.220] × 10 θ cols (dth π/10),
both betas, 20 cells per carrier, all fully inside
the support; the row carries the placed supports of
valleys V[1], V[2], V[3] (and a sliver of V[0]).
Comparison baseline, same instrument, same row:
BRED2 (SPAN-4) banked row-0 cells read sampled_m =
−43.957 in all 10 columns per beta, sampled_D ≈
0.2476.

| carrier | floor/design/sign | modes (20 cells) | row min sampled_m | worst slack_min |
|---|---|---|---|---|
| SPAN-1 | 0 / 0 / 0 | sampled-m ×20 | −10.989164740741629 | −354.06 |
| HDN-4 | 0 / 0 / 0 | sampled-D ×20 | +1.4006411733609107e-06 | −147.30 |
| HDN-16 | 0 / 0 / 0 | sampled-D ×20 | +1.4006411733609107e-06 | −2356.71 |

- **SPAN-1** refuses exactly where SPAN-4 refused —
  the m leg's sampled side, uniformly (−10.9892 in
  every cell at both betas) — but at 4.0× shallower
  depth. The spanning form's interior m signature
  scales down with k (jets ×1 vs ×4) without
  changing sign or genus. The SPAN family is
  m-interior-bound at both tested amplitudes.
- **HDN-4 / HDN-16**: the m leg's sampled side is
  positive in every cell (β = 1.0 range
  [+1.40e-06, +4.08e-06]; β = 0.1363 range
  [+4.22e-06, +4.25e-06]). The narrow group's
  interior does NOT carry the m signature at this
  row. The refusal relocates to the D leg's sampled
  side: sampled_D ∈ [9.6e-15, 3.2e-12] — inter-anchor
  dust. The cell sample grid (0.005 × π/10 cells)
  reads the HDN valleys' D spikes (support ±0.0002,
  ~4% of the cell's r-width, vs SPAN's ±0.00039)
  too sparsely for the cell-min statistic to clear
  F = 1e-08; on BRED2's row the same statistic read
  0.2476. Whether the dust is a coverage artefact
  of the cell grid or the row's true D profile is
  exactly what a tier-2 row decides (§3).
- **HDN-4 strictly dominates HDN-16**: the sampled
  legs are bit-identical in all 20 cells; only the
  variation bounds grow (B_m ×4: 133.06 → 532.24;
  B_D ×16: 147.30 → 2356.69). Jet amplitude in the
  HDN family buys nothing on the sampled side and
  only inflates B. Any further HDN work is at ×4.
- B_D binds the slack everywhere (worst slack_min
  is B_D-driven in all three rows); no cell is
  close on the D leg (slack_D ≈ −147.3 HDN-4 /
  −2356.7 HDN-16 / −9.46 SPAN-1's B_D with
  slack_m −354.1 binding there). No tier-2 price
  is owed under the B-bound limb (no B-bound-only
  row); the tier-2 row price in §3 is the D-coverage
  deciding read, a different instrument question.

## 2. What this decides, separated

- **The interior-m wall is carrier-dependent after
  all.** 1184's anatomy ("every carrier violates m
  in its interior") was drawn from two carriers
  (M2 pair, SPAN-4) at centre/anchor + strip
  strength. At mini-certificate strength the HDN
  narrow group breaks the pattern: its interior is
  m-clean on the sampled side at both betas. The
  wall as posed — the whole write family's interior
  jet signature — does not survive this row.
- **What has NOT been shown:** any certified cell
  (none, in any row); the HDN interior at the other
  7 rows; the HDN placement's guard (recount +
  acceptance never ran on BRED3-HDN-4 — stage 1
  stayed closed, so the audit-defence and
  acceptance state of the HDN placement are
  UNREAD, not clean); the D leg at finer cell
  resolution. BRED3-HDN-4 is a kill-test positive,
  not a successor candidate; BREP stands.
- **The refusal stack is now ordered.** For the
  HDN carrier: (1) D-leg cell coverage at tier-1
  resolution (sampled side, this row); (2) B_D at
  ~147 even where sampled_D is healthy (1181/1184's
  standing bound problem); (3) the guard, unread.
  Each is a separate deciding read; none is priced
  as passed.

## 3. What remains (priced from this phase's rates)

Measured this phase: 18.3 refined/cell average
(366 refined per 20-cell row, all three carriers);
point reads 1 refined each.

- **Logical — the tier-2 mini-row for HDN-4**
  (the deciding read for §1's open question):
  sub-rows at dr = 0.0015 over r [24.215, 24.220]
  (4 sub-rows × 10 cols × 2 betas = 80 cells
  ≈ 1.5k refined). If sampled_D rises above F as
  the grid resolves the ±0.0002 supports, the D
  refusal was coverage; the full HDN-4 strip
  (160 cells ≈ 2.9k refined) + guard (recount
  3,254 screens / 2 audits; acceptance 4,030
  refined — 1184's measured form) is then the
  priced completion, ≈ 8.5k refined total. If the
  dust persists at dr = 0.0015, the D leg's
  cell-min statistic is the wall for narrow
  carriers and the route below is next.
- **Logical — the solve-not-placement route**
  (1181 §6 / 1184 §5, still standing): re-solve
  the placed writes' jets against both legs jointly
  over the support interiors, interior points in
  the objective per the acceptance-set rule
  (entry 2248). Stage-0 design: one valley
  (V[2] = 24.2178685899, centre of this row), the
  HDN-4 group's 12 jet components as variables,
  objective over the row's cell sample points
  inside V[2]'s support plus 26-dir probe points
  at V[2] ± {0.00005, 0.0001, 0.00015}; at this
  phase's 1-refined-per-point rate a solve of
  2–5k point reads prices at ≈ 2–5k refined
  (estimate, from the read rate; the solve's own
  screen count is the construction phase's to
  register).
- **Wild — the on-equation carrier** (1184 §5):
  a carrier whose interior jet is m-neutral by
  construction — an on-equation field over the
  support (the 994/1040 realisation form), ECs read
  off a field satisfying the equations instead of
  imposed by bump jets. Stage-0 design: realise
  one valley's field in the 93-knot-class form,
  read its interior with this phase's row segment
  over that valley's columns (≈ 0.2k refined of
  reads at this phase's rates; the realisation
  solve itself prices from 1040's banked per-firing
  record at charge time). The bump family has now
  refused in three placements on m (resident, M2,
  SPAN) and passed m in one (HDN) while refusing
  on D coverage — the wild route changes the
  object, not the placement, and stays registered
  behind the tier-2 row.

## Incidents

- Inherited p752 RuntimeWarning (log of a negative
  argument, guarded in the lineage lib) appeared in
  driver logs; no deciding read affected. No other
  incidents; no lost pre-charges; all rows completed
  in single runs.

Ledger not touched.
