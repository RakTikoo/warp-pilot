# Phase 1322 — Memo: the sliced re-pose — the two degenerate points

**Verdict: K1p POSITIVE.** Both of 1317's degenerate points solve with
regular data at finite sig0 slices. Pointwise realisation of the tiled
host now stands at **16/30 with regular data** (1312's 1 + 1317's 13 +
these 2). The runaway was not essential: the solution branch was present
at finite sig0 all along — including at sig0 = 0 — and the free chain's
degenerate-only reading was a property of the chain, which had no force
holding sig0 on the branch's regular window. The slice method (hold the
flat component, solve the rest) is a standing instrument for runaway
directions.

Registration: `p1322_registration.md` (ledger entry 2578; on 1317's
landing, entry 2576). Plan: `p1322_plan.json`, stated before solving.

## The question

At C r = 24.2124 and B r = 24.2094 (both β = 0.1363, on placement C's
tiled host), 1317's restart chain met both deciding bars from R4 onward
and drove the score to ~1e-20, but every endpoint was degenerate: the
σ sector's sig0 (z index 8) ran away (13,114 and 6.0e9) along an exactly
flat direction (Jacobian column norm 2.9e-37 / 4.3e-43; the E_sigma row
self-normalises as |sig0| grows, its residual exactly 0.0). Stage 1
found the DEV span complete at both points. The named question: does a
REGULAR solution exist at these points off the runaway branch?

## Entry controls (all pass before the pose; 49 refined)

- **EC-STACK**: versions equal the banked record.
- **EC-1231**: replayed through the identical code path as 1317's
  (itself 1312's EC-1307a) — every comparison at diff 0.0 (EC-1231a
  tries, EC-1231b max abs diff 0.0, EC-1231c generalisation all 0.0);
  identified source again the phase1011 field-record z. 11 refined.
