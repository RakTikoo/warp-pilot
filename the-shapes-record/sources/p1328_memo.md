# Phase 1328 — Memo

**Verdict: K1p POSITIVE**

Both targets solve with regular data at their own radii via the continuation, each on the first step (R1) from the previous radius's solved data: A r = 24.17925 from 1317's solved donor at 24.17875 (dev_rel 1.379e-06, max E_over_sc 1.355e-06, REGULAR, acceptance met) and A r = 24.17975 from 24.17925's new solution (dev_rel 1.684e-06, max E_over_sc 1.620e-06, REGULAR, acceptance met). Each fit converged in 13 evaluations — one Gauss-Newton step from the seed: the solution branch passes smoothly through both radii, and the 1321/1324 fixed points were artefacts of starting from the points' own stalled data, not basin walls in the radius direction. Pointwise realisation of the tiled host stands at 27/30; radius-continuation is a standing start instrument.

## The path taken

- **A|b=1.0|r=24.17925** (banked floor before: dev_rel 1.2118e-04, score 1.2118e-04, R3): walk outcome **solved**.
  - seeded from 1317 solved donor A|b=1.0|r=24.178749999999997: R1, 13 evals, score 1.3790e-06, bars True, counts as solved True.
  - solution: dev_rel 1.3790e-06, max E_over_sc 1.3552e-06, REGULAR (max|z| 22.03), acceptance True, Jacobian cond 4.026e+05.
- **A|b=1.0|r=24.17975** (banked floor before: dev_rel 1.2305e-04, score 1.2305e-04, R6): walk outcome **solved**.
  - seeded from solved target A|b=1.0|r=24.17925 (this phase): R1, 13 evals, score 1.6837e-06, bars True, counts as solved True.
  - solution: dev_rel 1.6837e-06, max E_over_sc 1.6196e-06, REGULAR (max|z| 22.07), acceptance True, Jacobian cond 4.415e+05.

## Entry controls

EC-STACK exact; EC-1231 at diff 0.0 on every limb; EC-1324 2/2 in the stored-record form (characterisation reproduced at worst mixed ratio 0.0). EC-1317 3/3 in the I-1317-2 amended form as amended by incident I-1328-1: the extra limb as stated (diff 0.0) failed at all three donors; the charged diagnosis showed the I-1312-1 mechanism (every differing entry a full_dev_rel DEV entry, abs diff <= 4.7e-17; O(1) entries exact), and the limb was amended to the mixed tolerance (worst diagnosed mixed ratio 4.66e-05). No deciding read affected.

## Spend

{0 audits / 0 screens / 157 refined} vs caps {40 / 120,000 / 4,000}. ECs 70 + diagnosis 21 + pose 66 = 157 refined.

## What remains

Pointwise realisation of the tiled host stands at 27/30. The two A fixed points rest SOLVED; their 1321/1324 floors are superseded by this phase's banked solutions. The one remaining point of the 30 is B r = 24.235 (needs its own idea; its character is not a runaway, and it has no solved neighbour within step reach on this ladder). Radius-continuation is now a standing start instrument for basin fixed points with a solved neighbour within step reach.

