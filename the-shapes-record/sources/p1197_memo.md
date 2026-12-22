# Phase 1197 memo — THE CELL-CONSTRAINED
# CENTRE-SOLVE PROBE

Charge: ledger entry 2331. Registration:
`p1197_registration.md` (no amendments).
Object throughout: valley V[2] =
24.2178685899, pair centres L15 =
24.2171185899 / L16 = 24.2186185899, betas
{1.0, 0.1363}, floor F = 1e-08, design target
5e-08. All deciding reads exact replays or mp
(that_mp987, dps 50); entry controls all
reproduced at diff 0.0.

## Verdict: K1p POSITIVE (Arm R limb)

- **Arm J2 does not signal — the
  cell-constrained solve, run as posed,
  finds no centre-held improvement at the
  K1p line.** With the deciding cells' slack
  inside the objective (t = min(centre
  slack, reduced-cell slack)), Powell from
  the best seed improves the reduced-cell
  slack substantially — L15: −498.30 (RAY) →
  −82.80; L16: −751.26 (RAY) → −369.03 — but
  only by spending the centre: at both
  best-t iterates the centre slack is deeply
  negative (−8.74 / −2.53). The best
  CENTRE-HELD candidates remain the seeds:
  S2 (centre slack hairline +1.21e-08 /
  +1.89e-08, cell slack −159.86 / −454.76),
  improvements of 3.12× / 1.65× against the
  10× K1p line (worst ≥ −75.125). The
  reduced feasible set (t ≥ 0) is empty in
  the searched space, and the stage-1
  verification gate was not met, so no
  full-cell verification ran. **The trade
  the solve actually maps is one-directional
  in the searched space: cell slack is
  buyable, centre slack is the currency, and
  no iterate holds both at the registered
  line.** Coverage, stated plainly: per
  centre, 2 distinct seeds (RAY, S2 —
  RAY×0.5 is exactly S2, I-1197-2) plus
  Powell 25 evals (L15) / 22 evals (L16,
  arm-budget halt) in the 12-dim jet space,
  objective min(s, q) on the reduced set
  (the centre's own sub-row, col
  [π/2, 3π/5], both betas). Cell decoupling
  verified at diff 0.0 before the solves.
- **Arm R signals at its registered limb
  (b) — and names the reshape, with its
  price and its hard constraint.** The
  tier-2 row on the B-G2 removal builder
  (the resident payer group at L15) moves
  sub-row [24.2165, 24.218]'s binding slack
  from −146.45 (base) to −15.47 — a 9.47×
  improvement — and the row's own B profile
  identifies the runner-up exactly: caps
  B_m 13.16 / B_D 15.47, the numbers 1196's
  attribution predicted. Stage 1 (the B-G4
  removal row at L16) is the symmetric
  statement: sub-row [24.218, 24.2195] →
  −15.47 worst slack, same runner-up caps,
  the other sub-row bit-identical to base.
  **But removal is not the reshape:** on
  both removal rows the deciding cells'
  sampled legs collapse to vacuum
  (sampled_m = sampled_D = 0.0) — the
  resident group is the ONLY cover at some
  of its sub-row's sample points, so
  deleting it destroys the sampled field it
  was pricing. No cell certifies on either
  row (0/160). The named reshape is
  therefore a **coverage-preserving
  softening of the resident groups B-G2 /
  B-G4**: hold the groups' centre jets and
  sampled coverage, cut their B
  contribution from the binding 154.23 /
  94.71 toward the runner-up floor
  15.47 / 13.16 — at which point the
  deciding cells' slack would stand at
  ≈ sampled − 15.5, i.e. ≈ −7.7 / −10.5 at
  today's sampled values, within one
  further runner-up step of the floor.

K1 is not met (no both-legs centre jet with
all 8 deciding cells' slack non-negative;
no certified cell anywhere). K1p is met on
the Arm R limb only. The registered
between-bars case does not apply (K1p met
outright). Spend {0 audits / 0 screens /
5,288 refined} against caps
{20 / 40,000 / 12,000}; stage-0
{0 / 0 / 3,950} against sub-cap
{6 / 20,000 / 8,000} — inside every cap; no
guard softened; no uncharged evaluations
(no f64 evaluations of a charged kind were
run at all). Incidents I-1197-1 (Arm J2
internal arm budget overshoot, +62 refined
at the verification flush; caps unbreached),
I-1197-2 (seed degeneracy RAY×0.5 ≡ S2),
I-1197-3 (inherited p752 warning only).

## Entry controls (all PASS, diff 0.0, 150 refined)

