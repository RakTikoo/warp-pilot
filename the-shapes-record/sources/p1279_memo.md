# Phase 1279 memo — THE DISPLACED ANCHOR: THE D-LIFT
# AT ITS OFFSETS ON THE SMOOTH HOST (MEMBER LINE)

**VERDICT: K1p POSITIVE** (registration bars, entry
2496). The offset geometry converts. Placing the HDN
anchor so the crossing-cluster point sits at offset
±1e-4 inside the support — where 1277 measured the
anchor's D-lift to live on this host — turns the aimed
cluster point (r = 24.23475) into a **full pass at
every placement and every amplitude**: Type-I, all
margins positive, D3n above the F floor by 2–5 orders
of magnitude, with every placed interior clean at full
strength and the closed set's median margin
bit-identical to the no-write reference. 1277's centre
trade does not re-form at the offset: at the aimed
point the two legs rise together along k. 1276's K1p
and 1277's K2 stand on their own bars; neither is
re-graded. 1271's pass stays a screen. BREP and 982's
member remain NOT FTL-legal. Spend {0 audits /
0 screens / 1647 refined} vs caps {40 / 120,000 /
6,000}; no guard fired; no pickle. Ledger not touched.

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
- EC-1277 (REPRODUCTION, p1277_lib.written_host
  verbatim): 1277's centred-anchor rows at k ∈
  {1, 4, 16} — full grid + 6 interior probes per k,
  378 rows — **diff 0.0 on every field, 0
  mismatches**. This phase's own centred control: the
  displaced ladder below was read only after it
  passed.
- Static spec check (no charge): each placement's
  write specs differ from 1277's centred specs only
  in the 'center' fields; the pair contains exactly
  the two displaced groups.

## The pose (stated in the plan before reading)

