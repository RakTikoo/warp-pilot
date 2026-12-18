# Phase 1073 memo — THE JOINT POSE

Charged at ledger entry 2143 as a stage-0 kill-test
under the Intake-62 discipline (caps 12,000 screens
+ 2,000 refined). Registration:
`p1073_registration.md`. Records:
`p1073_stage0.json` (the entry controls; the
stage-A anatomy never ran — the controls gate it),
`p1073_spend.jsonl` (mirrors: stage0_controls,
close_controls_stop). Verdict: **STOPPED AT THE
ENTRY CONTROLS (EC-E)** — `p1073_verdict.md`. No
J-verdict is issued; the solve never ran.

## 1. What was asked

From 1065's banked ZONE-G state, pose JOINTLY:
(i) the D3n signal rows, (ii) 1069's flatness rows
at W_F = 10, (iii) a sampled-minimum hinge holding
sampled_D >= 1e-08 at cells 4/5, (iv) m-guard rows
(1064's repaired pricing) on the m legs of cells
3/4/5/6 — the guards aimed at 1069's plateau,
whose best bound (B_D 2.87e-09) sat behind 4
undefined m legs on the AD chain. Kill question
(J1/J2/J3): can a defined state hold the sampled
minimum up while flattening, without buying the
D side by undefined-ing the m side?

## 2. Entry controls (p1073_stage0.json)

- EC-A (REPRODUCTION, uncharged): spec_at(x_bank)
  equals phase1065/results/p1065_spec_ZONE-G.json
  exactly (parsed-JSON equality). PASS.
- EC-B (REPRODUCTION, diff 0.0): the banked true
  read reproduced EXACTLY through that_mp987,
  every field (n_cells 10, n_certified 0,
  n_undefined 0, floors -1.1818589409791715 /
  -9.016580530224403e-09), and the per-cell legs
  at cells 4/5 exact (sampled_D
  1.1276939952568848e-11 / 1.1276939952831672e-11;
  B_D cell 4 9.02785747017672e-09; ratio_D
  800.5591506337856 from the read's own
  sampled/B). PASS.
- EC-D (COMPARISON, registered bars): 1069's
  run-2 eval-4 state (x verified equal to
  p1069_run_r2.json history[4].x before the read)
  reproduced through this phase's copied path:
  floor_D_finite -2.8329140947591854e-09,
  floor_proper -1.2398442310421662, ratio_D_true
  2320.9191481625653, cells 4/5 sampled_D
  1.2211262176972413e-12 / 1.2211262177257183e-12
  — digit-identical to 1069's banked true read,
  stronger than every bar. PASS. The
  defined-state side of 1069's record is
  route-consistent.
- EC-E (COMPARISON, registered bars): 1069's
  run-2 plateau state (x verified equal to
  history[59].x; AD record: 4 undefined legs,
  the m legs of cells 3/4/5/6; floor_D
  -2.864536737365389e-09; floor_m_finite
  -0.5171921964647723; floor_proper -inf) read
  through that_mp987. **FAIL** — section 3.
- EC-F (spend plumbing): the six foreign spend
  files (1056/1061/1064/1065/1067/1069)
  byte-identical before and after the controls;
  this phase's own file advanced by exactly
  549 refined / 0 screens (3 x 183). PASS.

## 3. The EC-E discrepancy, in full

True read at the plateau state (that_mp987,
deciding): n_cells 10, n_certified 0,
n_undefined_cell_legs **0**, floor_finite =
floor_proper = floor_m_finite =
**-0.77763672037534**, floor_D_finite =
**-2.869365817517486e-09**.

Per-cell, true route against the AD chain
(1069's p1069_anatomy.json):

- D legs agree everywhere. Cell 4: sampled
  6.44052841329643e-12 (true) vs
  6.440531294469591e-12 (AD); floor
  -2.8693658175174606e-09 vs
  -2.864536737365389e-09. Cell 5 likewise.
  Zone floor_D: -2.869365817517486e-09 vs
  -2.864536737365389e-09, Delta 4.8e-12, inside
  EC-E's 1e-10 bar. B_D at cells 4/5 (true):
  2.875806345930757e-09 / 2.8758063459309326e-09.
- m legs at cells 0/1/2/7/8/9 are defined on
  both routes and agree (cell 2 floor:
  -0.5172095567159076 true vs
  -0.5171921964647723 AD).
- m legs at cells 3/4/5/6: AD — sampled/B/floor
  None (undefined). TRUE — fully defined:
  cell 3 sampled -0.18496434926624505,
  B 0.5022753293992044, floor
  -0.6872396786654494; cell 4 sampled
  -0.1998192496770533, B 0.5778174706982423,
  floor -0.7776367203752956; cell 5 floor
  -0.77763672037534; cell 6 floor
  -0.6872396786654426. The true zone m minimum
  (-0.77763672037534) is set at cells 4/5 —
  inside the band the AD chain reports as
  undefined — and lies BELOW the AD chain's
  floor_m_finite (-0.5171921964647723, the min
  over its six defined cells), which is why
  EC-E's floor_m bar fails too (Delta 0.2604
  against a 1e-04 bar): the AD minimum was
  taken over a censored set.

The reading: the AD chain's margin quantity (mm)
does not exist at some grid points of the
equatorial cells at this state — the f64-side
margin machinery returns None at hairline points
— while the mp route classifies those points
Type-I and returns finite margins. This is the
hairline split 1061 measured (the f64 flag
disagrees with the D3n criterion inside
|D3n| <= E_D3n; the mp flag tracks the D3n sign
at every one of 183 + 97 paired reads, 1065 V4)
and entry 2134's standing rule (at hairline
|D3n| the D3n sign on the mp route is the
deciding read, never the f64 surrogate's flag),
now shown to bite the surrogate's DEFINEDNESS
COUNT, not only its classification flag: a leg
whose points are hairline-Type-I on the deciding
route can read as undefined on the surrogate.
1069's fact (3) — "the plateau is fenced by the
m legs of cells 3-6" — is correct as a statement
about the AD chain and false as a statement
about the state on the deciding route. Its facts
(1) (flatness is achievable; B follows it) and
(2) (the defined-state trade at eval 4) are
untouched: EC-D reproduced eval 4 digit-exact,
and the D-side numbers at the plateau itself
agree across routes to 4.8e-12.

## 4. What this does to the charge's premises

The MGUARD rows were priced against a fence that,
on the deciding route, is not there. The guard's
target phenomenon — the walk trading equatorial
points below D3n = 0 to buy flatness (1069
section 6) — conflated two different events on
the AD chain: points going D3n-negative (a true
illegality, which the SIG rows price) and points
whose f64 margin ceases to exist while their
D3n stays positive (a surrogate artefact, which
no row should price as illegality). At the
plateau the second event is what happened: the
state's D3n profile at cells 4/5 reads
sampled_D +6.44e-12 (positive), and its true
read is legal everywhere.

The joint pose's other clauses are UNTESTED, not
falsified. At the plateau, on the true route:
sampled_D at cells 4/5 = 6.44052841329643e-12 /
6.440528413446472e-12 (~3 orders below the SAMP
target 1e-08); ratio_D = B_D/sampled_D =
446.5 (cell 4) against the start's 800.56 — the
ratio DID fall ~1.8x at the flattest state, on
the deciding route, at a fully defined state;
floor_D -2.869e-09 is the best D floor in the
zone's record at any state, defined or not
(1067's -5.63e-09 defined / 1069 eval 4's
-2.83e-09 defined are both worse). The open
question the charge posed — the amplitude — is
exactly as open as before, but the ground has
moved: the best current state of the zone is
the plateau, not the bank.

A fact the parent should weigh separately from
this phase's verdict: on the deciding route the
plateau state Pareto-dominates 1065's bank
(floor_D Delta +6.147214612706917e-09 = 6.1x the
1e-09 material bar; floor_proper Delta
+0.4042222206041315 = 8.1x the 0.05 material
bar; 0 undefined legs). Under the lineage's
pure-Pareto banking rule it would bank. This
phase does NOT bank it: the state entered as a
comparison control, not under the registered
true-read list, and a banking decision taken
off-registration — on a state whose surrogate
record disagrees with its true read about
definedness itself — is precisely the kind of
step the registration discipline exists to route
through a successor's own controls. 1065's bank
stands as the zone's banked state.

## 5. Why the phase stops here

The registration's control clause, written
before any charged read: "A route that cannot
reproduce EC-A..EC-F voids the comparison —
stop and report. A failed EC-E in particular is
a finding, not a plumbing error: it would mean
the plateau's fence is route-dependent, and the
phase stops there with the discrepancy as its
report." EC-B and EC-D passing digit-exact in
the same run excludes a broken read path; the
failure is the comparison itself. Amending the
registration in flight to waive EC-E and run the
solve anyway would change the phase's
evidentiary basis after its result was seen —
the I-1069-1 amendment repaired a read-list
defect before any deciding read and changed no
bar; this would change what a control means.
The charge's own discipline (bars set at
registration; verdicts from stored reads) leaves
the stop as the only registered move.

