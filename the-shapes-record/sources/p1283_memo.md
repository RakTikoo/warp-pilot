# Phase 1283 memo — TILING THE OFFSET ANCHOR:
# COMPOSITION ACROSS THE TAIL (MEMBER LINE)

**VERDICT: K1p POSITIVE** (registration bars, entry
2503). The offset geometry composes across the tail.
Pair-placement HDN anchors aimed at ten points at once
— the 5 cluster points and the next 5 tail points
inward — convert **all ten points to simultaneous full
passes at both k = 1 and k = 4**, with every placed
group's support interior clean at full strength, the
closed set's median margin improved over the no-write
reference, and an interference census of **zero hits**:
no point that passed alone fails in company, at either
amplitude. Where neighbouring pairs' supports overlap,
the reads change — and they change constructively
(margins roughly double, D3n roughly quadruples at the
shared probes). Per the registration, a composition
front toward the band may be scoped. 1279's pass was a
point pass on a test host; this is a ten-point sampled
pass on the same test host's tail — not a member, not
a continuum statement; it does not touch the band's
hard region, BREP, or the Gate-69 refusal. 1271's pass
stays a screen. BREP and 982's member remain NOT
FTL-legal. Spend {0 audits / 0 screens / 1538 refined}
vs caps {40 / 120,000 / 6,000}; no guard fired; no
pickle. Ledger not touched.

## Entry controls — all pass at diff 0.0

- EC-STACK: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1
  / mpmath 1.3.0 / sympy 1.14.0, matching the banked
  record.
- EC-U98 (REPRODUCTION, p1276_lib's route imported
  verbatim): 1276's best rung (u = 0.98, eps = +0.04,
  beta = 1.0) re-read on all 120 grid radii vs 1276's
  banked rows — **diff 0.0 on every field, 0
  mismatches**; summary assertions exact (44 Type-I,
  best min_margin −6.327799305413324e-05, median
  min_margin = the reference −3.0150620293409357).
- EC-1279 (REPRODUCTION, p1279_lib.placed_host
  verbatim): every 1279 ladder row at k ∈ {1, 4} — all
  three placements, grid + probes, **766 rows — diff
  0.0 on every field, 0 mismatches**. The composition
  ran only after both ECs passed.
- Static spec check (no charge): the tiling specs are
  exactly ten copies of 1279's pair specs modulo
  centres (20 groups); each alone control's specs are
  exactly 1279's pair specs modulo centres.

## The ten aimed points (named in the plan before reading)