EC-A: the solved builder's (BG-PAIR + 1196's
solved groups) centre reads reproduced
exactly at both centres, both betas
(min_margin +1.3193348382437382 /
+1.3193349233025276 at L15; +1.319313643669592
/ +1.319313736790983 at L16; D3n 0.0822;
s* = 0.08221487526426483 exact). EC-B: the
8 deciding cells on BRED3-HDN-4 reproduced
at every leg field (binding B_m 34.93 /
B_D 154.23 at sub-row [24.2165, 24.218];
B_m 94.71 / B_D 23.65 at sub-row
[24.218, 24.2195]).

## Arm J2 — the constrained solve maps a
## one-way trade (2,462 refined stage 0)

Cell decoupling check: a sub-row-2 cell read
on two builders differing only in the L15
group — all leg fields identical (diff
0.0), so the per-centre solves are exact,
not approximate.

Seed table (t / centre slack s / reduced
cell slack q), per centre:

| centre | seed | s | q | t |
|---|---|---|---|---|
| L15 | RAY (1196 solved) | +0.08221 | −498.30 | −498.30 |
| L15 | S2 (= RAY×0.5) | +1.21e-08 | −159.86 | −159.86 |
| L16 | RAY (1196 solved) | +0.08225 | −751.26 | −751.26 |
| L16 | S2 (= RAY×0.5) | +1.89e-08 | −454.76 | −454.76 |

(The reduced-set q at the RAY seeds
reproduces 1196's stage-1 deciding-cell
slacks at the read col: −498.29 / −751.25.)

Powell (from S2, the best seed at both
centres; normalized coordinates as
registered): L15, 25 evals → best t −82.80
(q −82.80, s −8.74); L16, 22 evals
(arm-budget halt) → best t −369.03
(q −369.03, s −2.53). Reduced verification
re-reads reproduce the best-t values
exactly. The pattern is the same at both
centres and is the arm's anatomy in one
line: **every unit of cell slack the solve
buys past the S2 point is paid for out of
the centre slack; the min(s, q) objective's
ridge runs away from the centre-feasible
region, not along it.** Whether a
centre-held segment of the trade curve
exists past S2 (a hard-constrained solve,
s ≥ F imposed, q maximized) is NOT decided
by this arm — it is priced below, and the
distinction is stated plainly: this phase
closes the unconstrained-objective form,
not the constrained question.

## Arm R — the payers are load-bearing;
## the reshape is a softening (1,338
## refined stage 0 + 1,338 stage 1)

Row on BRED3-MINUS-G2 (80 cells): certified
0/80 at every tier; refusals B-bound ×40,
sampled-D ×40. By sub-row (either beta;
the betas read identically): [24.215,
24.2165] unchanged (worst −4072.38, the
pre-existing outer disease); [24.2165,
24.218] worst slack −15.471 (B_m cap 13.162,
B_D cap 15.471 — the runner-up), deciding
cells sampled_m = sampled_D = 0.0, refusal
sampled-D; [24.218, 24.2195] unchanged
(worst −89.72, B 94.71/23.66, B-bound);
[24.2195, 24.220] worst −15.473 with the
same runner-up caps (its sampled side was
already at the runner-up structure).

Stage-1 row on BRED3-MINUS-G4 (80 cells):
the mirror image — [24.218, 24.2195] worst
slack −15.473 (caps 13.162/15.473, sampled
collapse to 0.0 at its deciding cells),
[24.2165, 24.218] bit-identical to base
(−146.453). Certified 0/80.

Anatomy in one line: **each resident anchor
group is simultaneously (i) the sole payer
of its sub-row's bound, (ii) the sole
sampled cover at some of its sub-row's
sample points, and (iii) priced, once
removed, by a runner-up spike whose caps
(13.16/15.47) are ~10× below its own —
the reshape target is the group's
sharpness at fixed coverage, the same
opposition as the centre/cell trade, one
level up: it is the RESIDENT field's
sharpness, not anything placed, that the
certificate prices.**

## The anchor-placement line — account updated

1179–1197: placement lifts D (1179); HDN-4
solves m inside the support (1186–1187); B
prices spike sharpness and does not
collapse or move under solving (1189); the
plateau cannot pass its gate in the bump
family (1191); the split's failure moved
from reach to strength (1193); exact
cancellation restores resident dust (1194);
B is attributed to the resident anchors,
one per sub-row (1196); the centre jet
space has a deep open feasible set whose
placement wrecks the cells (1196). This
phase adds: (i) the cell-constrained solve
in unconstrained-objective form trades
centre for cells one-way — no centre-held
point past S2 at the registered line;
(ii) the resident payers are load-bearing
for sampled coverage, and their removal
promotes a runner-up ~10× below them —
**the line's wall is now a single named
object: the resident anchor groups'
sharpness at fixed coverage, at L15/L16
(and, by the row evidence, at the lattice
anchors generally).** BRED3-HDN-4's guard
(recount + acceptance) remains **UNREAD**
— carried open item since 1186, stated
again here. BREP stands; nothing in this
phase is a successor candidate.

