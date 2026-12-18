# Phase 1000 — The Global Realisation, Completion

**Verdict: G3 — INCOMPLETE.** The re-price gate fails. At the
validated instrument's measured rates, the full completion prices
at **9,585,423 screens against the 1,500,000 cap** (6.4×). Per the
charge (ledger entry 2059) and the registration, the phase banks
the assembly, its validation, the calibration and the re-priced
remainder, and stops at the gate. No ledger append is made.

**No obstruction was found (this is not a G2).** Every one of the
189 fresh radii probed in calibration was realised at the fit
acceptance (994's record_ok: DEV ≤ 3e-6 relative, all EOM rows
≤ 1e-4 at solution scales) — including the steep dust entry, the
doorway interior and the cf band. The realisation is not refused
by the equations anywhere it was tested; it is refused by the
price of testing it everywhere.

## What was built and validated (stage 0 + A)

The batched/vectorised assembly 994 identified was built first
(`work/p1000_batch.py`, `work/p1000_solver.py`), with the in-run
cap guard and the append-only spend file
(`results/p1000_spend.jsonl`) implemented before any stage work.

Entry controls (registration SS4): three of 994's banked knots —
prefix 1.5009739290, doorway 4.2906185899, R_NUC 24.2156185899 —
reproduced through 994's own stage-2 code path at **diff 0.0** on
dev_rel, E_over_sc and the CONS read.

Validation of the batched instrument against the 93 banked knots:

- batched full evaluation vs 994's scalar make_eval, all 93
  knots: max diagonal diff **8.88e-16**; E residuals and scales
  diff **0.0**;
- batched profiles (stage-2) instrument vs the banked
  p994_stage2.json deciding reads: dev_rel and E diffs **0.0**
  at all 93 knots;
- batched CONS reads vs banked at 6 spot radii (including the
  CONS-bad doorway 0.6647350799601104 and R_NUC
  0.8024074001884759): diff **0.0**.

