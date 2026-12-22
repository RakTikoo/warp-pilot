# PHASE 1137 MEMO — THE B1 KILL-TEST:
# COEFFICIENT ANNIHILATION AT THE SMOOTH STRATUM

**VERDICT: B1-STOP.** The ladder halts at its
first rung: the recount guard degrades there,
and under the registered precedence
(registration S.2 — any degradation at any rung
is B1-STOP, regardless of the coefficient read)
the kill-test stops. The rung-1 certificate
itself is in-model — the response WAS tracking
the linear model when the guard stopped it.
The x10 question at B1 is not decided by this
phase: it is stopped, not failed. Rungs 2–5
were never read, and the coefficient genus does
not close (closure is B1-FAIL's clause, which
did not occur).

## 1. Entry controls (registration S.5)

All pass. EC-A1: the member spec equals the
banked member file (376 writes, 3 s_redesigns).
EC-B(i): the B1 baseline certificate through
the full uncached path reproduces 987's banked
cell per leg at diff 0.0, the decomposition
wrapper agrees with cell_certificate at
diff 0.0, and the full record (Lambda =
tau_3_Lrr = 124.23316547102235, floor_m =
-366.3800466848893, the complete tau
decomposition) equals 1133's banked baseline at
diff 0.0. EC-B(ii): the seeded difference reads
through 1133's code path reproduce 1133's
banked kappa for all four stencil-local writes
{100, 109, 118, 127} at diff 0.0 on every
quantity (lambda_term, sampled_m, B_m, floor_m,
sampled_D, B_D, floor_D), and w100's kappa at
delta = 0.2 reproduces 128.72941810137127
exactly. EC-B(iii): the invariance reads hold —
kappa(sampled_m) = kappa(floor_D) = 0.0 exactly
for all four writes. The step vector computed
from the primary records,
dlambda_full = (-0.8648662196635981,
+0.05653649295563597, +2.640406390361699e-05,
-1.6805788001082393e-04), cross-checks against
1133's rounded (-0.8649, +0.0565, +2.64e-05,
-1.68e-04) within 5e-4 on every component.

## 2. The ladder — rung 1 (the only rung read)

Scales: lambda_100 = 0.8, lambda_109 =
1.0130740435156842, lambda_118 =
1.0000061059302128, lambda_127 =
0.9999611366946038 (f = 0.23124963775067173
along the step). Full-path certificate,
wrapper == cell_certificate:

| quantity | measured | linear prediction | deviation |
|----------|----------|-------------------|-----------|
| tau_3_Lrr | 98.23873207047686 | 98.37717841040849 | 0.13845 (tol 1.24233) |
| tau_1_Lr | 98.23873146313242 | 98.37717780306397 | 0.13845 |
| B_m | 196.58355846051566 | 196.86056338337596 | 0.27700 (tol 2.48596) |
| floor_m | -314.36797639460093 | -314.6449813174612 | movement +52.012070290288364 from baseline |
| sampled_m | -117.78441793408527 | invariant | diff 0.0 exactly |

IN-MODEL on every clause of the registered
criterion. The twins tau_1/tau_3 stay locked
(their kappas agree to 3e-13 for w100:
128.72983358549774 / 128.72983358549746). The
D leg is bit-identical to baseline (sampled_D,
B_D, floor_D all unchanged — the stencil-local
writes do not touch it at this cell, as the
measured kappa(B_D) = 0.0 said). tau_SEC(m) is
unchanged at 58.89231365743546. At the edge of
the verified +-0.2 window, the smooth
coefficient's response tracks its linear model
to 0.11% of Lambda. Nothing in the rung-1
certificate resembles the doorway's kink.

## 3. The guard — the stop