The u = 0.98 spin-cancelled host verbatim plus the
banked narrow HDN group (width 0.0002, jets × k,
k ∈ {1, 4, 16}) in three placements. The offset is
**one half-width, 1e-4**, taken from 1277's banked
probe rows: the centred group's probes at R_C ± 1e-4
read D3n 1.2937e-3 / 1.17966e-3 at k = 1, 2.07786e-2 /
1.89512e-2 at k = 4, 0.332785 / 0.303534 at k = 16 —
full passes at every k. Centres: C_MINUS = 24.23475 −
0.0001 = **24.23465** and C_PLUS = 24.23475 + 0.0001 =
**24.234849999999998** (float reprs; both coincide
exactly with 1277's ∓1e-4 probe floats). Placements:
**disp-** (one group at C_MINUS; the aimed point sits
at offset +1e-4), **disp+** (one group at C_PLUS;
offset −1e-4), **pair** (both groups; the aimed point
at +1e-4 from one and −1e-4 from the other). Reads:
the 5 cluster points on the full 120-point grid plus
each placed group's 6 interior probes (centre ±
{5e-5, 1e-4, 1.5e-4}, 1277's relative set), theta =
pi/2, beta = 1.0, dps 50. 1149 ladder reads, 0 failed.

## The reads

Aimed cluster point r = 24.23475 (no-write: Type-I,
min_margin −6.3278e-5, D3n 4.526e-9):

| placement | k | aimed D3n | aimed min_margin | cluster passes | interior (all probes) | median margin vs ref |
|---|---|---|---|---|---|---|
| disp- | 1 | 1.179e-3 | +0.16372 | 1 | all pass | 0.0 (identical) |
| disp- | 4 | 1.894e-2 | +0.65479 | 1 | all pass | 0.0 (identical) |
| disp- | 16 | 3.034e-1 | +2.61912 | 1 | all pass | 0.0 (identical) |
| disp+ | 1 | 1.294e-3 | +0.16095 | 1 | all pass | 0.0 (identical) |
| disp+ | 4 | 2.079e-2 | +0.64371 | 1 | all pass | 0.0 (identical) |
| disp+ | 16 | 3.329e-1 | +2.57480 | 1 | all pass | 0.0 (identical) |
| pair | 1 | 4.958e-3 | +0.32464 | 1 | all pass | 0.0 (identical) |
| pair | 4 | 7.949e-2 | +1.29848 | 1 | all pass | 0.0 (identical) |
| pair | 16 | 1.273 | +5.19406 | 1 | all pass | 0.0 (identical) |

- **The aimed point passes at all 9 (placement, k)** —
  the single grid pass in every configuration, at the
  aimed cluster point, with 44 Type-I at every
  configuration. Under the pair at k = 16 the aimed
  point reads s = 7.919, rho = 7.919, nec = wec =
  dec = 6.557, sec = min_margin = +5.194, D3n =
  1.2726 — not a hairline pass.
- **The interiors are clean at full strength at every
  configuration**: all probes (6 per displaced
  placement, 12 for the pair) are full passes; the
  weakest probe in the whole ladder is a ±5e-5 offset
  (D3n 4.94e-5, margin +0.0337, at k = 1) — still
  ~5,000× above the F floor. The 1186 interior
  property and 1277's transplant both survive the
  displacement.
- **The median condition is met trivially**: the
  closed set's median min_margin is bit-identical to
  the no-write reference −3.0150620293409357 at every
  configuration (the writes touch only points inside
  their supports, none of them the median point).
- **Mirror consistency with 1277**: the displaced
  aimed reads sit next to 1277's centred probes at the
  same |offset| (disp- k = 1: D3n 1.179e-3 vs the
  centred +1e-4 probe's 1.180e-3; disp+ k = 1:
  1.294e-3 vs the −1e-4 probe's 1.294e-3) — the lift
  is a property of the offset inside the support, not
  of the absolute address, exactly as 1277's anatomy
  said. Under the pair the aimed margin is
  near-additive in the two single placements
  (+0.32464 vs +0.16372 + +0.16095 = +0.32467 at
  k = 1) and D3n is about twice their sum (4.958e-3
  vs 2.473e-3).
- The other four cluster points sit outside every
  support in every placement and read bit-identical
  to no-write (still failing on the D leg) — banked
  as posed; this phase aimed at one point.

**Verdict basis.** K1p fires at every (placement, k):
at least one full pass at a cluster point (the aimed
point), all placed interiors clean, the closed set's
median margin no worse than the reference (identical).
K2 does not fire: at no (placement, k) does the trade
re-form — D and the margins rise together at the
aimed point, and no interior breaks. Per the
registration, the offset geometry converts, and a
D-composition direction on the smooth host may be
scoped.

## Spend

{0 audits / 0 screens / 1647 refined} vs caps
{40 / 120,000 / 6,000}. Plan projection ≤ 1650
(EC-U98 120 + EC-1277 378 + ladder ≤ 1152); the
ladder charged 1149 — one exact-float probe
duplicate in each pair configuration was read and
charged once. One append-only spend file, this
phase's own, verified before first charge; the
guard sat inside every charge path and never fired.
Records banked as they completed. **No incidents.**

## What remains

- The conversion is at **one** cluster point. The
  other four cluster points still fail the D leg
  (D3n 1.1e-9 … 4.0e-9, outside every support);
  anchors aimed at each of them — and the question
  whether displaced anchors compose across the whole
  tail, where 1277 measured the D plateau ≈ 6.02e-9
  at every point — are new-registration questions,
  not charged here.
- The pass is at sampled strength (the deciding grid
  + interior probes at dps 50) on the smooth host at
  a tail address whose no-write balance sits at
  margin/s ≈ −1. It is not a member, not a continuum
  statement, and it does not touch the band, BREP, or
  the Gate-69 refusal.
- Whether the offset geometry survives composition
  back toward the band centre — where the balance is
  not a tail balance — is the open form of the
  D-composition direction this verdict licenses
  scoping.
- No member standing moved. BREP stands; 982's
  member and BREP remain NOT FTL-legal at every
  outcome of this phase.

Ledger not touched.
