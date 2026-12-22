# Phase 1323 — the sliced re-pose, third instance: C r = 24.1974

**Verdict: K1p POSITIVE.** The third σ-runaway point solves with regular
data at finite sig0 slices — six of them, sig0 ∈ [−0.1, 30], including
sig0 = 0 exactly. Pointwise realisation of the tiled host stands at
**25/30**, and the slice instrument's generality is confirmed on a third
instance. Total spend {0 audits / 0 screens / 936 refined} against caps
{40 / 120,000 / 2,000}.

## What was posed

Phase 1321's chain at C r = 24.1974 (class C, β = 0.1363) found a third
instance of 1317's σ-runaway: from R5 onward every restart met both
deciding bars but every endpoint was degenerate (sig0 → 1,571, flat_big
index 8; stage 1: full system rank 5/6 with σ₆ = 0 exactly, the null left
direction pure E_sigma with residual exactly 0.0, sig0 Jacobian column
norm 1.7e-36). Phase 1322 solved both of 1317's runaway points with
regular data at finite sig0 slices and banked the slice method as a
standing instrument. This phase applied that instrument, verbatim, to
the third instance.

## Entry controls (all pass, before any pose)

- **EC-STACK** — the lineage stack reproduces 1295's banked context
  exactly.
- **EC-1231** — the calibration phase's records reproduce through 1231's
  own code path (limbs a/b/c all diff 0.0).
- **EC-1321** — the point's banked chain record and stage-1 read
  reproduce through 1321's own code path: validation diff 0.0, deciding
  summary under the I-1317-2 mixed tolerance (worst ratio 9.91e-06),
  stage-1 record at diff 0.0 exactly. One limb failed as stated and was
  amended on the record (I-1323-1, below).
- **EC-1322** — the slice method's banked records at 1322's two points
  reproduce through 1322's own code path: the sig0 = 0 slice re-run
  end-to-end at each point reproduces its banked status
  (solved_regular), its solve z at diff 0.0 and its deciding summary at
  diff 0.0. 2/2.

EC spend: 163 refined (EC-1231 11, EC-1321 19, EC-1322 133), plus 7 for
the I-1323-1 diagnosis.

## The pose

1322's protocol verbatim, stated in `p1323_plan.json` before solving.
Start rule: each slice starts from the point's banked chain endpoint
with index 8 replaced by the slice's sig0 — for 1321's chain the last
non-degenerate chain state is the **R4 endpoint** (sig0 = 3.748, score
5.24e-04; R5 onward degenerate), the analogue of 1322's R3-endpoint rule,
stated on the plan's face. The ladder is 1322's verbatim: sig0 ∈ {0,
±0.1, ±1, ±10, ±30, ±100, ±300, ±1000}. At each slice the remaining
10-unknown system is solved with fresh Jacobians (S1, then S2 on a
miss), deciding reads at dps 50 under 1231's bars (dev_rel ≤ 3e-5 AND
max E_over_sc ≤ 1e-3), and the full z is put to the registered
regularity test verbatim. A slice counts as a solve only if its full z
is regular. Pose spend: 766 refined.

## Result at C r = 24.1974 — SOLVED, at six regular slices

All six solves came via S1 (no S2 needed at any solved slice):

| sig0 | dev_rel | max E_over_sc | max\|z\| | cond | acceptance |
|---|---|---|---|---|---|
| −0.1 | 2.82e-05 | 1.33e-08 | 8.88 | 2.0e6 | no (marginal) |
| 0 | 1.90e-06 | 7.54e-12 | 8.96 | 2.4e6 | yes |
| +0.1 | 3.20e-07 | 2.47e-12 | 9.04 | 2.4e6 | yes |
| +1 | 4.66e-07 | 2.08e-11 | 9.16 | 2.0e6 | yes |
| +10 | 9.80e-07 | 8.26e-11 | 10.2 | 1.7e12 | yes |
| +30 | 9.80e-07 | 6.91e-14 | 30.0 | — | yes |

Headline (sig0 = 0): z = [0.003774, −0.002725, 0.028779, 2.08e-05,
−2.16e-05, −0.493134, 0.054499, −8.963217, **0.0**, −0.003509, 0.003628],
dev_rel 1.90e-06, max E_over_sc 7.5e-12, REGULAR (no flat_big index;
sig0 column norm 7.8e-04, against 1.7e-36 on the runaway chain),
acceptance met on both bars. The −0.1 solve is marginal against the
deciding bar (2.82e-05 vs 3e-5), the same edge character as 1322's C
point. The solved-slice set {−0.1, 0, 0.1, 1, 10, 30} is exactly 1322's
C-point set.

## Branch characterisation (banked either way, as registered)

- **One branch.** The bar-meeting slices lie on a single branch
  parametrised by sig0: for sig0 ∈ [30, 1000] the other ten components
  of the reported z are identical to float64 and dev_rel is constant at
  9.798011601569962e-07 — the host rows do not depend on sig0 along the
  branch (sig0 = 10 lands within 4.5e-10 of the same branch). This is
  the same branch structure 1322 found at both of its points.
- **Regular window** sig0 ∈ [−0.1, 30] (6 slices). At sig0 = +100, +300,
  +1000 the branch still meets both bars with the identical z but is
  degenerate (flat_big index 8; sig0 column norms 1.1e-88, 8.7e-36,
  1.3e-36) — banked as bars_met_degenerate, never counted.
- **Negative side explodes.** No bar-meeting slice for sig0 ≤ −1: −1
  misses at 1.38e-03 after S2, and the best scores explode
  super-exponentially (1.1e+05 at −10, 3.7e+22 at −30, 2.4e+83 at −100,
  1.2e+257 at −300, inf at −1000 — rows overflow), as at 1322's points.

## Verdict against the registered bars

- **K1p: MET.** The point solves with regular data at finite slices →
  pointwise realisation of the tiled host stands at 25/30 and the slice
  instrument's generality is confirmed on a third instance. All three
  known σ-runaway points (1317's two, 1321's one) now solve at finite
  slices under the same instrument, all at sig0 = 0.
- **K2: NOT MET.** The point solves at finite slices; this instance's
  runaway is not essential.

Remaining unsolved at this landing: A 24.17925 and A 24.17975 (under
Phase 1324's trust-region charge) and B 24.235 (named remainder).

## Incidents

- **I-1323-1 (entry-control amendment).** EC-1321's rows_full-extra limb
  failed as stated (worst rel diff 6.72e+03) before any pose. The
  pre-registered diagnosis (charged, 7 refined) confirmed the
  I-1317-2 / I-1322-1 dust mechanism: all 3 rel-failing entries of 18
  are full_dev_rel dust entries (banked 1.2e-23…7.4e-22, abs diffs
  ≤ 6.1e-19), and the whole extra passes under the mixed tolerance
  (worst ratio 6.06e-07). The limb was amended on the record to the
  mixed tolerance, exactly as 1317 amended the summary limb and 1322
  the extra limb for the same mechanism (1321's reporting block
  evaluated rows_full at the fit's full-precision mpf z; only the
  float64 rounding was banked, and at this runaway z the dust entries
  are hypersensitive to it). No 1323 deciding read depends on the extra
  record.

## Scope

A kill-test at one point on a test host. A sliced solve is a pointwise
solution, not a field, a construction, or a member. Nothing here uses or
seeks negative energy or any sector outside the live list (Dirac,
scalar, massive Proca, f(R)). BREP and 982's member remain NOT FTL-legal
at every outcome.
