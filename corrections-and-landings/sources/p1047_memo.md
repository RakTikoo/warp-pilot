# Phase 1047 — THE ALL-SECTOR GATE: MEMO

Charged at ledger entry 2116 (1046's G2), a
STAGE-0 KILL-TEST under the Intake-62
discipline, STAGED (stage B spends only on a
gate pass). Registration:
p1047_registration.md (+ Amendment A1).

## Entry controls — ALL PASS (1,110 screens)

(a) 1046's banked state through this phase's
sweep47 (engine at SREQ_L), field-for-field:
interval E_sigma floor 3.660843208375362e-06;
max knot ratio 2.465252306637953e-11;
scale_bad FALSE; interval E_phi max
1.0000000000000002; interval E_psi max
0.5003314118677373; worst hinge margin
-327,485.04480332066. (b) The sector anatomy
on 1046's saved assembly, replicated exactly:
{phi}+{scales} status 2, {psi}+{scales} 0,
{sigma}+{scales} 0, all+scales 2, at rho = 0.5
and 1.0. (c)(i) The closed-form interval
numerators vs the sweep's read_at E values:
max G1-style violation ratio 1.41e-08 (interval)
and 1.11e-09 (knots). (c)(ii) AS AMENDED (A1):
FD vs the analytic chain-rule gradients —
phi/psi interval blocks at h = 1e-4: max
reldiff 2.68e-07; knot blocks 4.50e-13; sigma
block at h = 1e-6: 1.69e-09. The analytic
gradient machinery is verified end-to-end.

Incident I-1047-2 (Amendment A1, registered
before any deciding computation): control
(c)(ii) as first registered (FD at h = 1e-6
against analytic, gate 1e-6) FAILED on the FD
side — the interval phi numerators reach
|num| ~ 5.0e5 at the banked state, so FD
roundoff ~ eps.|num|/h gave reldiff 2.2e-5.
The h-ladder (1e-5: 2.2e-6; 1e-4: 2.7e-7;
1e-3: 2.8e-8) confirmed the diagnosis; the
motion's gradients were re-posed as the
analytic chain-rule gradients (1028's
point_jac through the Hermite chain, the
z[10]-slaving chain term on z[9]), FD demoted
to the cross-check. The genus — successive
linearisation on the exact rows, LP proposals,
corrector, true-sweep acceptance — is
unchanged.

## Stage A — the motion stalls at iteration 1

Warm start: 1046's banked state (joint floor
1.0000000000000002; phi 1.0000000000000002,
psi 0.5003314118677373, sigma
3.660843208375362e-06). Motion coordinates:
42 = (z[0:5] + (z[8], z[9])) x knots {30..35},
z[10] slaved; chi z[5:8] out (exactly E-invariant).
Four trials ran; none was accepted; the motion
ended by the registered stall rule.

- Trial 0 (rho = 0.25): LP floor 0.942134
  (dv_max 0.25, dv_norm 0.980) -> REJECTED BY
  THE CORRECTOR at knot 31 (resid -0.0022295,
  ok=False; knots 32/33/34 exact). The LP's
  linearised scale equality at 31 was met by
  construction; the true scale after the step
  missed by 0.075% of level, beyond the
  corrector's 5-iteration Newton reach. At
  rho <= 0.125 the corrector held every round
  (residuals <= 3.3e-9): the corrector's reach
  at knot 31 caps this genus at rho ~ 0.125.
- Trial 1 (rho = 0.125): LP floor 0.971038 ->
  corrector exact -> TRUE joint floor
  1.0000000000000002 (phi 1.0000000000000002,
  psi 0.5000305184509568, sigma
  0.503609366130576), knot max 0.9710380926740774,
  scale_bad TRUE (dust knot 35 at 0.022236).
  REJECTED (no improvement).
- Trial 2 (rho = 0.0625): LP 0.985519 ->
  true joint 1.0000000000000002 (phi same,
  psi 0.5003313020832373, sigma
  0.5006675861509081), knot max 0.985518896239687,
  dust 35 at 0.005466. REJECTED.
- Trial 3 (rho = 0.03125): LP 0.992759 ->
  true joint 1.0000000000000002 (phi same,
  psi 0.5003313690963757, sigma
  0.5009680395415398), knot max 0.9927593166289922,
  dust 35 at 0.001386. REJECTED.

The knot rows followed the LP to 2.5e-8
(trial 1: max_knot 0.9710380926740774 vs LP
t* 0.9710381175180072) — the instrument and
the linearisation are exact where the rows
are well-posed. The failure is in the
interval rows' structure (below).

## The anatomy (p1047_diag.py, mirrored)