## 6. Successor, priced

THE RE-BASED JOINT POSE (named, not charged):
(1) BANKING FIRST: a short verification phase
reproduces EC-E's read under its own controls
and banks the plateau state as the zone's spec
(the read already exists here; a successor's
re-verification is 183 refined, plus its own
EC-B against the new bank). (2) THE POSE
RE-POSED from the plateau: SIG + FLAT + SAMP
unchanged in form (their quantities are
route-consistent — the D side agreed to 4.8e-12),
with definedness re-based: the read list MUST
include AD-undefined states whose D3n profile is
positive (the exclusion that hid the plateau's
legality in 1069), and the MGUARD re-aimed at
the true fence — points' D3n sign, the quantity
the deciding route itself uses — rather than
the surrogate's margin-existence. Whether the
AD chain's n_undefined should be reported as a
warning statistic rather than a legality count
is the successor's design question, stated here,
not decided. Priced at this phase's scale:
~12,000 screens + ~2,000 refined for the pose,
plus ~600 refined for the banking step.
Behind it, unchanged: commitment 8's continuous
carrier at design-campaign scale — but note the
carrier's premise (the gap line's remaining
obstruction is the fence) is weakened by this
phase: the obstruction that remains is the
amplitude (sampled_D ~6.4e-12 against 1e-08),
which is a margin-depth problem of the ordinary
genus, and the carrier should be re-priced
against THAT before it is charged.

## 7. Incidents

None. All machinery executed as written; the
stop is the registered disposition of a failed
comparison control. The stage-A anatomy and both
registered runs did not execute (the controls
gate them); their scripts stand in
phase1073/work/ as registered, unrun.

## 8. Spend

| stage | screens | refined |
|---|---|---|
| entry controls (EC-B + EC-D + EC-E) | 0 | 549 |
| stage-A anatomy | — (not run) | — |
| runs 1/2 | — (not run) | — |
| true reads | — (not run) | — |
| **total** | **0 / 12,000** | **549 / 2,000** |

Foreign spend files (1056/1061/1064/1065/1067/
1069) byte-identical at phase close (md5 in
section 2 of p1073_stage0.json, re-verified).
No ledger append was made by this phase. Nothing
here changes 982's standing or Gate-69's refusal.
