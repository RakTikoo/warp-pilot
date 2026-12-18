# Phase 1063 — MEMO
## THE MARGIN-FIRST CONSTRUCTION

Stage-0 kill-test under the Intake-62 discipline
(charge: ledger entry 2133). Registration:
p1063_registration.md, with Amendments A1
(gate forms at rounding scale), A2 (the dust
hinge on the squared scale; the cluster-aware
margin derivative), A3 (the G4 gate at cone
points) — all registered in stage 0, before
any solve.

## What was built
The window construction re-posed as ONE system
in 22 unknowns — the chi jets at knots 29..35
plus the sigma branch coordinate c — with phi
and psi fixed at their proved zeros and sigma
on 1054's constant branch, so the interval-exact
EOM identities and the knot EOM rows hold
IDENTICALLY (verified on true reads, never
posed as residuals). The hard rows are the four
scale equations at 1057's levels and the three
dust rows in exact form; the margin rows are
hinge residuals on a registered ladder (rung 1:
worst margin >= -1000; rung 2: >= 0). The solve
ran the batched-TRF form (scipy least_squares)
on a closed-form replica of the lineage point
map whose derivatives are an analytic
variational transcription (FD nowhere in the
solve; FD appears only in the stage-0 gates, as
a gate).

## Stage 0
CONTROLS PASS, all at diff 0.0 (spend 2,561):
(a) the banked window's verification through
1058's paths — interval phi located 0.0,
interval sigma located span max
1.759425968233037e-17, psi proved 0, scales at
the levels, scale_bad FALSE, worst margin
-8544.959101912798; (b) 1059's frontier from
its persisted assembly — t*(0.25)
-5503.98220612782, floors -2470.130460054933 at
rho = 0.5 / 1.0, knot-34 dual
+10734.829772525549, the three ceilings and
the band grid; (c) the banked z[8] spread over
the span is 7.6e-20 (the branch coordinate is
one number, as posed); the start's hinge
margins: 3 points below -1000 (-8545.0,
-3462.4, -1215.4), 10 below 0.
MODEL GATES PASS (p1063_gates.json): values vs
the lineage assemble at the bank and two
displaced states agree at <= 5.9e-16 (T,
margins, scales); the sigma branch identity
D(c) T0s D(c) - T0s reproduces assemble's sigma
part at 8.5e-22; the derivatives agree with
central FD of the lineage map at violation
<= 3.5e-4 on the 19 differentiable points, the
6 near-vacuum cone points satisfy the
subgradient bracket in all 3 test directions,
and the scale derivatives at <= 8.9e-7. The
model is an exact supply, not an approximation
that could hide the answer.

## The ladder
Rung 1 (target -1000): three TRF rounds
(W = 1e3, 1e5, 1e7; 200 evaluations each) moved
the model's worst margin from -8544.959 to
-8530.182 — a total displacement of |dx| =
0.00586, the trust region collapsed against the
exact dust rows (the endpoint sits with knot
35's dust scale at 0.9000 of its cap, knot 30
at 0.77). The best state was verified on the
TRUE pre-filter: every hard clause passes
truly — held scale errors <= 5e-13 (against
the 1e-5 bar), dust in caps, sampled EOM ratios
0.0, scale_bad FALSE, all 25 points Type-I —
and the ONLY failing clause is the margin:
-8530.182 against the rung's -1000. Located
reads were not run (the protocol runs them
only for pre-filter survivors; the EOM clauses
are identically zero in this parametrisation
and read 0.0 sampled). Rung 2 was not
attempted. NOTHING BANKS.

## The anatomy (why the stall is the system's,
## not the iteration's)
The TRF's crawl could have been an iteration
artefact, so the price was measured three
independent ways on the verified model
(p1063_diagnostics.json):
1. THE MODEL-LP FRONTIER (1059's LP form on
   the model's exact Jacobian — margin rows +
   held-scale equalities, jet bounds):
   unfrozen t* = -2470.357, reproducing 1059's
   -2470.130 in a different row set and
   parametrisation. With the DUST KNOTS' CHI
   FROZEN, t* = -8537.840 — the frontier
   collapses to the start's level. Per-knot
   attribution: freezing knot 35 alone gives
   -8537.840 (the whole frontier); knot 33
   -3454.205 (~984 units); knot 34 -2477.477
   (~7 units); knots 29/30/31/32 and c cost
   nothing. The unfrozen step puts knot 35's
   chi at the jet-box corner (norm 3.951).
2. EXACT RAYS: along the unfrozen LP step the
   model's true margins improve monotonically
   (-1847.7 at the full step) but the dust
   scale runs at 1,659x cap at 2% of the step
   and 166,266x at the full step; along the
   dust-frozen step the model reproduces its
   linearisation exactly (-8537.84).
3. THE TRF ENDPOINT sits at -8530.182, within
   8 units of the dust-feasible linear
   frontier — the nonlinear exact solve
   CONFIRMS the linear price rather than
   suffering from it.
The binding margins live at r = 4.694 /
4.697 in interval 34, whose point jets are
Hermite combos of knots 34 and 35. Knot 34's
chi is scale-locked (its freeze costs 7
units); the only lever with reach into those
points is knot 35's chi — and knot 35 is a
DUST knot, its own content capped at
2.71e-6 by the window's definition of it.
The margin rows' price inside a construction
is therefore KNOT 35's DUST CAP, not a row
trade: the ~6,070 margin units between the
dust-feasible frontier (-8537.84) and the
unfrozen frontier (-2470.36) are bought
entirely with content the dust clause
forbids by three to five orders of magnitude.
Against the earlier records: 1059's frontier
priced knot 34's scale EQUALITY (+4,773.06
per relative unit) because its LP carried the
dust rows as linearised gs rows — the form
1062 convicted (the linearised dust row read
the LP candidate's knot-30 dust at cap while
the true scale was 0.0487, ~20,000x cap). With
the dust rows exact, that price dissolves and
the true price stands at knot 35. 1062's
motion record is the same wall seen from the
steering side: its candidates died on dust
and on the equality-determined displacement;
the construction shows the displacement it
needed lives at a dust knot.

## Incidents
I-1063-1: the first solve launch crashed on a
driver bug (the evaluation cache's clear()
wiped its own context keys; KeyError before
the first round completed). No deciding read
was affected (the crash was in algebra; the
extraction's 385 mirrored screens stand).
Fixed and relaunched; the completed run is
the record above.
I-1063-2 (bookkeeping): the diagnostics
process re-extracted the model's point
constants (~385 lineage screens, the same
figure the solve process mirrored for the
identical extraction) without a spend mirror
of its own. Disclosed here: mirrored total
13,659; estimated true total ~14,044 of the
20,000 hard cap.
Amendments A1-A3 are on the registration's
face (gate forms and derivative forms only;
no clause, bar, level or target was changed).

## Spend
Controls 2,561; gates (three runs incl. two
gate-form repairs) 9,590 cumulative to gates
pass; solve + verification 1,508; total
mirrored 13,659 / 20,000 (est. ~14,044 with
I-1063-2). Model evaluations in the solve
process: 15,150 residuals / 602 Jacobians
(algebra, disclosed per the registration).

## What this licenses
At window scale only, at the strengths stated:
the window construction with the margins posed
inside it is CONSISTENT in every hard row
(the start and the TRF endpoint both hold all
hard clauses on true reads) and its margin
frontier is priced exactly — the pose-the-
margins genus does not reach rung 1 in this
window, and the reason is a named row (knot
35's dust cap) with a measured price, not a
solver failure. Nothing here touches the
standing member, the pose, or Gate-70's
trigger.
