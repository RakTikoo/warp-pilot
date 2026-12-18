# Phase 1072 — THE KNOT-35 PRICE AND THE FREED BRANCH (stage-0 kill-test)

Charge: ledger entry 2142. Registration:
`p1072_registration.md` (with Amendments A1
and A2, both filed before the deciding reads
they govern). All frontier values below are
LINEAR-ORDER reads on exact Jacobians (the
dust rows exact in cone form), labelled as
such wherever they appear, as in 1063.

Reference values (1063, banked): dust-feasible
frontier (chi frozen at the dust knots,
constant-sigma branch) **-8537.840**; unfrozen
frontier **-2470.3572696326364**; TRF endpoint
worst margin -8530.182; the banked window's
worst margin -8544.959101912798. Materiality
bar (registered before any read): an arm
moves the frontier materially iff its
like-for-like frontier improves on -8537.840
by >= 1,000 margin units at a finite,
statable price, or crosses -1000 outright.

## Entry controls (reproduction class, all diff 0.0)

Record: `p1072_controls.json`. EC-A: the
banked window verifies through 1058's own
paths — interval phi located 0.0; interval
sigma located span max 1.759425968233037e-17
(diff 0.0 vs the canonical value of entry
2130); worst margin -8544.959101912798 (diff
0.0); scales at 1057's levels, scale_bad
FALSE. EC-B: 1063's frontier pair reproduced
on its own diagnostics instrument — unfrozen
-2470.3572696326364, dust-frozen
-8537.839559974678, freeze_33
-3454.2048058609876, freeze_34
-2477.4768115707557, freeze_35
-8537.839559974678, freeze_c
-2470.3588989573136, m0 min
-8544.959101912798 — all diffs 0.0. EC-C:
psi = 0 and phi = 0 on the span; the banked
sigma block is z[8] = -2.0539196540708522e-10
(spread 7.56e-20), z[9] max abs
1.2690865503020762e-18, z[10] max abs
5.814035846976088e-19 — the zero profile, as
banked at 1058.

## Arm 1 — the price curve (Amendment A2 form)

Instrument history (the incidents are part of
the record; see the incident list): the
registered linearised-cone pose was measured
to be the form the record convicted at 1062
and 1063 — its m = 1 step satisfies the
linearised cone exactly while its TRUE knot-35
scale is 554.06x cap (the diag vector's
response over the step is quadratic-dominated;
the artefact record stands in
`p1072_arm1_lincone_artefact.json`). Arm 1 was
re-posed (Amendment A2) with knot 35's dust
row carried EXACTLY (the model's true scale
function, squared form, exact Jacobian row),
the margin rows and held-scale equalities
remaining 1063's linear frontier rows.
Multi-start SLSQP, polished to exact
feasibility; the reported t* is the best
feasible value found (a lower bound on the
mixed system's frontier; the uncapped LP
-2470.357 is the rigorous upper reference).
The single-point Jacobian rebuild was verified
against the full residuals() route (value diff
0.0-class, gradient max diff at summation-order
scale) before use.

THE PRICE CURVE (linear-margin frontier under
the exact dust row; s35 = knot 35's true
content at the winning step):

| cap mult m | frontier t* | s35 / cap | exact-model margin at the step |
|---|---|---|---|
| 1 | -8506.383567400591 | 0.992 | -8506.3028 |
| 10 | -8154.42358280459 | 9.991 | -8146.0069 |
| ~12.47 (below cliff) | -8061.612682231632 | — | — |
| ~12.52 (above cliff) | -2488.698365514435 | 12.52 (s35 = 3.3879876220321254e-05) | — |
| 100 | -2488.6461759418908 | 100.0 | -2448.5793 |
| 1000 | -2488.1695466361225 | 1000.0 | -2454.4445 |
| uncapped | -2470.3572696326364 | 73,889 | — |

Findings, in measurement order:

1. AT THE REGISTERED CAP the frontier barely
   moves: -8506.384 against the frozen
   -8537.840 — an improvement of 31.5 units
   (the frozen LP was already within 31.5 of
   the cap-exact optimum; all three starts
   agree to ~1e-7, and the exact-model margin
   at the step, -8506.3028, confirms the
   linearisation at this step size).
2. The curve is NOT gradual. It is a CLIFF at
   m* in (12.465311192565446,
   12.521496890655566): below the cliff the
   frontier sits at -8061.61 (improvement
   476.2, not material); above it, at
   -2488.70 (improvement 6,049.1). All five
   landmark targets (-8000, the -1,000-unit
   materiality level -7537.84, -6000, -4000,
   -3000) cross inside the same bracket. The
   step that unlocks the saturated frontier
   needs a minimum knot-35 content of
   s35 ~ 3.39e-5 (12.5x the cap
   2.705736903201525e-06); below that content
   the cone excludes it entirely and the best
   remaining step is worth only ~476 units.
