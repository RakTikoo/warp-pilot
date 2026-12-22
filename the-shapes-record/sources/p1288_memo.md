# Phase 1288 — Memo: THE FULL TILING — the whole band at once (stage-0 front scoping)

**Verdict: K1p POSITIVE** — at both k = 1 and k = 4, all
120 grid points pass simultaneously (120/120, against the
bar of all 120), with every one of the 1,281 probe radii
also a full pass. The pair-placement offset anchors, tiled
at every grid point of the u = 0.98 spin-cancelled host,
convert every failing class at once: the 21 D-failing
Type-I points (21/21), the 23 margin-failing Type-I points
(23/23), and the 76 non-Type-I flux-pair points (76/76 —
the class flips wholesale). Zero interference at this
density; where supports overlap, the lifts still add.
This is the smooth genus's first fully passing sampled
band at β = 1.0 — at sampled strength, on the test host,
at one angle and one beta. It is not a member and not a
continuum statement.

## Entry controls — ALL PASS at diff 0.0

- EC-STACK: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 /
  mpmath 1.3.0 / sympy 1.14.0, as banked.
- EC-U98 (REPRODUCTION, p1276_lib route verbatim): all
  120 grid rows at diff 0.0, 0 mismatches; assertions
  exact — 44 Type-I, best min_margin
  −6.327799305413324e-05, median min_margin
  −3.0150620293409357e-3 == the reference.
