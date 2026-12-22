# Phase 1318 — The disc under the strengthened protocol: memo

**Verdict: K2.** The disc's six hardest written points fail again under
1312's strengthened solver protocol — all five registered starts at
every point, the budget rule never binding — and the conditional
stage-1 span/rank read, banked on all six points, names the
obstruction at component level: **there is no span obstruction.**
At every point the DEV Jacobian has rank 3/3 and the full Jacobian
rank 6/6 (at tolerances 1e-10 and 1e-8 alike), the unreachable
residual component is exactly 0.0, and removing any single sector
leaves the DEV span complete. Per the registered interpretation
rule, the obstruction is the nonlinear/global shape of the reachable
set — a basin fact, not a span fact — quantified below by the
least-reachable directions. 1313's K2 is therefore NOT superseded:
the disc line's repricing (its written configurations are audit
objects, not field objects) stands, now on the strengthened record.

## Entry controls (all passed before the pose; 131 refined)

- **EC-STACK**: interpreter/library versions equal 1295's banked
  record.
- **EC-1312**: 1312's protocol artefacts read back from
  `p1312_plan.json` and matched against this phase's plan: the
  start order (R1, R2, X3, S, X10), the budget-rule constants
  (stage-0 ceiling 7300 = 8000 − 700 reserve, START_MIN 38,
  reporting 13, max_iter = min(60, (avail − 14) // 12), run only
  if max_iter ≥ 2), caps, deciding bars (3e-5 / 1e-3) and
  acceptance bars (3e-6 / 1e-4), stop-on-solve.
- **EC-1231**: 1231's system reproduced on its banked control
  points at diff 0.0 — EC-MP-3's rows and summary at r = 2.55 with
  the identified z source (phase1011 partial field record z; the
  stage-1 engine z and post-3b field-record z run as near-miss /
  negative controls and do NOT match), EC-MP-2's T_req vs
  `that_mp987` at diff 0.0, and the general-point generalisation
  (frame tensors, `rows_host`, `rows_full` vs `rows_mp`) at
  diff 0.0.
- **EC-1313**: 1313's six banked best data sets reproduced through
  1313's own code path (`disc_context` + `rows_host` / `rows_full`
  / `jacobian_at` at the banked float64 best z). The stored-record
  limbs — context transcription validation, `rows_full` extra, FD
  Jacobian — reproduce at diff 0.0 at 6/6 points. The deciding
  summary reproduces exactly at 1/6 (census_k4) and to a worst
  relative diff of 5.485e-12 at the rest: incident I-1318-1 (the
  I-1312-1 stored-record amendment, registered in the plan in
  advance; see Incidents).

## The pose (stated in p1318_plan.json before solving)

1313's six points exactly as posed there, under 1312's stage-0
protocol verbatim: fixed start order R1 (fresh-Jacobian restart
from 1313's banked stalled z), R2 (second fresh-Jacobian restart),
X3 (χ ×3), S (written-σ start, UNCONDITIONAL — 1313's ≥10×-progress
gate dropped), X10 (χ ×10, opportunistic); 1313's contexts; 1231's
system; deciding bars dev_rel ≤ 3e-5 AND max E_over_sc ≤ 1e-3 at
dps 50; regularity verbatim; degenerate endpoints never count;
stop-on-solve with the reporting block run immediately.

## Stage 0 result: 0/6 solved

All five starts ran at all six points with max_iter 60 — the fair
shares under the 7300 ceiling were ample (stage 0 spent 2,075
refined in total), so no start was budget-skipped, and every fit
exited on `fit_radius`'s own stall condition (three consecutive
non-improving iterations), none still descending at its cut. The
floors below are stall floors of the full strengthened chain, not
budget floors.

| point | 1313 dev_rel | 1318 best dev_rel (start) | × bar | max EOM | impr. | regular |
|---|---|---|---|---|---|---|
| side_k1 | 8.48e-01 | 9.49e-02 (R1) | 3,164× | 6.5e-03 | 8.9× | yes |
| side_k16 | 6.52e-02 | 6.52e-02 (R1) | 2,174× | 1.3e-02 | 1.00× | yes |
| rim_k4 | 1.29e+00 | 7.54e-01 (R2) | 25,131× | 1.0e+00 | 1.7× | no (max\|z\| 1983) |
| face_k1 | 1.27e-01 | 4.65e-02 (X3) | 1,549× | 2.4e-02 | 2.7× | no (flat-big χ₇) |
| chain_k1 | 7.56e-01 | 2.16e-01 (X10) | 7,206× | 2.4e-02 | 3.5× | no (flat-big χ₇) |
| census_k4 | 1.36e+00 | 1.27e-01 (R2) | 4,238× | 1.0e+00 | 10.7× | no (max\|z\| 5202) |

- The strengthened protocol improves dev_rel at 5/6 points
  (×1.7–×10.7) and at side_k16 the restart chain lands exactly on
  1313's stalled value (×1.00 — R1 converges to the identical
  floor in 3 iterations). Nothing comes within ×1,500 of the DEV
  bar. The unconditional S start never won a point (as in 1312,
  where S won 1/30); unlike 1312, the χ-heavy starts won two
  points here (X3 at face_k1, X10 at chain_k1) — the disc's
  stalled data is χ-hungry in a way the host's was not — but
  still stalled orders above the bar.
- Binding clause: DEV at side_k1, side_k16, face_k1, chain_k1;
  DEV and the EOM rows fail together at the two rim points
  (rim_k4 max EOM 0.999, census_k4 1.000 — the E_φ row saturated).