D2 — NUMERATOR/DENOMINATOR TRACKING (trial 1
rebuilt exactly; the corrector held). At the
start's top interval phi points the numerators
moved EXACTLY as the exact linear model
predicted (num_true == num_pred to ~1e-10
relative: -144,641.30 -> -140,452.16;
-345.77 -> -335.76; +149,081.24 -> +144,763.56;
+483,542.95 -> +454,235.02) — and the ratios
did not move at all, because at these points
Esc_phi == |E_phi| to ~1e-13 relative, before
and after the step. The component read
(p994_lib.eom_residuals' own parts) names it:
at r = 4.682097463477297 the phi jets are
(phi0, phi1, phi2) = (-2.064, +538.7,
+1.444e+05); the mass term A = (m^2+xi.R).phi0
= -0.516; box_p = +144,641; tr_eta(H_p) =
-144,641 = -box_p (to the printed digits).
So E_phi = A - box_p with |A| ~ 0.5 against
|box_p| ~ 1e5, and sc_phi = |A| + |tr_eta(H_p)|
= |A| + |box_p|: THE FLOORED RATIO IS
|box_p - A| / (|box_p| + |A|) = 1 - O(1e-5)
AT ANY STATE WITH LARGE INTERVAL phi2 JETS —
a pure direction quantity. It can fall only
when box_p is cancelled toward A ~ O(1): a
~1e5-fold reduction of the numerators (to
O(1), where the A1 floor 1e-4(1+scale) ~ 20-70
takes over the denominator), i.e. the phi box
equation SOLVED at the interval points, not
shrunk. Amplitude motions — the frozen-
denominator LP's cheapest descent — are
exactly the motions this ratio is invariant
under (1044's law, now measured in the phi
sector with its mechanism exposed).

D1 — THE LP ANATOMY (pure algebra at the
start): the registered LP floors at
0.942 / 0.886 / 0.783 (rho = 0.25 / 0.5 / 1.0);
without the scale equalities 0.917 / 0.833 /
0.667 (the scales cost the proposal ~0.03-0.12
— NOT its binder); without the dust rows,
identical to the full set (the dust rows do
not bind the LP). Per-sector objectives under
the full constraint set at rho = 0.25:
phi-only 0.9420438660689605 (== the joint
floor — THE PHI ROWS ARE THE LP's BINDER),
psi-only 0.0, sigma-only 0.0. At the full jet
box, EOM-only: phi-only 0.6666257855034406,
psi-only 0.0, sigma-only 0.0. The phi rows are
EXACTLY LINEAR in the phi jets and EXACTLY
DECOUPLED from the other sectors (1028's
closed forms), so the phi-only floor is an
exact reachable-range fact, not a solver
artefact: WITHIN THE LINEAGE JET BOUNDS, NO
PHI-JET MOTION FROM THIS START REDUCES THE
INTERVAL PHI NUMERATORS BELOW 0.667x THEIR
START MAGNITUDES — against the ~1e-5-1e-6x
the gate requires. A five-to-six-order range
shortfall, measured on a linear system.

PSI — PARTIAL CO-MOTION: at its top point
(r = 4.655635469344279) the numerator fell
7.0x exactly as predicted (-10.503 -> -1.481)
but sc_psi fell 7.1x with it (20.993 -> 2.959:
sc_psi = |E_psi| + |psi2| + |psi1|/r, and the
step shrank the psi jets' amplitudes too), so
the ratio improved only 0.5003 -> 0.3805 at
that point and the sector max stayed ~0.500.
The psi rows respond to direction change but
their denominator chases amplitude.

SIGMA — SPENT BY THE JOINT STEPS: the start's
3.66e-06 cleanliness is a delicate cancellation
the joint objective does not protect: at the
tracked point (r = 4.682097463477297) the LP
model predicted numerator -17.74 (den 25.5)
for trial 1; the TRUE numerator is +144.62
(true ratio 0.5036, Esc 287.17). The
phi/psi-driven displacement breaks the sigma
cancellation beyond the linearisation's
validity at these gradient scales (~1e5), and
every swept trial read sigma ~ 0.50. (The
corrector's residuals were <= 3.3e-9 in those
trials — this is the motion step itself, not
the corrector.) A joint LP that minimises the
shared max t has no reason to preserve a
sector sitting at 1e-6; a successor posing
per-sector caps (t_sigma held at bar inside
the proposal) is the design fix, noted for
the record — it does not rescue this gate,
whose binder is phi's range.

DUST KNOT 35 — THE QUADRATIC ROW: its true
scale after the steps read 0.022236 /
0.005466 / 0.001386 at rho = 0.125 / 0.0625 /
0.03125 against a cap of 2.706e-06 — overruns
of 8,210x / 2,022x / 513x, successive ratios
4.06 / 3.94: QUADRATIC in rho. The scale at a
near-vacuum knot (its start scale is
1.5e-11, its own-jet gradient ~1e-4) grows at
second order under the joined profile's
motion; the LP's linearised dust row is
blind to it — 1041's norm-at-its-zero
degeneracy, at a dust knot. Every swept trial
therefore also carried scale_bad TRUE:
even a floor-improving step would have failed
the gate's scale clause at these trust radii.
(Knot 30's dust scale stayed at ~2.6e-8,
under its cap.)

## Stage B — never ran (the staged discipline)

The gate did not pass; the margin LP spent 0,
as charged. 1037's margin trade remains
untested: it is now priced behind an
all-sector-clean start that this window form
cannot produce (below).

## Spend

8,622 / 30,000 screens on the append-only file
(stage 0: 1,110; stage A: 5,126; diagnostics:
2,386), 0 audits, 0 refined — inside the hard
cap, the guard inside the loop and before
every sweep throughout. Incident I-1047-1:
two early diagnostic printouts (the per-point
Esc table and its first, crashed attempt) ran
in throwaway processes that exited without
mirroring their counter deltas — an estimated
<= 250 screens unmirrored (the I-1043-1
genus); every deciding and anatomy read after
them ran mirrored in-phase. True total
<= ~8,900 either way. No other incidents.

## Deliverables

p1047_registration.md (+ Amendment A1) ·
p1047_stage0.json · p1047_motion.json ·
p1047_stageA.json · p1047_best_motion.npz
(the start state — no step improved on it) ·
p1047_diag.json · p1047_spend.jsonl · this
memo · p1047_verdict.md. No window banked;
no stage-B record (by design). No ledger
append made.
