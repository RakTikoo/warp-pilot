# Phase 1321 — The restart chain, completed: the 13 never-scoped points of the tiled host's realisation pose

**Verdict: BETWEEN BARS — 10 of the 13 never-scoped points SOLVED with
regular data under the continued chain; the remaining 3 levelled with
stage 1 banked. At all three levelled points stage 1 finds the DEV span
complete with every unreachable component exactly 0 — no span
obstruction anywhere. The two class-A points level at regular fixed
points of the restart map at dev_rel 1.21e-04 and 1.23e-04 (~4× the DEV
bar); C r = 24.1974 joins 1317's two points as a third degenerate-only
point (the σ sig0 runaway: bars met from R5 on, every endpoint
degenerate, score driven to 3.3e-21). Pointwise realisation of the
tiled host now stands at 24/30 with regular data (1312's 1 + 1317's 13
+ 10 here), 3/30 degenerate-only, 3/30 unsolved (the 2 levelled A
points + the excluded r = 24.235 remainder).**

## What this phase was for

1312's strengthened protocol solved 1 of the tiled host's 30 hardest
points outright; 1317 continued the restart chain at the 15 points
where 1312's evidence said the chain was still moving and solved 13 of
them with regular data. The 13 points 1312's pose never scoped
remained, priced by 1317's record at ~2,000–4,000 refined. This phase
runs the same chain — 1317's protocol verbatim (fresh-Jacobian
restarts R3, R4, …, max_iter 60, chain continuing while a restart
improves the score ≥ ×1.5, stop-on-solve; 1231's system; deciding bars
and regularity verbatim) — on exactly those 13, each in its own banked
context.

## The scoped 13 (stated in the plan before solving)

A r = 24.17925, 24.17975 (β = 1.0, lowest-margin C grid points);
B r = 24.2006, 24.2004, 24.1989 (β = 0.1363, lowest-margin census
points); C r = 24.2019, 24.1976, 24.2021, 24.1974, 24.2081, 24.2079,
24.1961, 24.1959 (β = 0.1363, saddle radii under C). Starting data are
1312's banked bests (all from R2, all REGULAR, scores 0.111–0.240).
B r = 24.235 remains EXCLUDED (named remainder); the 2 degenerate
points of 1317 are Phase 1322's scope, not this one.

## Entry controls

All pass before any pose (193 refined, exactly the charge table):

- **EC-STACK**: versions identical to the banked record.
- **EC-1231**: replayed through the identical code path as 1312's
  EC-1307a and 1317's EC-1231 — EC-MP-3 tries, EC-MP-2 and the
  EC-1231c generalisation all at diff 0.0; the identified source is
  again the phase1011 field record z. Pass.
- **EC-1317**: the banked bests standing for the 13 points in the
  record after 1317 (1312's bests, carried forward by 1317's verdict),
  reproduced through 1317's own code path in the I-1317-2 amended
  form: validation at diff 0.0 at 13/13; rows_full extra at diff 0.0 at
  13/13; deciding summary under the mixed tolerance (worst mixed ratio
  4.95e-05). The as-stated pure-relative summary diffs also all fell
  under 1e-9 (worst 6.13e-10), so no amendment beyond the registered
  form was needed.
- **EC-1312**: the same 13 points' banked bests through 1312's own
  code path, in the stored-record form of I-1312-1: 13/13 (validation
  and extra at diff 0.0; worst summary rel diff 6.13e-10).

## Stage 0 — the chain, per point

**Solved with regular data (10)** — restarts needed and final reads
(dev_rel / max E_over_sc; all data REGULAR; all 10 also meet the
acceptance dev bar):

- B r = 24.2006 — R4 (2 restarts): 7.8e-08 / 4.7e-05.
  B r = 24.2004 — R4 (2): 3.0e-07 / 1.1e-05.
  B r = 24.1989 — R4 (2): 1.9e-07 / 9.8e-05.
- C r = 24.2019 — R4 (2): 2.1e-06 / 2.0e-05.
  C r = 24.2021 — R4 (2): 7.9e-07 / 1.5e-05.
- C r = 24.1976 — R5 (3): 1.2e-06 / 2.3e-13 (Jacobian cond 8.3e12 —
  high, but the data passes the registered regularity test verbatim,
  max|z| 13.5 with no flat-big index; noted here, not hidden — the
  1317 C r = 24.2126 precedent).
- C r = 24.2081 — R5 (3): 5.8e-07 / 1.9e-06.
  C r = 24.2079 — R5 (3): 1.6e-06 / 3.1e-05.
  C r = 24.1959 — R5 (3): 1.9e-06 / 2.2e-07.
- C r = 24.1961 — R3 (1): 2.7e-06 / 8.3e-06 (a single restart, an
  improvement of ×13,270 over the banked score).

As at 1317's points, the solves come quickly once the chain restarts:
1–3 restarts each. The χ sector remains the load-bearer at the
solutions, as in 1307/1312/1317's anatomy.

**Levelled (3)** — two distinct characters, neither a span gap:

- A r = 24.17925 (3 restarts, 226 refined): R3 improved ×1,488 to
  score 1.212e-04 (dev_rel 1.212e-04, max E 8.9e-05); R4 and R5 then
  returned the *identical* score (f = 1.0) — the point is an exact
  fixed point of the restart map. Best data REGULAR (max|z| 22.0,
  cond 7.7e5). dev_rel sits 4.04× above the DEV bar.