Grid floats RADII[110:120] — the same floats that key
1277's banked EC tail rows. Cluster (1276/1279's five):
24.23275, 24.233249999999998, 24.233749999999997,
24.23425, 24.23475. Inward five: 24.230249999999998,
24.230749999999997, 24.23125, 24.231749999999998,
24.232249999999997. No-write state (1277's EC rows):
the cluster points are Type-I with margins
−7.46e-5…−6.33e-5 and D3n 1.10e-9…4.53e-9 (all below
F); the inward five are **not Type-I at all**, D3n
−2.27e-8…−7.49e-10 — the inner edge of 1277's D
plateau.

The pose: 1279's pair placement at every aimed point
(two narrow HDN groups, width 0.0002 verbatim, jets ×
k, centred at a ∓/± 1e-4), all twenty groups at once
on the u = 0.98 spin-cancelled host verbatim, through
p1279_lib.placed_host with the centre list as the only
changed parameter. Alone controls (stated in the plan
before reading): the pair alone at each of the nine
aimed points other than 24.23475 (whose alone baseline
is 1279's banked pair rows), read on that point's
probe union — the baseline the interference census
decides against.

## The reads (theta = pi/2, beta = 1.0, dps 50)

**Aimed points — 10/10 pass in composition at both k,
and 10/10 pass alone at both k.** At k = 1 the
composition margins run +0.32208 (innermost) …
+0.32464 (24.23475) with D3n 4.880e-3…4.958e-3; at
k = 4, margins +1.28824…+1.29848 with D3n
7.824e-2…7.949e-2. Every aimed point's composition
read is **bit-identical to its alone read on every
field** — at the aimed points the pairs' supports do
not reach each other, so composition is exact there.
The five inward points, non-Type-I with no anchor,
are converted by a single pair alone (margins +0.322
at k = 1) and stay converted in company.

**Interiors — clean at full strength at both k:** all
107 probe radii of the twenty groups are full passes
(primary and margins-clean alike); 0 interior
failures.

**Closed set:** Type-I 44 → **49** (the five inward
points flip Type-I and pass); grid passes 0 → **10**
(exactly the aimed points — exactly the ten aimed
grid rows differ from the no-write rows, the other
110 are bit-identical); closed-set median min_margin
**−0.0022462938275249022 vs the reference
−0.0030150620293409357 — no worse (better by
7.69e-4)**, at both k (the median sits outside every
support; the improvement is the five new Type-I
points' positive margins entering the statistic).

**Interference census (deciding read; per-owner: each
radius compared against its own point's alone pair;
110 radii compared per k): 0 hits and 0 reverse moves
at both k.** 18 radii per k — all shared probes in
the overlap zones between neighbouring pairs — read
differently in composition than alone, and every one
still passes, all constructively: e.g. at k = 1,
r = 24.2305: alone margin +0.20297 / D3n 1.827e-3 →
composition +0.40281 / 7.637e-3; at k = 4 the same
radius: +0.81177 / 2.932e-2 → +1.61116 / 1.224e-1.
The neighbouring pair's tail roughly doubles the
margin and quadruples D3n where the supports overlap.
The lifts do not merely fail to interfere — in the
overlap they add.

**Verdict basis.** K1p fires at both k = 1 and k = 4:
all 10 aimed points pass simultaneously, all
interiors clean, the set's median margin no worse
than the reference. K2 does not fire at either limb:
no aimed point that passed alone fails in composition
(0 census hits), and no interior breaks, at both k.

## Spend

{0 audits / 0 screens / 1538 refined} vs caps
{40 / 120,000 / 6,000}. Plan projection 1502 (EC-U98
120 + EC-1279 766 + alone controls 162 + composition
454); the +36 is exact-float probe multiplicity (each
alone pair's probe union holds 11 distinct floats, not
the 9 nominal values — ±1e-4 float round-trips do not
all coincide — and the tiling union is 107). One
append-only spend file, this phase's own, verified
before first charge; the guard sat inside every charge
path and never fired. Records banked as they
completed.

## Incidents

- **I-1283-1** (static spec check, no charge, no
  read): the first launch of the main driver halted on
  the tiling spec-check assertion — the check's
  expected side omitted the sort that 1279's own check
  applies (`flat == sorted(flat_pair * 10)`), so ten
  sorted copies were compared against an unsorted
  repetition. The centres matched exactly (20/20) and
  all ten alone checks passed in the same output. The
  check was repaired and re-verified with spend
  unchanged (886, EC-only) before relaunch. No
  deciding read affected.
- **I-1283-2** (verdict assembly, no charge, no
  deciding read): the first banked verdict JSON built
  24.23475's alone baseline from 1279's *full* pair row
  set, which also carries no-write reads at the other
  nine aimed points; its census therefore listed 9
  spurious "reverse moves" (those points' no-write
  rows vs their composition passes) and its aimed
  table carried double-repr keys. The census was
  rebuilt per-owner (each radius against its own
  point's alone pair only) from the banked rows at no
  charge and the verdict re-banked: hits 0 under both
  constructions, reverse moves 0 under the corrected
  one, verdict unchanged (K1p POSITIVE). The corrected
  file supersedes the first.

## What remains

- The composition is proven across a ten-point tail
  stretch at sampled strength (deciding grid + 107
  interior probes at dps 50) on the smooth host. The
  stretch's no-write balance is a tail balance
  (margin/s ≈ −1, s ≈ 6.5e-5); whether the offset
  geometry survives composition back toward the band
  centre — where the balance is not a tail balance —
  is exactly the front this verdict licenses scoping,
  and it is not decided here.
- The overlap finding cuts the other way from 1277's
  centre trade: neighbouring pairs reinforce at shared
  probes. Whether that reinforcement survives denser
  tiling (aimed spacing below the current 5e-4, where
  aimed points would sit inside neighbours' supports)
  is unposed.
- Nothing here is a member or a continuum statement.
  The band's hard region, BREP, and the Gate-69
  refusal are untouched. No member standing moved.
  BREP and 982's member remain NOT FTL-legal at every
  outcome of this phase.

Ledger not touched.
