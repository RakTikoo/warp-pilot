# Phase 1317 — The restart chain, continued: the tiled host's realisation at the 15 points where 1312's evidence says the chain is still moving

**Verdict: BETWEEN BARS — 13 of the 15 scoped points SOLVED with regular
data under the continued chain; the remaining 2 levelled with stage 1
banked. At both levelled points the system's only solutions found are
degenerate σ-runaway limits (sig0 → ∞ along an exactly flat direction),
and stage 1 finds the DEV span complete with every unreachable component
exactly 0 — no span obstruction. Pointwise realisation of the tiled host
now stands at 14/30 with regular data (1312's 1 + 13 here), 2/30
degenerate-only, 14/30 unsolved (13 never scoped + the excluded
r = 24.235 remainder).**

## What this phase was for

Phase 1312's strengthened protocol (fresh-Jacobian restarts) improved the
DEV residual at 30/30 of the tiled host's hardest points and solved one
outright with regular data, showing 1307's stall was largely the solver.
This phase continues the restart chain (R3, R4, …, max_iter 60, fresh
Jacobian each) at the 15 points where 1312's evidence says the chain is
still moving, and — conditionally, at any point whose chain levels
without solving — runs the span/rank read 1312 could not fire.

## The scoped 15 (stated in the plan before solving)

Group 1 — all unsolved points within ×10 of the DEV bar (dev_rel ≤ 3e-4):
the six class-A points at 9.12e-05…1.32e-04 and B r = 24.175 at 2.36e-04
(7 points). Group 2 — completion by 1312's banked best score: A
r = 24.17825, 24.17875; C r = 24.2124; B r = 24.2111; C r = 24.2126; B
r = 24.2094, 24.2109, 24.1991 (8 points). Scoping clarification
I-1317-1 (on the plan's face): 1312's verdict count of 8 within ×10
includes the already-solved B r = 24.2096, and its 7 still-descending R2
traces are, on the banked record, the six class-A near-bar points plus
that solved point — so the second named group adds no unsolved point,
and the 15-point scope was completed by 1312's own score ranking,
preserving K1p's 16/30 arithmetic. B r = 24.235 is excluded (named
remainder, cond ~5e12, the single non-regular best of 1312).

## Entry controls

- **EC-STACK**: versions identical to the banked record.
- **EC-1231**: replayed through the identical code path as 1312's
  EC-1307a — EC-MP-3 tries, EC-MP-2 and the EC-1231c generalisation all
  at diff 0.0; the identified source is again the phase1011 field
  record z. Pass.
- **EC-1312**: passed 30/30 **as amended by incident I-1317-2** (below):
  per point, the rebuilt host context's validation equals 1312's banked
  validation at diff 0.0; the rows_full extra reproduces at diff 0.0 at
  29/30 (worst rel 3.07e-11); the deciding summary reproduces under the
  mixed tolerance (atol 1e-12 + rtol 1e-9; worst mixed ratio 7.2e-05).

## Stage 0 — the chain, per point

Protocol as stated in the plan: restarts R3, R4, … from the previous
restart's final z (R3 from 1312's banked best), max_iter 60 subject to
the fair-share budget rule under the 11,500 chain ceiling; improvement
measured on 1312's score max(dev_rel, max E_over_sc); the chain
continues while a restart improves ≥ ×1.5; two consecutive sub-×1.5
restarts = levelled; stop-on-solve with an immediate reporting block;
deciding bars and regularity verbatim from 1307/1312.

**Solved with regular data (13)** — restarts needed and final reads
(dev_rel / max E_over_sc; all data REGULAR, Jacobian cond 3.8e5…6.4e11):

- A r = 24.17525 — R3 (1 restart): 2.97e-06 / 5.8e-07 (acceptance-level
  dev). A r = 24.17575 — R3: 2.54e-06 / 2.3e-06. A r = 24.17625 — R3:
  2.92e-06 / 9.6e-07. A r = 24.17725 — R3: 2.33e-05 / 1.7e-05.
- A r = 24.17675 — R4 (2): 1.38e-06 / 2.0e-06. A r = 24.17775 — R4 (2):
  9.1e-08 / 5.6e-06.
- B r = 24.175 — R5 (3): 3.5e-07 / 5.0e-06.
- A r = 24.17825 — R5 (3): 7.1e-07 / 3.4e-06. A r = 24.17875 — R5 (3):
  5.2e-07 / 6.5e-07.
- B r = 24.2111 — R6 (4): 1.4e-06 / 1.8e-07. C r = 24.2126 — R6 (4):
  2.6e-06 / 3.9e-12 (cond 6.4e11 — high, but the data passes the
  registered regularity test verbatim; noted here, not hidden).
- B r = 24.2109 — R4 (2): 2.0e-06 / 3.5e-07. B r = 24.1991 — R4 (2):
  8.8e-08 / 6.0e-05 (score E-dominated; dev far under its bar).

Every near-bar point solved, most on the first continuation restart:
1312's floors at these points were iteration-budget floors, exactly as
its record suspected. The χ sector remains the load-bearer at the
solutions, as in 1307/1312's anatomy.

**Levelled (2)** — both the same phenomenon, and not a solver stall:

- C r = 24.2124 (15 restarts, 461 refined): from R4 on, every restart
  met BOTH deciding bars — the score descended 1.4e-06 → 6.9e-10 →
  1.3e-11 → … → 4.7e-21 — but every endpoint was DEGENERATE: the σ
  sector's sig0 ran to 13,114 (flat_big index 8). The last two restarts
  improved < ×1.5 only because the score had hit the dps-50 floor
  (~5e-21); the chain levelled at numerical zero, on a degenerate
  branch.