The assembly's validated speedup is in **wall time per
evaluation**: the scalar instrument's analytic derivatives cost
27.3 ms per point and its Einstein evaluation 21.0 ms per point
(994's full residual eval: 35.57 ms); the batched assembly
evaluates 200 points in 31.2 ms (derivatives) and 12.8 ms
(Einstein) — roughly **175× and 330× per point**. What this does
**not** do is reduce the number of point evaluations a solve
needs: the caps are denominated in evaluations (screens), and
in the steep spans the solves are iteration-bound and
fallback-bound, not evaluation-bound. That distinction is the
whole story of this gate (see the anatomy below).

## The production solver (as amended, on the record)

The solver that was calibrated is 994 v5's reduced algebra
verbatim (exact phi/psi eliminations, sc_fix normalisations,
REG_C = 1e-4, record_ok acceptance) in batched form, with two
amendments registered before production use and recorded in
`work/p1000_registration.md` (SS5) and in the calibration
file's incident list:

1. **Continuation replaces lockstep + interpolant starts.** The
   originally registered warm start (the sparse 93-knot
   interpolant's jets) is invalid mid-gap — measured start
   dev_rel ~ 4e8 at a doorway gap radius; the interpolant is
   only trustworthy at its knots, which is all 994 ever asked
   of it. The production form is 994's own continuation
   discipline: ascending radii, each warm-started by linear
   extrapolation from the two nearest solved radii below, the
   batched assembly applied over each radius's FD stencil.
2. **994's polish remedy in-solver.** Later LM rounds
   re-normalise the sigma (box) row by the pure solution scale.
   sc_fix_of's +2 unit floor underweights E_sigma by orders of
   magnitude wherever the solution's own sigma scale is small
   (994's dust-radius root cause); it was measured again here
   at a doorway radius (E_sigma/scale stuck at 0.29 under the
   floored scale, solved at once under the pure scale). The
   fallback chain for radii failing record_ok is 994's order:
   polish → tiered → polish.

An LM budget cap (max_iter 40→28, rounds 3→2) was set after
the first 24 calibration radii showed a clean separation:
every LM-only success cost ≤ 2,904 screens and every radius
that burned the full ~6,580 budget needed the fallback anyway.
The 24 banked gap_dust rates therefore overstate the production
solver's cost in that class — conservative for the gate.

## Calibration (stage B): 189 fresh radii, all realised

A stratified probe (six classes over the fresh radii) was
solved with the production solver in one global ascending
continuation sequence; every record was independently
re-verified on a fresh cache (0 mismatches). All 189 records
pass record_ok and are banked in
`results/p1000_calibration.json` and merged with 994's 93 in
`results/p1000_field_record_partial.json` (282 stage-1 records;
273 of the 1,627 ext radii now carry a stage-1 record — the
remaining 9 banked knots are 994's off-lattice registered
radii). Measured rates (screens per radius, LM + fallbacks):

| class | n | per radius | fallback share |
|---|---|---|---|
| gap_dust (r ≲ 3.3) | 32 | 6,200 | 31% |
| doorway (4.20–4.75) | 29 | 5,294 | 59% |
| gap_mid (5.5–12.4) | 32 | 323 | 0% |
| band_cf (12.40–17.80) | 32 | 8,610 | 70% |
| anchor (23.80–24.70) | 32 | 1,587 | 32% |
| gap_outer (r ≥ 25) | 32 | 4,258 | 39% |

Anatomy of the hard spans: in smooth spans the batched LM
converges outright for a few hundred screens (gap_mid: 323).
In the steep spans (dust entry, doorway, cf band, outer span)
it typically exhausts its capped budget (~3,100) without
reaching acceptance and hands over to 994's scalar tiers —
polish, tiered, polish — which succeed but at scalar
evaluation counts. A distinct hard sub-population is the
near-vacuum sigma-scale collapse (994's dust-radius
phenomenon, found here in the doorway interior 4.3156–4.4656
and at the doorway exit): DEV sits at ~1e-9 while
E_sigma/scale freezes at ~0.545; 994's solve_polish clears
each such radius for ~1.0–2.7k screens (measured: E_sigma →
6.8e-11 at 4.3156185899). Two cf-band radii and two
doorway-exit radii needed the full chain at 19–39k screens
each; they set the tail of the distribution, not its centre.

## The re-price and the gate

Fit projection over the 1,543 fresh ext radii (region rates as
registered; the three unprobed span groups — 3.3–4.2, 4.9–5.5,
17.8–23.8, 450 radii — priced at the maximum class rate,
8,610, as the registration's conservatism requires):

| region | radii | projection |
|---|---|---|
| band_cf | 318 | 2,737,980 |
| unclassed @ max | 450 | 3,874,500 |
| gap_outer | 197 | 838,875 |
| gap_dust | 75 | 464,972 |
| doorway | 38 | 201,177 |
| gap_mid | 414 | 133,567 |
| anchor | 51 | 80,950 |
| **fit subtotal** | **1,543** | **8,332,021** |
| stage-2 deciding reads (1,627 × 50) | | 81,350 |
| Picard allowance | | 250,000 |
| realised-audit screens | | 16,000 |
| spent to date | | 906,052 |
| **TOTAL** | | **9,585,423** |
| **cap** | | **1,500,000** |

The failure is robust to the conservative choices: the
classified spans alone (no unclassed term) price the fit at
4,457,521 — with fixed terms and sunk spend, 5,710,923, still
3.8× the cap. The refined projection (11,000 vs the 30,000
cap) and the audit cap (0 of 250 used) are not binding. The
result is consistent with, and refines, 994's own
old-instrument estimate (4.0M–7.7M screens for completion):
the batched assembly did not beat that range in evaluation
count, because the range was never evaluation-bound in the
spans that dominate it.

Final spend: **906,052 / 1,500,000 screens, 0 / 250 audits,
0 / 30,000 refined** — inside all caps; the gate, not the
guard, stops the phase.

## Incidents (on the face)

1. Calibration run 1 (lockstep solver, interpolant starts)
   was aborted after the start-invalidity measurement above;
   the solver was replaced before any deciding use.
2. Calibration run 2 (continuation form, single-pass driver)
   was SIGTERM-killed at ~45 min with **no banked output**;
   its unmirrored screens were discarded and are not counted.
   The driver was rewritten resumable (banking every radius:
   record, cost, spend mirror) and the calibration completed
   in chunks under repeated further SIGTERMs (at ~28 min and
   ~4 min) without further loss.
3. The LM budget cap and the polish-in-chain amendments
   (above) were made mid-calibration, in the conservative
   direction for the gate, and are recorded in the
   calibration file.
4. Solver-development smoke tests (9-radius probes, ~68k
   screens) are charged to the spend file as a disclosed
   reconstruction (`stageB-development` line), as are stage
   0's scalar reference reads (1,554).
5. Correction: the re-price terms label `fit_remaining_1534`
   in `p1000_calibration.json` is a hardcoded misnomer — the
   fresh set is 1,543 radii (1,627 ext radii minus 84
   on-lattice banked knots; 994's other 9 knots are
   off-lattice). The sum itself is over the true set.

## What a successor needs

Banked and reusable: the validated batched assembly and
solver (`work/p1000_batch.py`, `work/p1000_solver.py`), the
registration with its amendments, 282 stage-1 records (189 of
them new, at radii a successor would otherwise have to
re-solve), and the measured rate table. The remaining work,
re-priced: the fit over the 1,543 fresh radii (~8.33M screens
at these rates), stage-2 reads, the Picard CONS clause, the
mp dust fit (refined projection 11,000 — affordable) and the
realised audit. To land inside a 1.5M-class cap, a successor
must cut **evaluations per solve in the steep spans** — the
lever is solver strength there (994's scalar tiers are
59–70% of the doorway/band_cf cost), not evaluation speed:
the batched assembly already made evaluations ~two orders of
magnitude cheaper in wall time without moving the screen
count. A registration that prices the unprobed spans from
probes inside them, rather than at the maximum class rate,
would also remove up to ~3.9M of conservatism from the
projection — but the classified spans alone still price
~3.8× over this charge's cap, so the gate's answer would not
change on that basis alone.

**Verdict: G3 INCOMPLETE** — assembly built and validated at
diff 0.0 against the banked record; 189 further radii
realised; the completion re-priced at 9,585,423 screens
against the 1,500,000 cap; the phase stops at the re-price
gate as charged.