The affected scope, computed mechanically from
the changed writes' supports
([12.444973929, 12.456973929] for all four), is
exactly the one banked radius irr:12.450973929,
read at both scopes on the rung-1 build
(exact_at_radius987, 965's uniform form):

| scope | nec | wec | sec | dec | n_bad | mp_bad | flagged |
|-------|-----|-----|-----|-----|-------|--------|---------|
| gate (beta = 0.1363) | +0.023439937171040093 | +0.023439937171040093 | +0.2634610720716175 | **-0.11347820929151009** | 0 -> 0 | 0 -> 0 | 0 -> 0 |
| beta1 (beta = 1.0) | +0.008543789816321423 | +0.008543789816321423 | +0.1561824462828092 | +0.02598353167093781 | 0 -> 0 | 0 -> 0 | 0 -> 0 |

(deltas of min_margins_f64 against 982's banked
recount rows.) The DEC key at the gate scope
falls 2.632792760609993 -> 2.519314551318483.
That is a degradation under the registered
guard form (every key must not decrease), so
the ladder halted and the verdict is B1-STOP.
Before the STOP was banked, the guard was
re-read in a fresh process (stage 2): every
delta and count reproduces the filed rung-1
guard at diff 0.0, both scopes. The stop rests
on a reproduced deciding read.

ANATOMY. The guard radius is the writes' own
centre — the single audit radius inside the
changed supports. The cell's own level is
exactly invariant under these writes (its
sample radii 12.42 / 12.44 / 12.46 all lie
outside the supports; kappa(sampled_m) = 0.0
is a theorem of the compact bump, and rung 1
confirms it at diff 0.0). But the recount at
r = 12.450973929 reads the field exactly where
the writes act, and there the DEC min-margin
over the 26 directions is a LEVEL the step
spends: stepping lambda_100 down by 0.2 (with
its min-norm companions) lowers the centre's
DEC level by 0.1135 at the gate scope even as
the cell's variation coefficient falls
in-model and the other three keys at the same
radius rise. This is the level/variation
coupling of 1113/1115 in a third seat: at B1 it
does not appear inside the cell (whose level is
structurally out of the writes' reach) but at
the audit radius the writes sit on, in the
guard. Two honest qualifiers, stated on the
record: nothing is anywhere near breaking at
that radius (the DEC min-margin after the step
is +2.519314551318483, n_bad 0, mp_bad 0 — the
member's registered-audit-set defence is intact
in every break sense), and the beta1 scope
passes outright. What binds is the guard's
registered no-key-decreases clause, applied as
registered — the same clause whose form
convicted nothing at any earlier address
because no earlier kill-test reached a guard
read. Whether that clause should be the
campaign's clause is a question for the parent
and any successor's registration; under THIS
registration it is the bar, and it stopped the
ladder at rung 1.

## 4. What is decided, and the named follow-up

DECIDED: (a) B1's coefficient is genuine and
its response tracks the linear model at the
first ladder rung (deviation 0.11% of Lambda at
the verified window's edge) — the smooth
stratum behaves as 1133's anatomy said it
should, in the one rung read. (b) The
unconstrained minimum-norm step is not
guard-admissible at B1: it spends the centre
radius's DEC level at the gate scope from the
first rung. NOT DECIDED: whether tau_3 reaches
Lambda/10 along the ladder (rungs 2–5 unread);
the genus stays open.

THE NAMED FOLLOW-UP (the failure rule's new
experiment): a GUARD-CONSTRAINED STEP at B1.
The centre radius's DEC response to the four
writes is measurable by the same difference
machinery (f64 radius reads at irr:12.450973929,
gate scope — screens-class cost, no refined);
adding that response as a non-decrease
constraint beside the tau_3 target turns the
step into a 4-variable, 2-constraint
minimum-norm problem of the same form as every
solve in this lineage. Whether a feasible
constrained step exists is itself the first
read of such a phase (if the DEC response is
dominated by w100 with the same sign structure
as kappa_L, the constraint prices the x10 fall
down; the rung-1 deltas give the scale: the
step must buy back +0.1135 of centre DEC per
0.2 of lambda_100 travel). The re-run ladder is
this phase's form entire (EC + 5 rungs +
deciding + adjacent), ~208 refined at this
phase's measured units if it completes. This
memo does not price the by-stratum campaign —
the charge prices it only on B1-PASS.

END STATE AND DECIDING CERTIFICATE: with no
guard-clean rung, the end state is the baseline
build (registration S.4) and the EC-B baseline
certificate serves as the deciding certificate
(Lambda = 124.23316547102235, floor_m =
-366.3800466848893, p1137_stage0.json). The
adjacent cell [12.46, 12.50], read at that end
state, matches 987's banked cell exactly
(wrapper agrees) — the locality control holds:
the writes' supports end at 12.456973929 and
nothing outside them moved.

Gate-69 clause (3) stands exactly as refused;
nothing in this phase touches the comb beyond
the B1 cell and its guard radius.

## 5. Spend and incidents

Audits 0 / 28; screens 2 / 13,000; refined
103 / 900 (stage 0: 61; rung 1: 21 + the
guard's 52 f64 points; stage 2: 21 + 52 f64
points). One append-only spend ledger
(p1137_spend.jsonl), mirrored after every
stage and rung; the cap guard read the
cumulative file inside every loop and before
every sweep.

Incident I-1137-1: the registration's budget
line estimated the guard at 26 screens per
radius read (a per-point unit); the lineage
plumbing (954's accounting,
p962_lib.charge_points) charges screens =
ceil(f64_points/100), so each stage's two
guard reads charged 1 screen. Totals are far
inside caps under either unit; no read was
affected.

Deliverables: p1137_registration.md,
p1137_stage0.json, p1137_rung1.json,
p1137_stage2.json, p1137_verdict.json, this
memo, p1137_spend.jsonl; work/ carries the
phase library and stage scripts. No other
phase's records were touched; the ledger was
not appended by this phase.
