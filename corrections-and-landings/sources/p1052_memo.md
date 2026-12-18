# Phase 1052 — THE SCALES INSIDE THE
STEP: MEMO

Charged at ledger entry 2121 (1051's T3),
a STAGE-0 KILL-TEST under the Intake-62
discipline, STAGED (stage B spends only
on a stage-A gate pass). Registration:
p1052_registration.md (+ Amendment A1).
Verdict: U3 (p1052_verdict.md).

## Entry controls — ALL PASS (3,308
screens)

(a) The construction sweep through
sweep47 (engine at the state's SREQ_R):
field-for-field against 1051's deciding
sweep — interval E_sigma
0.9967585646309681, E_phi
3.9226807970262207e-11, E_psi 0.0
EXACTLY, max knot 8.268390662985281e-12,
scale_bad FALSE, worst margin
-26179.642468988004, n_bad 24, eom_bad
15, all Type-I, per-knot scales to
<= 1e-9 (all diffs 0.0 on the headline
fields). Measured sweep47 cost: 500
screens (the pre-sweep guard's unit).
(b) The pass-0 holds from the same
sweep: resids -6.920808370836085e-11 /
-1.1066914051838239e-10 /
-5.361746602261519e-10 /
+5.589306795172888e-12 at 31/32/33/34 —
1051's corrector record to all digits.
(c) D1's displaced fixed point rebuilt
(the 1046-genus LP at rho = 0.25 with
the dust rows): t_star
0.2844360338003242, dv_max
0.2178347787211388 (digit-exact);
displaced pre-corrector scales
0.5297634980735922 / 0.5269956057029165
/ 4.828974256046711 / 0.5457529854492887;
the verbatim corrector (3 passes, a
reproduction read) fixes at
0.5491508595055558 / 0.5487098313896048
/ 4.829362821288588 / 0.5548849374554582
— deficits below the levels 0.02874 /
0.02771 / -2.7e-11 / 0.03492. All
within the registered tolerances.

## Stage A — the motion with the holds
inside

Warm start: the construction state. The
LP at each iteration: 1046's exact
interval sigma numerators (18 rows),
the four scale rows as EQUALITIES
(probe_grads components [3], [4] at each
held knot — the (z[8], z[9]) gradient
with z[10] slaved; rhs = level minus
the current TRUE scale, re-linearised
every iteration), 1051's dust rows
verbatim, rho ladder 0.25 halving on
rejection. The corrector was never
applied. Acceptance by true sweep
(strict floor improvement; phi/psi/
knot at bar; scale_bad FALSE; dust in
caps; held residuals within the 2e-3
motion band).

THE EXCHANGE-RATE RECORD (per
iteration, at rho = 0.25; pure algebra):

 it   t*_free    t*_eq     true floor
  1   0.284436   0.976897  0.996759 ->
                             0.996695
  2   0.283815   0.990816     -> 0.996677
  3   0.283816   0.990801     -> 0.996658
  4   0.283816   0.990801     -> 0.996640
  5   0.283816   0.990801     -> 0.996621
  6   0.283816   0.990801     -> 0.996602
  7   0.283817   0.990801     -> 0.996584
  8   0.785005   0.990800   all trials
                             rejected

Every trial at iterations 1-7 was the
opening-rho trial, accepted. The
equality LP is feasible at every rho
tried (status 0 throughout) — this is
not an infeasibility death.

THE HOLDS ARE EXACT. True held-scale
residuals after the accepted steps:
<= 8.2e-07 after step 1 (31: -7.1e-07,
32: -8.2e-07, 33: +1e-08, 34: -8e-08),
and at the final state {31: 0.0, 32:
-6.7e-15, 33: +2.9e-09, 34: -6.7e-16} —
ALL FOUR LEVELS HELD AT CORRECTOR
TOLERANCE (the gate's 1e-9-relative
clause PASSES) with no corrector
application anywhere in stage A.
1051's coupling is cured: the steps do
not spend the scales at all.

THE MOTION CRAWLS. Seven accepted
steps bought 1.7477e-04 of true floor
in total (0.9967585646309681 ->
0.9965837941000043), at a constant
~1.86e-05 per step — against a
linearised promise of ~9.2e-03 per
step at iterations 2-7 (the equality
steps are tangent to the floor's level
sets; their true action is
second-order). The distance remaining
to bar is 0.9956: ~5.3e4 further steps
of this form. The final state's other
clauses are all intact (phi 3.92e-11,
psi 0.0, knot rows 8.27e-12, scale_bad
FALSE, dust in caps, all Type-I, worst
margin -25,596.9); eom_bad rose 15 ->
18 (the crawl redistributed sigma debt
over more interval points while
lowering the max slightly). The gate
fails on sigma_at_bar ALONE.

THE DEATH (iteration 8): all four
trials (rho = 0.25 / 0.125 / 0.0625 /
0.03125) rejected on scale_bad — knot
30's scale at 3.047197925357805e-06
against its cap 2.4621969218459916e-06
(2 x SREQ_R) on the trial sweeps. The
accepted steps had grown knot 30's
scale monotonically (1.94e-07 ->
1.53e-06 over iterations 1-7; knot 35
sat at ~1.353e-06, its SREQ value).
The LP's dust row for knot 30 was
satisfied LINEARLY at every step (its
rhs at iteration 8 was already
negative — the row asked for a
decrease) while the TRUE scale grew:
the linearised dust row is blind to
the quadratic growth of a near-vacuum
knot's scale — 1047's banked anatomy,
recurring inside this motion. (Trial 3
also shows knot 35's scale at
1.11e-03 — the same quadratic growth
at the small-rho vertex.) The crawl
was already the verdict; the cap is
where it stopped.

## Diagnostic D1 (Amendment A1; not a
deciding read) — p1052_diag.json

Iteration 1's two steps decomposed at
the construction state. The free step
reproduces digit-exact (t*
0.2844360338003242, dv_max
0.2178347787211388); the equality step:
t* 0.9768969273399369, dv_max
0.003994702506928788 — 55x smaller in
amplitude; its linearised equality
residuals ~1e-20.

PER-KNOT (dv = (dz[8], dz[9])):
 free step: 31: (+0.2167, +0.0016);
   32: (+0.2178, -0.0022); 33:
   (+0.1056, -0.0100); 34: (+0.1898,
   +0.0004); dust 35: (+0.1067, 0.0);
   dust 30: (0, 0).
 equality step: 31: (+0.0024,
   +0.00156); 32: (+0.00261, +0.0017);
   33: (-0.00399, -0.00039); 34:
   (+0.00068, +0.00044); dust 35:
   (-0.00392, +0.00003).
 scale gradients (g8, g9): 31:
   (-0.2821, +0.4322); 32: (-0.2822,
   +0.4328); 33: (-0.0022, +0.0228);
   34: (-0.2847, +0.4361).
 free step's linearised spends
   g.dv_free: -0.0604 / -0.0624 /
   -0.00047 / -0.0538 — against 1051
   D1's TRUE spends -0.0481 / -0.0494
   / -0.00039 / -0.0440: same sign,
   same scale (the linearisation
   overstates by ~25%) — THE LP's
   SCALE ROWS ARE THE TRUE ROWS.
 free step's dv split at the held
   knots (scale-parallel / scale-
   neutral norms): 31: 0.1171 /
   0.1823; 32: 0.1208 / 0.1813; 33:
   0.0203 / 0.1041; 34: 0.1034 /
   0.1592.

THE MECHANISM, at the strength the
record supports: the free step is
almost purely a COMMON dz[8] MOVE
(+0.19..+0.22 at every held knot) —
z[8] is the coordinate that cleans the
interval sigma rows, and the scale at
each of knots 31/32/34 carries dz[8]
derivative -0.28: the same coordinate
carries both. The equality confines
each held knot to its scale-neutral
line (dz[9] = 0.653 dz[8] at 31/32/34;
the equality step's per-knot ratios
match), and along those lines the
interval rows buy almost nothing —
the LP's own optimum under the
equalities is a 0.004-amplitude step
promising 0.977, and truly delivering
~2e-05 of floor per iteration. Knot
33 is the exception that proves the
reading: its scale is chi-carried
(|g| = 0.023), its equality is nearly
free, and the free step spends
essentially nothing there (-0.0004).

## The statement at its exact strength

(1) The scale equalities inside the
step HOLD PERFECTLY: no corrector, no
spend — the end state carries all
four levels at corrector tolerance.
1051's motion+corrector coupling is
cured as a coupling.
(2) The equalities FLOOR THE SIGMA
ROWS: at rho = 0.25 the step's
promised floor falls from 0.2844
(free) to 0.9769 (equality), and to
0.9908 stationary at iterations 2-8;
the true exchange rate is ~1.9e-05
of floor per full-rho step — holding
the scales and cleaning interval
sigma are, in this window and this
coordinate genus, nearly the same
motion with opposite signs. The gate
is unreachable in this genus (~5.3e4
steps at the measured rate), and the
motion's registered death is the
dust cap at knot 30 (1047's quadratic
blindness), not the crawl alone.
(3) The margin trade remains
untested — its premise has now failed
on an ELEVENTH distinct anatomy, the
first at a start whose scales are
held exactly by construction AND by
the motion itself; the single unmet
clause is interval sigma, whose
cleaning coordinate is the scale
coordinate. NOT decided: a step genus
carrying the chi coordinates inside
the LP (holding the scale with chi
while sigma moves — the corrector's
pairing posed as equalities over
(z[5]..z[9]); 1047's shared-max
caution applies, a per-sector-capped
form is untested); interval sigma
posed AT CONSTRUCTION (the genus
that solved phi, psi and the scales
in this window); the margin LP at
any start. The stage-A end state is
saved (p1052_stageA_state.npz), NOT
banked as a window: the gate failed.

## Spend

12,174 / 25,000 screens on the
append-only file (stage 0: 3,308;
stage A: 8,042; diagnostic D1: 824),
0 audits, 0 refined; stage B: 0 (no
gate pass, as staged). Amendment A1
(diagnostic D1) on the registration's
face, registered before its run. No
incidents. No ledger append made.

## Deliverables

p1052_registration.md (+ Amendment
A1) · p1052_stage0.json ·
p1052_motion.json · p1052_stageA.json
· p1052_stageA_state.npz (the end
state — NOT a banked window) ·
p1052_diag.json · p1052_spend.jsonl ·
this memo · p1052_verdict.md.