- **EC-1317**: the two points' banked chain records and stage-1 reads
  reproduced through 1317's own code path, in the I-1317-2 amended form
  stated in the plan before running. Validation at diff 0.0 at both
  points (and against the stage-1 record's validation at diff 0.0);
  the **stage-1 record reproduces at diff 0.0 exactly** at both points
  (residual rows, colnorms, span analyses, sector blocks); the deciding
  summary passes under the mixed tolerance (worst ratios 2.1e-06 /
  3.3e-05). The rows_full-extra limb failed as stated and was amended
  — incident I-1322-1 below. 38 refined.

**Incident I-1322-1 (entry-control amendment, the I-1317-2 precedent).**
EC-1317 as stated in the plan (rows_full extra within max rel diff
1e-9, the I-1312-1 stored-record form) failed at both points before
any pose (worst rel 4.16e5 at C, 1.04e3 at B). A charged diagnosis
(14 refined) walked the extra record entry by entry: only 3 of 18
entries fail at each point, all of them `full_dev_rel` dust entries
(banked values 1e-21…1e-25, absolute diffs ≤ 2.9e-18 — some fifteen
orders below the DEV bar). This is the I-1317-2 mechanism: 1317's
reporting block evaluated rows_full at the fit's full-precision mpf z,
of which only the float64 rounding was banked, and at these runaway
z's the extra record's dust entries are hypersensitive to that
rounding. The extra limb was amended on the record to the same mixed
tolerance (atol 1e-12 + rtol 1e-9) and passes on the whole extra at
both points (worst ratios 1.9e-06 / 2.9e-06), applied to the diagnosis
run's identical computation. No 1322 deciding read depends on the
extra record. Full text in `p1322_entry_controls.json` and in the
plan's amendments list.

## The pose (as stated in the plan before solving)

At each point (its own banked context, β = 0.1363): fix sig0 at the
ladder **0, ±0.1, ±1, ±10, ±30, ±100, ±300, ±1000** (15 slices, ladder
order) and solve the remaining 10-unknown system with `fit_sliced` —
`fit_radius` mirrored operation for operation (fresh FD Jacobian at
dps 40, Broyden updates, same damping and stopping rules, max_iter
60, per-fit evaluation cap 160 cut by headroom), starting from the
point's R3 endpoint z with index 8 replaced by the slice value. S2 (a
second fresh-Jacobian fit from S1's endpoint) fires only if S1 misses
the deciding bars. A dps-50 deciding read at each slice's start z is
banked before fitting; any bar-meeting z gets the reporting block
(rows_full + jacobian_at at dps 50) and the FULL z (sliced sig0
included) is put to the registered regularity test verbatim. A slice
counts as a solve only if the bars are met AND the full z is regular.

## Results

### C r = 24.2124 (class C, β = 0.1363) — SOLVED, 6 regular slices

| sig0 | start score | best dev_rel | best max E | outcome |
|---|---|---|---|---|
| −1000 | inf | inf | 1.0 | not solved (rows overflow) |
| −300 | 1.35e+257 | 1.35e+257 | 1.0 | not solved |
| −100 | 2.58e+83 | 2.58e+83 | 1.0 | not solved |
| −30 | 4.07e+22 | 4.07e+22 | 1.0 | not solved |
| −10 | 1.73e+05 | 1.16e+05 | 1.0 | not solved |
| −1 | 2.08e-02 | 1.59e-03 | 1.7e-06 | not solved (S2) |
| −0.1 | 3.82e-03 | **2.96e-05** | 7.3e-09 | **SOLVED regular** (S1) |
| 0 | 3.82e-03 | **3.88e-07** | 2.7e-08 | **SOLVED regular** (S1) |
| +0.1 | 3.82e-03 | **1.67e-06** | 7.8e-08 | **SOLVED regular** (S1) |
| +1 | 3.82e-03 | **3.42e-07** | 1.4e-08 | **SOLVED regular** (S1) |
| +10 | 3.82e-03 | **1.19e-06** | 1.3e-10 | **SOLVED regular** (S1) |
| +30 | 3.82e-03 | **1.19e-06** | 2.0e-15 | **SOLVED regular** (S1) |
| +100 | 3.82e-03 | 1.19e-06 | 2.0e-15 | bars met, DEGENERATE (flat_big [8]) |
| +300 | 3.82e-03 | 1.19e-06 | 2.0e-15 | bars met, DEGENERATE (flat_big [8]) |
| +1000 | 3.82e-03 | 1.19e-06 | 0.0 | bars met, DEGENERATE (flat_big [8]) |

Headline solve (sig0 = 0): z = [0.00113, 0.00357, 0.00376, −0.00027,
0.00028, −0.48621, −0.19353, −17.69772, **0**, −0.00183, 0.00185];
dev_rel 3.879e-07, max E_over_sc 2.73e-08 (acceptance-level on both
bars); REGULAR (max|z| 17.70, no flat_big; cond 8.2e5). The −0.1 solve
is marginal (dev_rel 2.961e-05 against the 3e-5 bar) and is reported
as such; the point does not rest on it — five further slices solve
with two orders of margin.

### B r = 24.2094 (class B, β = 0.1363) — SOLVED, 5 regular slices

| sig0 | start score | best dev_rel | best max E | outcome |
|---|---|---|---|---|
| −1000 | inf | inf | 1.0 | not solved (rows overflow) |
| −300 | 3.76e+257 | 3.76e+257 | 1.0 | not solved |
| −100 | 7.19e+83 | 7.19e+83 | 1.0 | not solved |
| −30 | 1.14e+23 | 1.14e+23 | 1.0 | not solved |
| −10 | 4.83e+05 | 4.46e+05 | 1.0 | not solved (S2) |
| −1 | 1.26e-01 | 5.80e-03 | 2.2e-03 | not solved (S2) |
| −0.1 | 2.33e-02 | 1.23e-04 | 4.4e-08 | not solved (S2, 155 evals) |
| 0 | 1.92e-02 | **4.97e-07** | 5.9e-11 | **SOLVED regular** (S2) |
| +0.1 | 1.57e-02 | **1.08e-06** | 3.2e-08 | **SOLVED regular** (S2) |
| +1 | 2.64e-03 | **8.72e-07** | 7.7e-07 | **SOLVED regular** (S2) |
| +10 | 7.73e-04 | **1.57e-07** | 9.9e-11 | **SOLVED regular** (S1) |
| +30 | 7.73e-04 | **1.57e-07** | 2.3e-16 | **SOLVED regular** (S1) |
| +100 | 7.73e-04 | 1.57e-07 | 2.3e-16 | bars met, DEGENERATE (flat_big [8]) |
| +300 | 7.73e-04 | 1.57e-07 | 2.3e-16 | bars met, DEGENERATE (flat_big [8]) |
| +1000 | 7.73e-04 | 1.57e-07 | 0.0 | bars met, DEGENERATE (flat_big [8]) |

Headline solve (sig0 = +10): z = [0.00112, 0.00356, 0.00377, −0.00027,
0.00028, −0.47892, 0.77933, −27.57821, **10**, 0.15531, 0.13938];
dev_rel 1.569e-07, max E_over_sc 9.9e-11; REGULAR (max|z| 27.58, no
flat_big; cond 7.4e11 — high, noted; regularity is the registered
test's, and it passes). At B the S1 fits from the R3 start stall at
~8e-04 at sig0 ∈ {0, 0.1, 1} and the fresh-Jacobian S2 restart closes
each one — the 1312/1317 restart lesson, again.

## The branch, characterised

The floor course at both points has the same shape, and it answers
1317's open question completely:

1. **One branch, parametrised by sig0.** For sig0 ∈ [10, 1000] the
   other ten components of the bar-meeting z are *identical to
   float64* at both points, and dev_rel is constant along the branch
   (C: 1.1908715595e-06; B: 1.5689487466e-07). The rows do not depend
   on sig0 along it — column 8 is exactly flat and E_sigma
   self-normalises (its residual is exactly 0.0 at sig0 = 1000). The
   free chain's runaway was motion *along* this branch, not a
   departure from it: with no restoring force in the rows, the chain
   slid to |sig0| → ∞ and every stop on the way was already a
   bar-meeting solution.
2. **Regularity is the only thing the runaway violates.** The branch
   is regular for sig0 ∈ [−0.1, 30] at C and [0, 30] at B. At
   sig0 ≥ 100 the identical bar-meeting z is degenerate by the
   registered test verbatim — flat_big index 8 (|z₈| ≥ 1e2 with
   column norm 1e-27…1e-88 against a 1e-6 × max threshold), while
   max|z| ≤ 1e3 still holds. The degenerate endpoints of 1317 were
   the branch read past its regular window.
3. **The branch does not extend to negative sig0.** Below −0.1 the
   floor explodes super-exponentially (start scores ~1e5 → 1e22 →
   1e83 → 1e257 → overflow at −1000, both points; max E pinned at its
   1.0 normalisation while dev_rel diverges; the fits make no
   progress at all for sig0 ≤ −30). C's −0.1 slice still solves
   (marginally); B's misses at 1.23e-04 after both fits.
4. **sig0 = 0 solves at both points.** The σ sector's value component
   is not needed at these points at all.

## Bars

- **K1p: MET.** Both points solve with regular data at finite slices
  → pointwise realisation stands at 16/30, and the slice method is a
  standing instrument for runaway directions.
- **K2: NOT MET.** Both points solve; the runaway is not essential.

## Spend

{0 audits / 0 screens / **1,667 refined**} vs caps {40 / 120,000 /
3,000}: ECs 49 (EC-1231 11 + EC-1317 38) + I-1322-1 diagnosis 14 +
pose 1,604 (per point, context included: C 634, B 970).
No fit hit its evaluation cap, no slice was budget-cut, and every
charge passed through the cap guard on this phase's own spend file.

## What remains

Nothing in this phase. Programme-level: the tiled host's pointwise
realisation stands at 16/30 with regular data; the remaining 14 are
the 13 never-scoped points (charged as 1321) and B r = 24.235 (the
named remainder — non-regular best, cond ~5e12 — which needs its own
idea, not more restarts; the slice instrument now exists if its
obstruction turns out to be a runaway direction). A pointwise solution
is not a field, a construction, or a member; nothing here is
FTL-legal, and BREP and 982's member remain NOT FTL-legal.

Records: `p1322_plan.json`, `p1322_entry_controls.json`,
`p1322_slices.jsonl` (per slice, with full z's, traces and reporting
blocks), `p1322_points.jsonl`, `p1322_spend.jsonl`,
`p1322_verdict.json`, this memo. The ledger was not touched by this
phase.
