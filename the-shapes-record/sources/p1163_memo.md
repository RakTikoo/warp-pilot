# Phase 1163 memo — THE JOINT-SOLVER KILL-TEST

**VERDICT: K2 FAIL (GRID footprint strength; acceptance
f64+mp).** A Jacobian/LP trust-region solver (1159 Arm C lineage,
log-im score acceptance, interiors/offsets/intermediate betas and
the footprint guard in-objective) on 1162's exact test block
(centre 24.2066185899 @ beta 1.025, 27 states, 11 pert keys in
Arm E global bounds, width in [0.0015, 0.003]) accepted **zero
steps** from either start (1162 incumbent 16/27 bad; Arm E seed
24/27 bad) at any trust in [0.0078125, 0.5]. Best state found:
16/27 bad, score -44891.44471028184 (a Jacobian finite-difference
point at the incumbent, marginally above the incumbent's
-44891.51293093381; no bad-state improvement over DE/Powell).
Footprint guard held throughout (final footprint 0/300 at GRID
strength; flank watch clean f64+mp, mp margin
+2.2366671446669317e-05 vs banked +2.2366671446605732e-05).
Evals-to-clean unmeasured — clean was never approached. The
single-pert form's closure extends to joint solving in this box.
Spend {4 audits / 11,350 screens / 728 refined} vs caps
{30 / 60,000 / 3,000}; no guard softened; no pickle. The flight
does not bank; no carry is quoted beyond GRID footprint
strength.

## Entry controls

EC-SEED and EC-INCUMBENT PASS at diff 0.0 on both routes (1162's
`eval_candidate` imported unmodified, and this phase's
`eval_full`): seed -68157.23632288516, 24/27 bad (worst finite
min_mm_ec -712.2643982176374, 12 non-finite states, centre
clean); incumbent -44891.51293093381, 16/27 bad (worst finite
-3202.8108548885157, 2 non-finite states, centre clean). Depth
statistics finite throughout (I-1162-2 honoured).

## Solver trajectory (bad states vs evaluations)

Three solver runs were needed to reach the registered form (see
Incidents); all are banked. Run 1 (Arm C slack cost verbatim):
126 evaluations, both starts stall, best 16/27. Run 2
(A-1163-2): 64 evaluations, both starts stall round 0, best
16/27. Run 3 (A-1163-3, the registered equilibrated form):
64 evaluations — start A base 16/27 then 31 Jacobian/trial
evaluations all >= 16/27 (trials 17–23/27), start B base 24/27,
trials 27/27 at every trust. Trajectory minimum n_bad is 16/27
in every run; no evaluation in any run beat the incumbent's
bad-state count. Diagnostics (92 evaluations, charged) then
established why.

## Anatomy — the LP works; the feasible set is not reachable this way

- The linearisation is valid and the LP does what it is asked:
  at the incumbent, equilibrated row violation (1,945 rows:
  D3/im/mm_ec families) is 284.31 units; the LP step at trust
  0.0078125 predicts 282.23 and the true read at the full step
  is 283.56 — predicted and actual agree in direction and
  rough size, and violation falls monotonically along the step
  (284.29 / 284.09 / 283.56 at fractions 0.01/0.1/1.0).
- But the gain is marginal and score-negative: a full trust
  step buys 0.26% violation reduction while bad directions rise
  416 -> 442 and the score falls -44891.51 -> -47641.04 (17/27
  states bad). Even infinitesimally along the LP direction the
  score falls (-44891.520 at fraction 0.01): equilibrated
  violation and the deciding score are locally opposed here —
  the violation is spread over ~1,945 conflicting rows against
  12 variables, and reducing its equilibrated sum trades
  against the bad-direction count the score (and the bars)
  actually count. At trust >= 0.015625 the centre itself breaks
  (centre_bad 3/3), so the footprint guard bars the larger
  steps that predict meaningful violation gains (slack 259.3 at
  trust 0.5 vs base 284.3).
- Priced creep: accepting on violation instead of score would
  gain ~0.75–2 equilibrated units per round at guard-safe
  trust against 284 to clear — of order 150–400 rounds
  (31 evaluations each: 24 Jacobian + trials) per centre-knot
  block, i.e. ~5k–12k evaluations (~135k–340k screens) per
  block if linear gains held, with no measured reason to expect
  bad-state count to follow violation down (locally it moves
  the other way). That is not a campaign; it is the measured
  rate at which this form fails.
- This is the same wall 1162 measured from the other side:
  centre jet demand (ds2 ~ 4330) forces interior-breaking flank
  jets; five keys bound-active. Joint solving does not relax
  it — the gradients of centre, offset and interior rows
  conflict within the box, and no step direction in the box
  improves all of them together.

## Final evaluation of the best state

Morph route: objective states 16/27 bad (prescribed/morph
agreement exact); footprint **0/300** bad at GRID strength
(guard held); offsets near centre 44/48 bad; interiors 16/27
bad at mp; flank watch clean f64 0/12 and mp
(+2.2366671446669317e-05). K1 fails (no clean pert); K1p fails
(16/27 > 8/27 despite footprint held); K2 stall definition met
(>= 14/27).

## Next form (per entry 2264's K2 clause)

The single-pert-per-centre form is now closed under DE, Powell,
and Jacobian/LP joint solving in this box. Named next forms, in
order of the evidence: (1) **a different write form per centre**
— spanning/multi-write (the member-side cure of entry 2254),
kill-tested on this same test block: e.g. two writes per centre
(offset pair or centre+flank pair) with interiors in-objective,
which adds the degrees of freedom the conflicting gradients
need; (2) **widened pert bounds priced explicitly as a form
change** — five keys are bound-active at the incumbent, but the
LP anatomy (conflicting rows, not just active bounds) argues
bounds alone will not cure interiors; price it only alongside
(1) or as its control. In either case the far centres
{24.2156185899, 24.2406185899, 24.250973929, flank} join the
centre set per entry 2263 stage 0, acceptance reach-checked.
No campaign is priced here because the kill-test failed; the
next kill-test inherits this test block verbatim so its
comparison against 16/27 is exact.

## Incidents

- I-1163-1 (LP normalisation, two amendments): Arm C's slack
  cost c_i = s_i weights rows by gradient norm; on this block
  D3 row norms span orders of magnitude (s_d3 = 4.09e12,
  max|D3|/median ~ 6.5e4) and the slack objective exploded as
  trust shrank (1.89e5 -> 4.71e11) — run 1 decided nothing
  (A-1163-2). A-1163-2's implementation then kept the -1/s_i
  slack coefficient, leaving t_i family-scaled (D3 violation
  sum 1.62e6 vs mm_ec 655; objective 99.96% D3 tail) — run 2
  also decided nothing (A-1163-3 corrected the implementation
  to the registered equilibrated form). Both runs' records and
  spend stand (`p1163_search_v1.json`, `p1163_search_v2.json`);
  the amendments were filed before each re-spend and no further
  normalisation change was made after A-1163-3. Lesson: LP
  slack algebra must be unit-checked against measured row
  scales at registration when transplanting between blocks.
- I-1163-2: run 1's second stall round was bit-identical to the
  first (unchanged point, deterministic solver); stall rule
  amended to one round (A-1163-2).
- Inherited p752 RuntimeWarning throughout; no deciding read
  affected (EC diff-0.0 evidence).

Ledger not touched.