- Regularity (incident I-1318-2): the two side-band bests are
  regular; the other four bests are non-regular (two by
  max|z| > 1e3, two by a flat-big χ index). No point solved, so
  no count turns on this; best-z selection is by the registered
  score, and stage 1 was read at those best z's as registered.
- Sector loads at the best z's: χ again carries the dominant
  load at most points (iu max 9.5–135 against λ 11.7–187); ψ
  contributes ~nothing except at rim_k4 (5.8); the unmatched
  full-tensor components (T_33, T_02) carry residuals up to
  0.73 (census_k4 T_02) — the mismatch is not confined to the
  unobserved directions, as in 1313.

## Stage 1 (fired on the 0/6 condition; 108 refined)

Fresh FD Jacobians at dps 50 at each point's stage-0 best z;
SVD span/rank analysis per the registered method.

- **No out-of-span component anywhere.** rank(J_DEV) = 3/3 and
  rank(J) = 6/6 at all six points, at tol 1e-10 and 1e-8;
  |P⊥ f| = 0.0 exactly, for the DEV rows and the full system.
- **No sector is load-bearing for the DEV span.** Leave-one-out
  keeps rank 3 with unreachable 0.0 for every sector at every
  point. Individually: φ, χ and σ each span rank 3 of DEV (σ
  only rank 2 at face_k1); ψ alone spans rank 1 — and is not
  needed.
- **The least-reachable directions (the quantified obstruction).**
  On the DEV rows, σ_min(J_DEV) and the weakest direction:
  side_k1 2.43e-02 (T_11/T_22 mix 0.71/0.70, component −5.7e-02);
  side_k16 6.61e-03 (pure T_11, component +8.7e-03);
  rim_k4 8.32e-02 (T_22-led, component −1.8e-01);
  face_k1 2.18e-02 (T_11-led, component +5.6e-02);
  chain_k1 3.58e-02 (T_22-led, component −1.1e-01);
  census_k4 5.32e-01 (T_11-led, component −7.6e-02).
  The linear steps these imply are modest (component/σ_min
  ≈ 0.14–2.9) — the linearised correction exists at every
  point; the true rows do not follow it. That is the basin
  statement in numbers.
- **On the full system**, the weakest direction at five points
  is DEV-led with σ_min 1.4e-02–7.7e-03 — but at the two rim
  points it is the **E_φ row itself**: rim_k4 σ_min 4.65e-04,
  loadings 0.994 on E_φ, residual component −0.867 (a linear
  step of ~1,900 would be needed); census_k4 σ_min 4.40e-06,
  loadings 1.000 on E_φ, component −1.000 (step ~2.3e5). At
  the rim addresses the φ equation-of-motion row is, in
  practice, the least-reachable row of the system — formally
  in-span, effectively at the span's edge.

## The distinguishing question, answered for the disc

1313 could not separate "no solution exists" from "the older
solver stalls first." 1318 separates what it can: the
strengthened solver is exonerated (it improved or exactly
reproduced every floor, with the full chain run and no budget
bound), and a local span obstruction is excluded at component
level (stage 1). What remains open is only the global question —
a solution in a basin the registered chain does not reach is
not excluded by anything here, and nothing here claims it is.
The disc shares the tiled host's disease in kind, one level
deeper in diagnosis: on the host, the stall was partly the
solver (1312 solved 1/30); on the disc, the stall survives the
strengthened solver and the span is provably complete — the
reachable set's shape is the obstruction at these six points.

## Spend

2,314 refined of the 8,000 cap (ECs 131: EC-1231 11, EC-1313
120, EC-STACK/EC-1312 0; stage 0 2,075; stage 1 108 — inside
the 700 reserve); 0 audits of 40; 0 screens of 120,000.
Stage-0 cumulative (ECs + stage 0) 2,206, well under the 7,300
ceiling. One append-only spend file, `p1318_spend.jsonl`, this
phase's own, guard read inside the loop on every charge path.

## Incidents

1. **I-1318-1** — EC-1313's deciding-summary limb failed
   diff 0.0 at 5/6 points, exactly the I-1312-1 mechanism:
   1313's deciding read evaluated the fit's full-precision mpf
   z, of which only the float64 rounding was banked. The
   stored-record limbs reproduce at diff 0.0 at 6/6 and the
   summary to a worst relative diff of 5.485e-12 (≥6 orders
   below the bars); the control was applied in the amended
   stored-record form registered in this phase's plan in
   advance and passed 6/6. No 1318 deciding read depends on
   reproducing 1313's summ50.
2. **I-1318-2** — four of six stage-0 best data sets are
   non-regular under the registered test (named above). No
   point solved, so no count depends on it; recorded because
   stage 1 was read at those z's, as registered.

## Scope (binding)

A solver-protocol re-pose at six sampled points on a test host.
Pointwise solutions are not a field, a construction, or a
member; the stage-1 read is a statement about this sector
system's local span and the registered chain's reached basins
at these points. Nothing here uses or seeks negative energy
or any sector outside the live list. BREP and 982's member
remain NOT FTL-legal at every outcome.

## What remains

- Nothing in this phase: the pose is complete (6/6 points
  banked), stage 1 is banked (6/6), the verdict is drawn
  against the registered bars.
- The K1p successor (a fuller disc pose) is NOT priced — the
  K2 branch governs. 1313's repricing stands on the
  strengthened record; reopening the disc's realisation
  question needs a mechanism that changes the reachable set's
  global shape (a new sector or a new solver class), not
  another restart chain on this record.
- Records: `p1318_plan.json`, `p1318_entry_controls.json`,
  `p1318_points.jsonl`, `p1318_stage1.jsonl`,
  `p1318_spend.jsonl`, `p1318_verdict.json`, this memo. The
  ledger is not appended by this phase.
