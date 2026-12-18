# Phase 1041 — THE MARGIN-FIRST WINDOW: MEMO

Charge: ledger entry 2108 (1037's W3), a stage-0
kill-test under the Intake-62 discipline.
Registration: results/p1041_registration.md
(written before any deciding computation).
Machinery: 1037's window form copied with phase
paths (work/p1041_lib.py, p1041_engine.py,
p1041_windows.py — caps 25,000 / 50 / 5,000 and the
kill sub-cap guard added), the banked analytic
Jacobian (1028's J_an, assemble_J and coeffs), the
scale gradients by 1033's provider method, the
family targets read from 1028's banked record by
the lib's own asserts. Formulation: the registered
successive-linearisation max-min LP (scipy
linprog / HiGHS).

## Stage 0 — entry controls (3,349 / 10,000 screens)

(a) W-B joint sigma floor 0.0003247627038351908,
rel diff 0.0. (b) Stacked hard-scale floor
6.904789296069733e-05, rel diff 0.0. (c) The warm
verify matches 1037 SS2's record field-for-field
(bad 15, eom_bad 14, scale_bad, worst margin
−96,329.33042951353 at r = 4.694196271567792,
max EOM ratio 1.0000000000000002, the seven scale
ratios). (d) assemble_J at the warm start equals
the banked J_AN on the window rows at max diff
0.0, counter cost 0. (e) Hinge census: all 25 span
points Type-I at warm; hinge = true min margin
everywhere; the six worst: −96,329.33 (the
interval-33 point at offset 0.69098,
r = 4.694196271567792), −67,124.28, −35,668.6,
−35,591.26, −26,823.12, −18,869.98; best +2.80. Cost probes:
one floored_den sweep 2,035 screens; 12 point_reads
108 (9 per read). Stage 0 PASSED.

## The kill-test — attempt 1 and the infeasibility

Warm feasibility record (constraint form): ν =
1000.0 (ν_eom 1000.0, ν_scale 500.0, ν_dust 0.0),
worst hinge −96,329.33.

The first assembly (EOM rows analytic / A1-frozen
denominators, scale rows by the provider FD,
margin rows by FD in point jets through the
Hermite chain) and the LP: **the equality-sense LP
is infeasible; the registered band fallback is
infeasible; the whole registered frontier grid is
infeasible** (ε ∈ {1e-3…1e-1} at equality scales;
δ ∈ {2e-3, 1e-2, 5e-2} at ε = 1e-3). With t free,
the margin rows cannot infeasibilise the LP — the
failure is in the hard rows, before margins bind.
No duals exist; the registered shadow-price
verification could not run. Attempts 2–3 (the
continuation) never posed a step. This is
incident I-1041-1's branch: the phase pivoted to
the decomposition the charge's KILL form requires.

## The decomposition (diag 1 — pure LP algebra)

Re-assembled EOM + scale rows at warm through the
same paths and SAVED them (p1041_assembly_warm.npz;
the margin rows, irrelevant to feasibility, were
not re-assembled). Warm jets sit at no bound
(0 at lo, 0 at hi). Tests (HiGHS status):
F1 registered (ρ = 0.5, eq) infeasible;
F2 full-bounds eq infeasible; F3 full-bounds band
infeasible at δ = 2e-3, 1e-2, 5e-2; **F4 EOM-only
feasible at ρ = 0.5 and at full bounds; F5
scales-only infeasible at ρ = 0.5 and at full
bounds.** Chebyshev joint floor u\* = 0.9619240861
at both ρ = 0.5 and full bounds. ε_min with scales
exact: infeasible (the eps-variable LP itself has
no solution — the equalities alone fail).
δ_min at ε = 1e-3, full bounds: 1.0071412905. The
stacked lstsq step from this assembly: max
residual 6.9048e-5 (1037's floor, third
reproduction) with largest component 35.9× WIDTH
(71.8× the half-width clip) — the floor's step
lives outside the admissible jet box.

## The decomposition (diag 2 — reachability, frontier, probe)

Per-knot linear reachability over the admissible
box (each scale row touches only its own knot's
11 jets): knot 31 needs +5.138, reaches +0.383
(‖g‖ 0.134; top component c10, g = 0.1125, room
1.3); knot 32 needs +4.989, reaches +1.002
(‖g‖ 0.276); knot 34 needs +4.961, reaches
+1.001 (‖g‖ 0.275); knot 33 needs −0.0019,
reaches ±10.7 / −28.5 (‖g‖ 10.73, top component
c5, g = −10.20) — feasible alone. Dust knots 30 /
35 feasible alone (their caps are slack); 29 is
frozen and slack. ε_min(δ) at full bounds:
infeasible for δ ∈ {0.05, 0.1, 0.3, 0.5, 0.9} at
any ε; δ = 1.0 → ε_min 0.1527616601; δ = 1.0072
→ ε_min 2.2939e-4 (consistent with δ_min above).

The nonlinear probe (coordinate ascent on the
true scale over the knot's own jet box; 3 starts:
warm, box centre, random; 14 sweeps, step halving;
charged, mirrored, kill-guarded): **knot 31
completed — max scale found 1.319795828856832×
target** (target 5.138397736051676). The probe
was stopped by the kill-cap guard during knot 32
(I-1041-3); knots 32 / 34 / 33 were not measured.

## Incidents

- **I-1041-1 (the assembly was not saved):**
  p1041_kill.py did not persist its first
  assembly; the decomposition required a
  re-assembly of the EOM + scale rows through the
  same paths (deterministic; the stage-0 controls
  pin the paths at rel diff 0.0). The re-assembly
  was charged through the counter only (linear
  reads, 1037 SS1 precedent; no new nonlinear
  iteration was posed) and the arrays are banked
  at p1041_assembly_warm.npz. The margin FD
  assembly was not repeated (it cannot affect
  feasibility).
- **I-1041-2 (diag2's dump lost):** the probe's
  kill-guard stop killed p1041_diag2.py before
  its JSON dump; the reachability and frontier
  blocks survive verbatim in results/diag2.log
  and are transcribed into p1041_diag2.json with
  the disclosure on its face (1037's I-1037-1
  precedent). Knot 31's probe ratio survives in
  the log; its argmax jets do not.
- **I-1041-3 (kill subtotal 15,045 vs the 15,000
  sub-cap):** the probe loop mirrored (enforce=
  False) before calling the kill guard, so the
  crossing sweep's mirror landed one sweep before
  the guard read it: the mirrored kill subtotal
  is 15,045, 45 screens (0.3%) over the sub-cap,
  with the guard tripping on the projection at
  the same sweep. The phase total (18,394 /
  25,000) was never approached. The cap system
  otherwise held: the run stopped inside the
  loop, no bank existed to lose.

## Spend

Stage 0: 3,349 / 10,000. Kill-test: 15,045 /
15,000 (I-1041-3): warm record + assembly 5,991
(incl. the 2,035 manual iteration charge),
diag 1 1,031 (counter only), diag 2 8,023 —
of which the knot-31 probe 5,852 (42 sweep
mirrors, 3 starts × 14 sweeps) and the
interrupted knot-32 probe 2,171; the
reachability + frontier reads are algebra on
the saved assembly and cost no counter. Total
18,394 / 25,000 screens, 0 audits, 0 refined —
inside the phase cap. The unspent remainder is
not carried anywhere.

## Deliverables

p1041_registration.md · p1041_stage0.json ·
p1041_kill_partial.json · p1041_kill.json ·
p1041_diag.json · p1041_diag2.json ·
p1041_assembly_warm.npz · p1041_verdict.md ·
p1041_spend.jsonl · kill.log · diag.log ·
diag2.log. Banks: none. No ledger append made.