3. -1000 IS REACHED AT NO PRICE. The frontier
   saturates: -2488.65 at m = 100, -2488.17 at
   m = 1000, -2470.357 uncapped. Even infinite
   knot-35 content leaves the frontier 1,470
   units short of the first rung -1000. The
   binding margin at the saturated steps
   remains the interval-34 address
   r = 4.697444362855157.
4. At the large steps (m >= 100) the
   exact-model held-scale errors grow to
   ~0.0097 (the linear frontier's known slack,
   as on 1063's rays); the frontier values are
   linear-order reads and are labelled so.

So the price of the interval-34 margins in
knot-35 content is: nothing gradual — a
discrete unlock at 12.5x the dust cap, buying
a frontier of ~-2489, and no price buys
-1000.

## Arm 2 — the freed branch

### The spectrum at the banked state

The slaved bracket Jacobian BJ (18x14,
p1054_sigma.brackets_jac, FD-verified to
2.9e-11) at the BANKED sigma state: singular
values run from smax down to an EXACT null
5.600454686400087e-11 and one FLAT direction
1.3809365928011497e-03, then a gap to
88.54847477100223. (Nullity 2 at rel tol 1e-8
counts the exact null and the flat direction
together, the threshold being 1e-8 * smax.)
This reproduces 1054's structure at its own
point (exact null 5.6e-11; flat 1.381e-03) —
at the banked state the constant direction is
exactly null (BJ @ chat max abs 0.0; the
constant line's residual against the computed
null space is 2.1e-13), and the flat direction
is, in profile, an almost-uniform z[9] shift
(z[9] ~ -0.374..-0.383 across knots, z[8]
~ +-0.01): the tangent to the brackets'
nonzero-root family (sigma' ~ const), not a
second constant-like branch. NOTE: the
`flat_diagnostic.note` string inside
`p1072_arm2.json` mis-states this ("no
flat-but-nonnull direction"); the spectrum
record in the same file is the correct read,
and this memo supersedes the note's wording.
The direction the diagnostic and the hunt's
flat seeds used (v2) IS the flat direction,
constant-orthogonalised.

### The existence hunt

Brackets-only least_squares (analytic
Jacobian, the registered box) from 24 seeds —
the start, the flat direction at
+-{0.05, 0.2, 0.5}, per-knot z[9] bumps
+-0.3 (14), z[8] ramps +-0.2 (2), two seeded
random profiles (RNG 1072): EVERY seed
converged back to the constant branch
(max|B| <= 1.35e-12 at the endpoints; the
largest non-constancy at any endpoint is
spread(z[8]) = 1.4e-11, max|z[9]| = 2.3e-10 —
numerical zero). NO non-constant on-equation
sigma state exists in the box at solve depth.
The conditional second frontier read at a
found state was therefore not triggered.

### The freed frontier

The sigma Jacobian of the point map was built
exactly (the derivs_hd wrap variations
through 1063's that_var, chained to the 14
knot sigma unknowns by the quintic-Hermite
chain with the sig2_of slaving on z[9]) and
gated before any frontier read: G-s1 (the
uniform-s0 response reproduces 1063's model
dT/dc at all 25 points: max abs diff
1.9957993591113166e-15 on a derivative scale
of 2.76e-3); G-s2 (sigma derivatives vs
central FD of the lineage assemble at two
points x three directions: relative errors
<= 5.4e-10 at the knot point,
<= 2.4e-7 at the interval point, against the
1e-4 gate); G-s3 (the Hermite/slaving chain
vs direct evaluation: max abs diff
1.1303159391827621e-13); and the freed
system's margins at the banked state
reproduce the model's to 2.220446049250313e-15.

The freed dust-feasible frontier (dchi 21 +
dsigma 14; bracket equalities BJ.dsigma = 0;
held scales at 1057's levels; chi frozen at
29/30/35; cap-exact SOC dust rows there):

**t* = -8537.83955930587** (cutting-plane
upper bound -8537.839560486; the two solvers
agree to 1.2e-6). Against the constant-branch
reference -8537.839559974678, the freed branch
moves the frontier by **+6.7e-7 units —
nothing**. The winning step is 1063's own
frozen step embedded (best start
frozen_embed; dsigma = the constant shift at
its box edge, |dsigma| = 0.4; binding row 16,
r = 4.697444362855157, as banked). Its exact
read: true min margin -8537.841352139296
(the linearisation is worth 0.0018 at this
step), true dust scales at 0.130x cap, true
bracket residual 5.450981461315002e-19 (the
step is on-equation to arithmetic precision),
held-scale error 0.0682 at the full step (the
frontier's known linear-order slack, as on
1063's rays).

The labelled diagnostic agrees: with sigma
restricted to span{constant, flat} and the
bracket equalities DROPPED, the optimum
(t* = -8537.95999258809, bracket
[-8537.96, -8537.82]) uses the constant
direction (a = 0.4394, i.e. dc = +0.166) and
essentially NONE of the flat direction
(b = -0.000159); the step's true bracket
residual is 1.3284781204268988e-07. Even
treated as free, the flat direction buys
nothing.

Arm 2's answer is a clean negative, in three
independent forms: no non-constant branch
exists in the box at solve depth (the hunt);
the exact tangent freedom at the banked
state, fully exploited, moves the frontier
by 7e-7 (the freed LP); the flat direction,
dropped from its bracket obligations
entirely, is not even used by the optimiser
(the diagnostic). 1063's c carried nothing
because there is nothing for branch freedom
to carry: the stall is not the
constant-branch restriction.

## Verdict

**M1 — Arm 1 moves the frontier materially;
Arm 2 does not.** By the pre-registered
materiality bar (>= 1,000 units at a finite,
statable price), Arm 1's winning point is the
cliff at m* in (12.465, 12.521): knot 35
carrying s35 ~ 3.39e-5 (12.5x its dust cap)
lifts the dust-feasible frontier from
-8537.840 to -2488.70, an improvement of
6,049 units. The price and the ceiling are
part of the verdict, not footnotes: at the
registered cap, and everywhere below the
cliff, the improvement is at most 476 units
(not material); the move is a discrete
unlock, not a curve; and the frontier
saturates at -2470.357 uncapped — **no
knot-35 content, at any price, brings the
frontier to the first rung -1000**. The
genus Arm 1 names — margin headroom bought
with content at the vacuum knot beside the
binding margins — has its own ceiling 1,470
units short of the rung. Arm 2 closes the
freed-branch question at scoping depth: the
constant branch is, at this state and in
this box, the only branch the hunt can find,
and its tangent freedom is worth 7e-7.

## Spend and incidents

Spend (one append-only file,
`p1072_spend.jsonl`, verified at
registration; cap guard read the cumulative
file inside the drivers): **6,649 / 15,000
screens; 0 / 1,500 refined** (no mp reads
were posed; all deciding reads are f64
algebra or f64 lineage reads). Under the
guard (14,900) throughout.

- I-1072-1 (Arm 1 instrument): the
  cutting-plane SOC solve as first built did
  not converge at m = 1 in 500 cuts (the cone
  radius sits below the LP's practical
  resolution for the registered violation
  criterion). Repaired by Amendment A1
  (SLSQP primary, polished; cutting planes
  retained as the rigorous upper bound)
  before any SOC deciding read.
- I-1072-2 (Arm 1 instrument, the
  significant one): the registered
  linearised-cone pose of knot 35's dust row
  measured as the convicted form (1062/1063):
  at m = 1 its step's true scale is 554.06x
  cap while satisfying the linearised cone
  exactly. The pose was replaced by
  Amendment A2 (exact dust row) before the
  arm's deciding reads; the linearised reads
  are preserved as
  `p1072_arm1_lincone_artefact.json` and are
  not quoted as frontier values anywhere in
  this memo.
- I-1072-3 (infrastructure): a VM restart
  killed the first Arm-1b run (log in /tmp,
  lost). One completed start's value (x1,
  zero start, -8506.383567400668) was
  recovered from the delivered log tail and
  reproduced by the rebuilt run at
  -8506.383567400591 (diff 8e-11,
  comparison-class). The rebuild used a
  verified single-point Jacobian (~25x
  faster) and incremental per-rung writes;
  no deciding read was lost.
- I-1072-4 (Arm 2 driver defects, both
  pre-read): the sigma chain first crashed
  on the out-of-span knot 28 (the knot-29
  point's interval is 28 by the model's own
  convention; its Hermite factor there is
  exactly 0 — verified — and the model's
  negative-index reads are annihilated by
  it), then on a (3,14)-into-(3,35)
  broadcasting defect in the cone Jacobian.
  Both fixed and re-run from the top; the
  spectrum and hunt of the crashed run were
  recomputed identically in the final run
  (spectrum values agree digit-for-digit).
- I-1072-5 (minor): one SLSQP start inside
  the crossings bisection returned
  success = False with a feasible polished
  point; rung values were taken from the
  best feasible start per the registration,
  and the start is recorded in the rung's
  tries.

## Records

`p1072_registration.md` (with Amendments A1,
A2), `p1072_controls.json`,
`p1072_arm1.json` + `p1072_arm1_steps.npz`
(the deciding price curve and its steps),
`p1072_arm1_lincone_artefact.json` +
`p1072_arm1_lincone_steps.npz` (the convicted
instrument's reads, artefact anatomy only),
`p1072_arm2.json` + `p1072_arm2_steps.npz`
(spectrum, hunt, gates, freed frontier,
diagnostic), `p1072_spend.jsonl`.