- B r = 24.2094 (11 restarts, 365 refined): identical pattern — bars
  met from R4, score to 1.1e-20, sig0 to 6.0e9, every endpoint
  degenerate.

## Stage 1 — fired at both levelled points (36 refined)

1312's method verbatim, at each point's levelled best z:

- **DEV span: complete.** Rank 3/3 at tol 1e-10 and 1e-8 at both
  points; the unreachable DEV component is exactly 0; every
  leave-one-sector-out DEV read also has rank 3 and unreachable 0.
  No component of the demanded stress tensor is unreachable at linear
  order.
- **Full system: rank 5/6**, σ_6 = 0 exactly at both points, the single
  null left direction pure E_sigma (loading 1.0) — and the residual's
  component along it is exactly 0.0 (the E_sigma residual row is 0.0
  at the levelled data). The rank deficiency is in the σ sector's own
  EOM row, not in any demanded component.
- **The component-level name** (chain + stage 1 together): the σ
  sector's sig0 component (index 8) is an exactly flat runaway
  direction at these points — its Jacobian column norm at the levelled
  data is 2.9e-37 (C r = 24.2124) and 4.3e-43 (B r = 24.2094); the
  E_sigma row self-normalises as |sig0| grows (its scale grows with
  |sig0| while its numerator stays bounded), so the fit slides to
  |z| → ∞, drives the full residual to ~1e-20, and every endpoint on
  that branch fails the registered regularity test. The points possess
  pointwise solutions only as degenerate limits on the reached branch.
  Whether a REGULAR solution exists at them on another branch is **not
  decided** by this phase.

Per the registered interpretation rule, this is a closure/basin fact
about the reachable set, **not a span fact**: no span obstruction is
named, because none exists at linear order at these points.

## Verdict against the registered bars

- **K1p — NOT MET.** It requires all 15 scoped points solved with
  regular data. 13/15 solved, so no 16/30 standing and no full
  30-point pose is priced on K1p's terms (a measured-basis price for
  the remaining points is recorded in the verdict as successor
  pricing, not as a K1p successor).
- **K2 — NOT MET on its letter.** It requires the chain to level AND
  stage 1 to name a structural obstruction as a span fact. Stage 1
  finds the DEV span complete and every unreachable component exactly
  0 at both levelled points; the obstruction there is a degenerate
  σ-runaway, characterised at component level — a closure fact, not a
  span gap.
- **Between the bars — the registered outcome.** 13 solved with
  regular data, 2 levelled with stage 1 banked, 0 budget cuts, the
  split named point by point above.

## Successor pricing basis (not charged by this phase)

At 1317's measured per-point costs (55–661 refined; solves 55–330), a
chain pose over the 13 never-scoped unsolved points prices at
~2,000–4,000 refined on the same protocol. The 2 degenerate points name
a different question — a bounded-σ or sig0-sliced re-pose to test
whether a regular solution exists off the runaway branch — a scoping
item, not priced here. B r = 24.235 remains a named remainder needing
its own idea.

## Spend

{0 audits / 0 screens / 2,746 refined} against caps {40 / 120,000 /
14,000} and the 11,500 chain ceiling: entry controls 221 (EC-1231 11,
EC-1312 210), stage 0 2,489, stage 1 36. Cap guard read the cumulative
spend file on every charge path; no cap or ceiling approached.

## Incidents

- **I-1317-1** — scoping clarification (stated in the plan before
  solving): 1312's "8 within ×10" includes its solved point, and its
  "7 still descending" are contained in the near-bar set on the banked
  traces; the 15 were completed by 1312's score ranking so K1p's 16/30
  arithmetic holds. Derivation on the plan's face.
- **I-1317-2** — EC-1312 as first stated (pure relative tolerance
  1e-9 on every deciding-summary entry) FAILED, 16/30, before any
  pose. Diagnosis (from the banked comparisons, no new evaluations):
  validation at diff 0.0 at 30/30; rows_full extra at diff 0.0 at
  29/30 (worst rel 3.07e-11); dev_rel worst rel 3.07e-11; worst
  ABSOLUTE diff on any deciding entry 1.25e-16. Every failing entry
  is a dust-scale E component (banked 1e-18…1e-7) failing only the
  relative test — the float64-banking limitation of I-1312-1 acting
  on near-zero residual entries (the largest single case: the solved
  point's E_phi, banked 4.8e-18, reproduced 6.7e-18). The control was
  amended on the record to the mixed tolerance (atol 1e-12 + rtol
  1e-9; atol is 7 orders below the DEV bar) on the deciding summary,
  the validation and extra limbs unchanged, and passed 30/30 with
  worst mixed ratio 7.2e-05. The amendment's computation is identical
  to the one already banked, so it was applied to the banked
  comparisons without re-charge; that difference from I-1312-1's
  procedure is stated here. No 1317 deciding read depends on
  reproducing 1312's summ50; stage 0 starts from the banked float64
  z — the same z 1312's reporting used.

## Scope

A solver-protocol continuation at sampled points on a test host. The
13 pointwise solutions are not a field, a construction, or a member;
the two degenerate-only points are statements about this sector system
at these points. Live sectors only; no negative energy, no quantum
supplies. BREP and 982's member remain NOT FTL-legal at every outcome.
