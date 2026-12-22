# Phase 1324 — Memo: the trust-region attack on the two fixed points

**Verdict: K2 FAIL.** both points stall under trust-region control at characterised floors -> the basin wall at these points is solver-independent across two globalisations (the restart map of 1312/1317/1321 and the trust-region method here), characterised; the points rest as basin facts needing a start in another basin, not another solver

## Entry controls (all pass before the pose; 93 refined)

- EC-STACK: versions identical to the banked record.
- EC-1231: replayed through the identical code path as 1321's EC-1231; every limb at diff 0.0; identified source again the phase1011 field record z.
- EC-1321 A|b=1.0|r=24.17925: match True (summary worst mixed ratio 1.073e-05; rows_full extra worst rel diff 0.000e+00; stage-1 record reproduced under the amended form).
- EC-1321 A|b=1.0|r=24.17975: match True (summary worst mixed ratio 3.194e-06; rows_full extra worst rel diff 0.000e+00; stage-1 record reproduced under the amended form).
- Jacobian cross-check A|b=1.0|r=24.17925: forward (h = 1e-18) vs central (h_c = 1e-12) worst abs entry diff 2.842e-14 (bar 1e-9) — pass True.
- Jacobian cross-check A|b=1.0|r=24.17975: forward (h = 1e-18) vs central (h_c = 1e-12) worst abs entry diff 2.842e-14 (bar 1e-9) — pass True.

## The pose

Levenberg-Marquardt trust region on f(z) = rows_host(ctx, z) (6 rows, 11 unknowns), all arithmetic in mpmath at dps 50. Merit Phi(z) = (1/2)||f(z)||_2^2. Score for banking and best selection is 1321's verbatim: max(dev_rel, max E_over_sc) from the dps-50 summary.

Starts: (a) the banked 1321 best; (b) displaced by the full linear step in the stage-1 least-reachable DEV direction (|delta_b| = 0.0989 at r = 24.17925, 0.0795 at r = 24.17975, from the banked values; the pose used the EC-1321 recomputation).

## Results

### A|b=1.0|r=24.17925

Banked 1321 best score: 1.211823e-04.
- Start a_banked_best: exit stalled_trials_exhausted; 1 Jacobians, 20 evals; accepted score course ['1.212e-04']; final score 1.211823e-04; degenerate hits 0.
- Start b_displaced: exit stalled_trials_exhausted; 1 Jacobians, 20 evals; accepted score course ['1.000e+00']; final score 1.000000e+00; degenerate hits 0.
- Final best (banked1321 best (R3)): score 1.211823e-04; deciding bars met False; regularity regular = True (max|z| 22.02, flat-big []); counts as solved False.
- Characterisation at the final best: DEV rank 3, unreachable DEV 0.000e+00; full rank 6, unreachable 0.000e+00; least-reachable DEV direction sigma 1.319e-03, component -1.305e-04.
- Point spend: 59 refined.

### A|b=1.0|r=24.17975

Banked 1321 best score: 1.230517e-04.
- Start a_banked_best: exit stalled_trials_exhausted; 1 Jacobians, 20 evals; accepted score course ['1.231e-04']; final score 1.230517e-04; degenerate hits 0.
- Start b_displaced: exit stalled_trials_exhausted; 1 Jacobians, 20 evals; accepted score course ['1.000e+00']; final score 1.000000e+00; degenerate hits 0.
- Final best (banked1321 best (R6)): score 1.230517e-04; deciding bars met False; regularity regular = True (max|z| 25.22, flat-big []); counts as solved False.
- Characterisation at the final best: DEV rank 3, unreachable DEV 0.000e+00; full rank 6, unreachable 0.000e+00; least-reachable DEV direction sigma 1.599e-03, component -1.271e-04.
- Point spend: 59 refined.

## Spend

Total {'audits': 0, 'screens': 0, 'refined': 270} vs caps {'audits': 40, 'refined': 2500, 'screens': 120000}.

## Incidents

- I-1324-1: The first run of the pose driver crashed at the characterisation step of point 1 (ModuleNotFoundError: phase1321/work missing from sys.path for the inline p1321_stage1 import) AFTER both of point 1's solves and its reporting block had completed but BEFORE the point record was banked. 59 refined of that first pass (context 6 + solves 40 + reporting 13) stay on the cumulative spend file; the driver was fixed (path added; records now bank before the characterisation step with a complete flag) and point 1 was re-posed on resume. The per-point spend recorded for point 1 measures the re-posed pass only; the phase total is the cumulative file's. The first pass's step histories were lost with the crash; its spend lines remain in p1324_spend.jsonl.
- I-1324-2: Plan-execution note: the characterisation span read at an unsolved point's final best is computed from the reporting block's fresh Jacobian at the same z (the same Jacobian the plan priced at 12 refined as a separate computation), so the 12-refined character-isation line of the charge table is not charged; the read itself is 1321's method verbatim and its content is unchanged.

## Scope

A kill-test at two points on a test host. A solve would be a pointwise solution, not a field, a construction, or a member; a stall is a statement about the two globalisations tried, not a proof that no solution exists at these points. Nothing here uses or seeks negative energy or any sector outside the live list. BREP and 982's member remain NOT FTL-legal at every outcome.