- EC-1283 (REPRODUCTION, p1279_lib.placed_host verbatim
  with 1283's tiling centre list): all 454 of 1283's
  tiling rows (grid + probe union, k ∈ {1, 4}) at
  diff 0.0, 0 mismatches.
- EC-1286 (REPRODUCTION, the same route): all 690 of
  1286's band-composition rows AND all 440 of its
  alone-control rows at diff 0.0, 0 mismatches — the
  second half also verifies the banked alone baselines
  this phase reuses for the 21 D-failing points.
- Static spec check (no charge): the full tiling's
  specs are exactly 120 copies of 1279's pair specs
  modulo centres (240 groups); every fresh alone
  control's specs are exactly 1279's pair specs modulo
  centres.

## The aimed sets (named in the plan before reading)

From 1276's banked rows (u = 0.98, ε = 0.04, β = 1.0).
Pairs are placed at all 120 grid points; the classes are
the census categories. Grid indices into the 120-point
grid (r from 24.17525 to 24.23475, step 5e-4):

| class | count | grid indices | no-write state |
|---|---|---|---|
| D-failing Type-I | 21 | 15–28, 59, 60, 115–119 | Type-I, D3n < F = 1e-8 (7.4e-13…7.9e-9), margins −7.46e-5…−6.40e-3 |
| margin-failing Type-I | 23 | 29–43, 57, 58, 61–66 | Type-I, D3n ≥ F (1.02e-8…5.09e-7), margins −2.25e-3…−9.22e-3 |
| non-Type-I | 76 | 0–14, 44–56, 67–114 | the flux-pair class; no margin/D3n reading |

The 21 D-failing points keep the pairs 1286 placed; the
99 remaining points are newly aimed. No-write, the grid
has 0 full passes.

## The pose

The u = 0.98 spin-cancelled host verbatim plus
pair-placement anchor groups (1279's placement: two
banked narrow HDN groups, width 0.0002 verbatim, jets
× k, bracketing each aimed point at ±1e-4) at all 120
grid points at once — 240 groups — at k ∈ {1, 4}.
Reads per k: the full 120-point grid plus the probe
union of all 240 groups (per-centre offsets ±5e-5,
±1e-4, ±1.5e-4; deduped by exact float: exactly 1,281
radii, stated in the plan before reading), θ = π/2,
β = 1.0, dps 50.

**Alone controls** (for the interference census): every
aimed point of the two Type-I classes (44) and a stated
sample of the non-Type-I class — the 20 points whose
grid index is divisible by 4 (0, 4, 8, 12, 44, 48, 52,
56, 68…112), spanning all three non-Type-I stretches.
Each control reads the point's pair alone over its
11-radius probe union. The 23 margin-failing and 20
sampled points were read fresh in this phase; the 21
D-failing baselines are 1286's banked alone rows (and
1279's pair rows for 24.23475), reproduced at diff 0.0
under EC-1286 before use — the 1286 precedent.

## The reads

**Grid: 120/120 full passes at k = 1 and at k = 4.**
Every grid point is Type-I in composition (120/120, from
44 no-write). Conversion census by class, identical at
both k:

| class | converted |
|---|---|
| D-failing Type-I | 21/21 |
| margin-failing Type-I | 23/23 |
| non-Type-I | 76/76 |

The passes are not hairline. Grid minima at k = 1:
min_margin +0.2895, D3n ≥ 3.85e-3 at every point
(median min_margin +0.3148). At k = 4: min_margin
+1.158, D3n ≥ 6.46e-2 (median +1.2413). The no-write
reference median over the closed set was
−3.0150620293409357e-3; the composition's grid is
entirely Type-I, so its median is over all 120 rows.

**Interiors: all 1,281 probe radii are full passes at
both k** (primary bar), and margins-clean as well —
0 failures. Probe minima at k = 1: min_margin +0.01944,
D3n ≥ 5.17e-7 (≈ 50× the F floor); at k = 4: min_margin
+0.114, D3n ≥ 4.76e-4. At this density the interiors and
the grid nearly coincide, and both are clean — the
acceptance-set rule is met at the full tiling's density,
not only at the sparser compositions of 1283/1286.

**Alone controls: every controlled point passes alone
at its aimed point, at both k** — 21/21 D-failing,
23/23 margin-failing, and 20/20 sampled non-Type-I. The
non-Type-I flip is therefore a local property of the
pair, not a collective effect of the tiling: a single
bracketing pair closes the flux pair at its own point
(the sampled points include the deep inner stretch,
indices 0–12, and the long outer stretch, 68–112).

**Interference census (a deciding read; per-owner over
the 64 controlled points, both k): 0 hits, 0 reverse
moves.** 126 radii per k — shared probes in the overlap
zones between neighbouring pairs — change numerically
in composition and ALL still pass, all constructively
(e.g. r = 24.182499999999997 under 24.18275's pair at
k = 1: alone margin +0.18175 / D3n 1.693e-3 →
composition +0.36664 / 6.502e-3) — at full density the
lifts still add where supports overlap, as in 1283 and
1286. No failed rows anywhere in the phase.

## Verdict basis

K1p fires at both k (all 120 grid points pass
simultaneously with interiors clean) → the smooth host
carries a fully passing sampled band at β = 1.0, the
smooth genus's first. K2 fires on neither limb: the
non-Type-I class flips completely (76/76 > 38 at both
k), and no interference appears at this density (0 hits
and 0 interior breaks at both k). The per-class census
and the full per-point record are banked in
p1288_verdict.json.

## Spend

{0 audits / 0 screens / 5,452 refined} vs caps
{40 / 120,000 / 12,000} — exactly the plan's projection
(EC 1,704 = 120 + 454 + 1,130; fresh alone controls
946; composition 2 × 1,401 = 2,802). One append-only
spend file (this phase's own, verified before first
charge), guard inside every charge path, never fired.
No incidents.

## What remains

Banked, not charged here: (i) the band's between-points
state at finer-than-probe sampling and its off-plane
(θ ≠ π/2) state — the front's next question, scoped
from this record per the registration; the present pass
is at the stated probe set (1,281 radii) and the grid,
at one angle; (ii) β ≠ 1.0 — every read here is at
β = 1.0; the u = 0.98 host's pair closure is a β = 1
phenomenon on the banked record (1276's β = 0.1363
control read 0/120 Type-I); (iii) the tiling is 240
write groups on a test host — whether this composition
survives as a construction (a field realisation of the
written host, in the sense of the realisation line) is
not posed here. 1283's tail pass and 1286's band pass
stand as banked. 1271's pass remains a screen. BREP and
982's member remain NOT FTL-legal at every outcome; the
Gate-69 refusal is untouched, and the host here is not
BREP — the member problem is untouched by this result.
