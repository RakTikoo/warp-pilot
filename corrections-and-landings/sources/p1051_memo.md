# Phase 1051 — THE CONTENT POSED AT
CONSTRUCTION: MEMO

Charged at ledger entry 2120 (1050's R3),
a STAGE-0 KILL-TEST under the Intake-62
discipline, STAGED (stage B spends only on
a stage-A joint pass). Registration:
p1051_registration.md (+ Amendments A1,
A2). Verdict: T3 (p1051_verdict.md).

## Entry controls — ALL PASS (4,532 screens)

(a) 1046's banked state through this
phase's sweep47, field-for-field: interval
E_sigma 3.660843208375362e-06, max knot
2.465252306637953e-11, scale_bad FALSE,
interval E_phi 1.0000000000000002, interval
E_psi 0.5003314118677373, worst margin
-327,485.04480332066.
(b) 1050's stalled fully-clean state
through sweep47 (engine at its banked
SREQ_R): E_phi 3.275854666246456e-11,
E_psi 0.0 exactly, E_sigma
0.8907097771895355, max knot
8.268390662985281e-12, scale_bad TRUE,
worst margin -8,760.525380623418, stall
scales 0.31837610841515007 /
0.38908849942222656 / 4.829362821345117 /
0.31674825803849926 at 31/32/33/34.
(c) The cold-start stall RE-RUN (verbatim
corrector from the psi-posed clean state
at 1050's levels, 3 passes): stalls at
0.31837610841515007 / 0.38908849942222656
/ 0.31674825803849926 — the (b) scales to
all digits.
(d) D3(ii) RE-RUN (grown content Z_fp,
psi zeroed): pre-corrector scales
0.5952332378675121 (31) / 0.5947995501127497
(34); knot 31 held EXACTLY (pass 0, resid
-6.920808370836085e-11); knot 34 caps at
0.5947999301214416 (final resid
-0.0012414162879536006, not ok).
(e) The psi certificate (algebra): M_psi
rank 14, nullity 0, sv_min 1.00098, two
assemblies at diff 0.0, M at banked jets
162.66659549581013.

## The levels and content (provenance)

Full record: p1051_provenance.json.
Levels: 31: 0.5778957914760705, 32:
0.5764150385495745, 33: 4.8293628213153985
(each 0.95 x its 1050-provenance attained
read); 34: 0.5898 EXACTLY = the D3(ii)
cap 0.59480 (banked digits above) minus
the registered slack 0.00500, registered
before any stage-A read. Content: Z_fp's
hunt-grown chi/sigma jets at knots
31/32/33/34, posed — the 1051 corrector
was never asked to grow content.

## Stage A — the construction and the hold

Scales after the poses, pre-corrector:
{29: 1.94e-07, 30: 1.94e-07, 31:
0.5952332378675121, 32: 0.5952061903393936,
33: 5.083539811910946, 34:
0.5947995501127497, 35: 1.98e-07} (knot
32's pre-scale is new information: psi's
removal costs it 0.0115 of attained).
THE CORRECTOR HELD ALL FOUR LEVELS AT
PASS 0: resids -6.920808370836085e-11
(31), -1.1066914051838239e-10 (32),
-5.361746602261519e-10 (33),
+5.589306795172888e-12 (34); final scales
0.5778957914068624 / 0.5764150384389054 /
4.829362820779224 / 0.5898000000055893.
INTERIM (= DECIDING) SWEEP: interval
E_phi 3.9226807970262207e-11 (AT BAR);
interval E_psi 0.0 EXACTLY (AT BAR);
max knot 8.268390662985281e-12 (AT BAR);
scale_bad FALSE; held at tolerance; dust
in caps; all Type-I; worst margin
-26,179.642468988004 at r = 4.698385094224999
(carried, not gated). FAILED CLAUSE:
interval E_sigma 0.9967585646309681 (worst
points in intervals 33/34 — the grown
content's sigma debt, the denominator
channel of 1048's D1, carried at the
posed state). THE JOINT PASS FAILS ON
SIGMA ALONE.

## The motion — two corrector forms, one
fixed point

RUN 1 (single-call corrector, 1050 step-5
verbatim; preserved as p1051_stageA_run1
.json / p1051_motion_run1.json): iteration
1, 4 trials, all corrector-rejected. LP
floors 0.2844360338003242 / 0.3481579807808069
/ 0.6205321974368178 / 0.8057369159724054 at
rho = 0.25 / 0.125 / 0.0625 / 0.03125;
post-LP resids at 31/32/34: -0.0309 /
-0.0298 / -0.0379 (rho 0.25) shrinking to
-0.0030 / -0.0018 / -0.0129 (rho 0.03125);
knot 33 exact at every trial.
AMENDED RUN (Amendment A1: 3-pass
corrector): iteration 1, 2 trials before
the trial guard (cumulative 15,500):
resids -0.0287 / -0.0277 / -0.0349 (rho
0.25, 3 passes) and -0.0363 / -0.0354 /
-0.0443 (rho 0.125) — the passes barely
move the single-pass values. NO TRIAL IN
EITHER RUN TOOK A DECIDING SWEEP; the
frontier is the single construction point
(0.9967585646309681).

## Diagnostic D1 (Amendment A2; not a
deciding read) — p1051_diag.json

Trial 0 rebuilt (LP t* 0.2844360338003242,
dv_max 0.2178347787211388, digit-identical
to stage A's): PRE-CORRECTOR displaced
scales 0.5297634980735922 / 0.5269956057029165
/ 4.828974256046711 / 0.5457529854492887 at
31/32/33/34 — THE LP STEP ITSELF SPENDS
0.0481 / 0.0494 / 0.0004 / 0.0440 of the
held scales. Corrector from there (3
passes): knot 31 resids -0.030886165067548488
-> -0.02980919040257002 ->
-0.028744931970514753 (final scale
0.5491508595055558); 32 -> -0.027705207159969714
(final 0.5487); 34 -> -0.0349150625445418
(final 0.5549); 33 exact at pass 0. PARTS
AT KNOT 31: construction chi 0.43495629593737356
/ sigma 0.17746769843596483 (scale
0.5778957914068624); displaced+corrected
chi 0.44990143199027766 (AT the 0.4499
saturation) / sigma 0.12627126953199602
(scale 0.5491508595055558); xi ~2e-7 and
minscalar 0.0 in both. THE MECHANISM: the
motion spends the sigma channel's carrying
content at the held knots; the corrector
repays through chi until chi saturates,
and its sigma repayment from a displaced
state fixes at ~0.126 of the posed 0.177 —
the same chi-saturation ceiling as
1048/1050, reached from the other side.

## The statement at its exact strength

(1) Genus (ii) is CONFIRMED at the
construction: posing the grown chi/sigma
content holds the levels exactly (all
four, pass 0), including knot 34's level
reduced by psi's removed share. 1050's
path flaw and 1048's denomination flaw
are both cured at this state.
(2) The joint pass fails on interval
sigma alone, through the motion<->corrector
coupling measured by D1: the LP-guided
sigma motion spends the held knots'
sigma carrying content, and the verbatim
corrector (either pass form) fixes
~0.03 below the levels from any displaced
state. The failure attaches to the
motion+corrector pair at this state —
not to the construction, the levels'
provenance, any sector's EOM rows, or
the LP's proposals.
(3) Not decided: the sigma motion with
the scale rows carried as LP equalities
(corrector out of the loop); a corrector
genus that re-grows sigma from a
displaced state; the margin trade (its
premise has failed on a tenth distinct
anatomy — the first at a genuinely held
start). The construction state is saved
(p1051_stageA_state.npz), NOT banked as
a window.

## Spend

20,578 / 25,000 screens on the
append-only file (stage 0: 4,532; stage A
run 1: 5,621; stage A amended run: 7,061;
diagnostic D1: 3,364), 0 audits, 0
refined; stage B: 0 (no stage-A pass, as
staged). Amendments A1/A2 on the
registration's face, each registered
before its run. No ledger append made.

## Deliverables

p1051_registration.md (+ Amendments A1,
A2) · p1051_stage0.json ·
p1051_stage0_states.npz ·
p1051_provenance.json · p1051_stageA.json
· p1051_stageA_run1.json ·
p1051_motion.json · p1051_motion_run1.json
· p1051_stageA_state.npz ·
p1051_diag.json · p1051_spend.jsonl ·
this memo · p1051_verdict.md.