## What remains (priced)

Logical:
- **Resident-anchor reshape at L15/L16
  (the K1p deepening, named by Arm R).**
  Soften the resident groups B-G2/B-G4 at
  fixed centre jet and fixed sampled
  coverage — the centre-exact plateau /
  broadening machinery of 1194 Arm P,
  applied to the PAYER groups themselves
  (1194 flattened the valley group, which
  prices nothing; the payers are the
  resident groups). Stage-0 per anchor:
  reshape solve (f64 construction, charged
  as screens under the entry-2322 rule) +
  deciding-cell re-reads ≈ 0.15k refined;
  both anchors + full deciding set
  ≈ 0.3k refined, row verification
  ≈ 1.3k refined per anchor behind a
  stage-0 signal. Success reads: B
  contribution of the reshaped group at
  the deciding cells falls toward
  15.47/13.16 with sampled legs held.
- **Hard-constrained centre solve (Arm
  J2's undecided half).** Maximize q
  subject to s ≥ F as a HARD constraint
  (penalty-free rejection form), seeded at
  S2 and at the L15 Powell endpoint's
  centre-projected neighbour: ≈ 30 evals
  ≈ 2.5k refined at this phase's measured
  ≈ 44/eval (decoupled per-centre form).
  Decides whether the trade curve has a
  centre-held segment past S2's
  −159.86 / −454.76.
- **Runner-up reshape, second step.** If
  the payer reshape lands at the runner-up
  caps, the binding spike behind them
  (B_D 15.47 / B_m 13.16) is the next
  target — its group identity is readable
  from the removal rows banked here at no
  further read cost (bookkeeping), and a
  second attribution at the promoted
  state is ≈ 0.7k refined (1196 Arm B's
  measured form).

Wild (registered at entry 2323's K2 terms,
carried unrun):
- **Paired-anchor broadening** — two
  anchors at sub-width separation whose D
  spikes merge into one broader feature
  (read set ≈ 0.19k refined per kill-test).
- **Angular D support** — a carrier whose
  D support lives in the angular directions
  (off-plane D3n already reads 0.2476
  healthy at the pinned radii, 1175).
- **994-form valley realisation** — ≈ 20k
  screens + row reads per valley, β-supply
  feasibility open.

## Incidents

- **I-1197-1:** Arm J2's internal arm
  budget (2,400 refined, registration §4)
  was exceeded by 62 refined (arm total
  2,462): the in-loop guard priced each
  eval at ≤ 45 refined, and the final
  reduced-verification block (88 refined)
  was charged outside the loop. Stage-0
  sub-cap {6 / 20,000 / 8,000} and phase
  caps {20 / 40,000 / 12,000} were NOT
  breached (stage-0 total 3,950; phase
  total 5,288). No deciding read affected;
  the overshoot is recorded here, not
  absorbed silently.
- **I-1197-2:** seed degeneracy — the
  registered RAY×0.5 seed is exactly the
  S2 seed (1196's ray point is 2.0 × S2 by
  construction, so halving it returns S2).
  The two evals read identically at both
  centres (a determinism check in effect);
  the searched-space coverage is stated
  corrected in the Arm J2 section. No
  deciding read affected.
- **I-1197-3:** inherited p752
  RuntimeWarning in the driver logs (987
  lineage); no deciding read affected.
- No other incidents. No amendments; no
  cap approached beyond I-1197-1's arm
  budget; no guard softened; no uncharged
  evaluations.

## Records

`p1197_registration.md` (no amendments),
`p1197_entry_controls.json`,
`p1197_armJ2.json` (decoupling check, seed
evals, solve trajectories, reduced
verification, best jets, adjudication),
`p1197_writes_J2.json` (the best-t groups),
`p1197_armR.json` (B-G2 removal row,
adjudication, and the stage-1 B-G4 record
appended), `p1197_armR2.json` (stage-1 row
table), `p1197_armR_partial.json` /
`p1197_armR2_partial.json` (driver
checkpoints), `p1197_stage0.json` (gate
dispositions, filed before stage-1 spend),
`p1197_verdict.json`, `p1197_spend.jsonl`
— all in `phase1197/results/`; drivers in
`phase1197/work/`. Final spend
{0 / 0 / 5,288} of phase caps
{20 / 40,000 / 12,000}; stage-0 sub-cap
respected at 3,950. The coordinator does
not append to the ledger; the verdict
enters through the parent.