- A r = 24.17975 (4 restarts, 296 refined): R3 ×27.3 → 7.67e-03,
  R4 ×62.3 → 1.231e-04; R5 and R6 returned the identical score
  (f = 1.0). Best data REGULAR (max|z| 25.2, cond 8.4e7). dev_rel
  4.10× the bar.
- C r = 24.1974 (16 restarts, 528 refined): the σ-runaway pattern of
  1317's two points, a third instance. From R5 on, every restart met
  BOTH deciding bars — the score descended 1.8e-06 → 1.8e-08 →
  1.3e-10 → … → 3.3e-21 — but every endpoint was DEGENERATE: sig0 ran
  to 1,571 (flat_big index 8). The last two restarts improved ×1.0
  only because the score had hit the dps-50 floor; the chain levelled
  at numerical zero, on a degenerate branch.

## Stage 1 — fired at all three levelled points (54 refined)

1312's method verbatim (as run by 1317), at each point's levelled
best z:

- **DEV span: complete at all three.** Rank 3/3 at tol 1e-10 and 1e-8;
  the unreachable DEV component is exactly 0; every
  leave-one-sector-out DEV read also has rank 3 and unreachable 0.
  No component of the demanded stress tensor is unreachable at linear
  order at any of the three points.
- **The two A points**: the full system is rank 6/6 at both
  tolerances with unreachable component exactly 0.0. The DEV residual
  is concentrated in the least-reachable direction of J_DEV
  (σ_min 1.32e-03 at r = 24.17925 and 1.60e-03 at r = 24.17975,
  DEV_T11 loadings −0.993 and −0.991, residual components −1.31e-04
  and −1.27e-04 — essentially the whole residual). The direction is
  reachable at linear order; the true rows do not follow the linear
  step, and the solver's own iteration is stationary at that z. Per
  the registered interpretation rule this is a basin/closure fact
  about the reachable set, **not a span fact** — the same signature
  1318 measured on the disc.
- **C r = 24.1974**: the full system has rank 5/6 with σ_6 = 0
  exactly, the single null left direction pure E_sigma (loading 1.0),
  and the residual's component along it exactly 0.0. The sig0
  Jacobian column norm at the levelled data is 1.7e-36: sig0 is an
  exactly flat runaway direction, identical in kind to 1317's two
  points (column norms 2.9e-37 and 4.3e-43). The point possesses
  pointwise solutions only as degenerate limits at |z| → ∞ on the
  reached branch. Whether a REGULAR solution exists there on another
  branch is **not decided** by this phase — it is the same question
  Phase 1322 poses at 1317's two points, now with a third instance on
  the record.

## Verdict against the registered bars

- **K1p — NOT MET.** It requires all 13 scoped points solved with
  regular data. 10/13 solved, so no 27/30 standing and no 30-point
  completion is priced on K1p's terms.
- **K2 — NOT MET on its letter.** It requires the chain to level at
  ≥ 1 scoped point AND stage 1 to name a structural obstruction there
  as a span fact. The chain levelled at 3 points, but stage 1 finds
  the DEV span complete and every unreachable component exactly 0 at
  all three; the obstructions are closure facts (two regular solver
  fixed points at ~4× the DEV bar; one degenerate σ-runaway limit),
  characterised at component level — not span gaps.
- **Between the bars — the registered outcome.** 10 solved with
  regular data, 3 levelled with stage 1 banked and the obstructions
  characterised, 0 budget cuts, 0 chain errors, the split named point
  by point above.

## Realisation standing after 1321

- **Solved with regular data: 24/30** (1312's 1 + 1317's 13 + 10
  here).
- **Degenerate-only: 3/30** — C r = 24.2124 and B r = 24.2094
  (1317's; Phase 1322's scope) and C r = 24.1974 (found here, same
  runaway character).
- **Unsolved: 3/30** — A r = 24.17925 and A r = 24.17975 (levelled at
  regular fixed points ~4× over the DEV bar, span complete) and the
  excluded remainder B r = 24.235 (needs its own idea).

The full 30-point pose is therefore not a single remaining run: it
splits into the degenerate points' sliced re-pose (1322's question,
now with a third instance), the two A fixed points (a basin question —
a start off the reached branch, not more restarts on it), and the
24.235 remainder. No successor is charged by this phase.

## Spend

{0 audits / 0 screens / 2,559 refined} against caps {40 / 120,000 /
6,000} and the 5,300 chain ceiling: entry controls 193 (EC-1231 11,
EC-1317 91, EC-1312 91), stage 0 2,312 (ECs + stage 0 = 2,505, inside
the ceiling), stage 1 54. Per-point stage-0 costs 62–528 refined —
inside 1317's priced envelope (~2,000–4,000 for the phase). Cap guard
read the cumulative spend file on every charge path; no cap or
ceiling approached.

## Incidents

None. No EC amendment was needed (EC-1317 passed in the amended form
as registered; EC-1312 passed 13/13 as stated). No driver was
interrupted; records were banked per point as they completed.

## Scope

A solver-protocol continuation at sampled points on a test host. The
10 pointwise solutions are not a field, a construction, or a member;
the span and basin statements are about this sector system at these
points. Live sectors only; no negative energy, no quantum supplies.
BREP and 982's member remain NOT FTL-legal at every outcome.
