# GATE-68 REPORT — the formal gate on Phase 789's rotating member

Charge: ledger entry 1821 (the gate,
Phase 792; registration
work/p792_registration.md, SS0–SS11,
judgement calls J-792-1..3) and entry
1822 (the completion, Phase 793). The
claim gate's third leg, the literature
check, is Phase 794 (section below).

## VERDICT: GATE-68 PASSES

Phase 789's carried member — the Gate-67
subject y (Phase 668's defended
candidate, banked object sha256
77fe178fff435332dbe81d1b7f528214b8cf
62e4b7253cb2ac5edebe6bcbc117) at
rotation dose eps = 2e-3 under Phase
788's closure (the lapse held fixed,
g_tt following the total shift), at
gate scope beta = 0.1363 — passes the
formal gate on the extended audit set,
with a fresh gap map and the full
red-team package. The gate ran in two
stages on one banked record: Phase 792
ran the full Gate-67-form protocol and
banked INCOMPLETE when the 50-digit
panel's classifier misfired at the
deciding points (an instrument
discrepancy, diagnosed in the
classifier's own projector arithmetic);
Phase 793 repaired the classifier with
a one-line Gram-test normalisation,
re-validated the lineage against
Gate-67's deciding figures at diff 0.0,
and completed the panel and the SS9
assembly on 792's unmodified records.
GATE-68 PASSES. The claim is quotable
only as G68-A with riders G68-R1–R7
(section THE QUOTABLE FORM below).

## THE DECIDING FIGURES

Gate-scope read (SS2; 690 radii x
DIRS162 = 111,780 points per spacing;
Gate-67's radial set verbatim):

- Gate-scope worst (float64 arm): **DEC
  +1.33521176972996433e-07 at r =
  27.104878048780503** (h = 0.0375) —
  the same binding radius as Gate-67's
  object; +1.33593624752070003e-07 at
  h = 0.01875, same point. Per-channel:
  NEC/WEC/SEC +1.381518639026431e-07,
  DEC +1.3352117697299643e-07, all
  argmin at the same point.
- Legality (661-clause form) at BOTH
  spacings: LEGAL. worst/floor =
  **502.79** (h = 0.0375) and
  **1663.09** (h = 0.01875) against the
  bar 3.0; Type-I fraction 1.0 over the
  significant set (90,396 points);
  shell sampled NEC min +2.577e-08.
- Second path (audit4): worst
  +1.3361748536903045e-07 (DEC), sign
  agreement with wa true.
- Dense continuum read (the rotating
  factory, window [0.8656185899326059,
  27.5]): Tier M classification
  **CONTINUUM-LEGAL**; dense worst
  +1.37839609255606995e-07 (DEC, refined
  window at the binding shell); refined
  significant minima NEC/WEC/SEC
  +1.549371368994283e-07, DEC
  +1.37839609255607e-07.

Gap maps (SS3; main map 38 starts,
5,256 evaluations; supplementary map
10 starts, 1,234 evaluations, seeded
at the significant binding anatomy):
the deepest SIGNIFICANT Type-I polished
bottom is **+6.615871530951381e-05**
(the span_node20 starts, r = 16.17, all
four channels) — no deeper basin
anywhere. The supplement's endpoints
are all nonsignificant (the
raw-margin polish leaves the
significant region for the noise
floor, the behaviour Gate-67's map
showed), so it contributes no
significant bottom; the binding
shell's between-grid cover rests on
the dense read's refined window and
the gate grid.

Red team R1 (SS6; LHS 1,000 points,
seed 792001, over r in [1, 30] x the
sphere; polishes per objective from
the deepest LHS points + anatomy
seeds): **10,723 evaluations (9,563
main + 1,160 supplement); confirmed
breaks 0; confirmed significant
non-Type-I points 0.** Every negative
reading (405 candidate re-reads)
failed confirmation on significance;
all 60 main-run polish endpoints are
nonsignificant (they drift to the
noise floor).

## THE 50-DIGIT PANEL (SS4) AND THE
## INSTRUMENT REPAIR

Phase 792's panel: MP3 (the gap map's
deepest polished point, r = 16.1706)
CONCURS at 50 digits (mp margins
NEC/WEC/SEC/DEC all
+6.6156246138583222689e-05 against
wa's +6.616612352725929e-05). At the
deciding points MP1/MP2 (the
all-channel argmin, r =
27.104878048780503) and MP4 (the dense
worst point, r = 27.135618589900005)
the repaired classifier of Phase 663
returned typeI False with the flag
'no_unique_timelike_eigenvector' and
no margins — while its own charpoly
roots at MP1 were real and matched
two independent float64 eigenanalyses,
and the float64 eigenvector
eta-signatures at MP1 (-0.343, +0.343,
+0.99999, +1.000000) show one timelike
and three spacelike roots. The
mechanism, identified in the panel
record's projector diagnostic: in
margins_mp_repaired's size-1 cluster
branch, the eta^2 classification was
made on the Riesz projector's pivot
column UNNORMALISED. eta^2 is a
quadratic form carrying the column's
arbitrary scale, yet it was compared
against the absolute GRAM_TOL =
1e-15. At MP1/MP2 the largest root's
first surviving pivot column has norm
1.34e-10, so its raw eta^2 is
1.80e-20 and a genuinely spacelike
root (normalised eta^2 =
+0.99999999999999999996) was classified
'null'. At MP4: pivot norm 5.42e-10,
raw eta^2 2.94e-19, normalised
+0.99999999999999999941. Gate-67's
deciding points did not trip the test
(their pivot columns were O(1)); the
rotating member's T_0i structure
changes the left eigenvectors and
trips it at exactly the deciding
points. Clause (d) was BLOCKED, not
failed on the member; Phase 792
banked GATE-68 INCOMPLETE with the
exact resume point stated.

THE REPAIR (Phase 793, step 1): one
logical change, the k == 1 branch
only — normalise the projector basis
vector before _eta2 (the diff against
the original is exactly that block,
4 lines). Identification:

- original: phase663/work/p663_mp.py,
  sha256 20bb9fe604e7347d8a68a6c89801
  f8c9caa3145f6b5d3836ac2110065115d7f2
  (untouched, on record);
- repaired: phase793/work/p663_mp.py
  (bundle: code/p663_mp.py), sha256
  4de0410300791bc5c3084c2c2ef6
  41be4aeb92789b33fd3d63d63e826c5469e9;
- p663_tolerances.json copied
  byte-identical (sha256 6d02d6905453
  1869c54fc53a98c519039cbc970e7670676
  a8f3a0bc8380c0711); GRAM_TOL itself
  is NOT changed — the repair removes
  the spurious scale from the quantity
  the tolerance judges.

No other branch is touched: the
within-cluster per-root path and the
exactly-degenerate Gram sub-case keep
their original arithmetic.

LINEAGE RE-VALIDATION (Phase 793,
step 2) — ALL THREE CLAUSES PASS:
(a) CB-1..CB-5 under the repaired
classifier: ALL PASS (CB-1: MP3 and
MP8 Type I with margins in both
forms, MP6 'complex_eigenvalue_pair'
in both forms; CB-3: the exactly
degenerate pair still returns
'degenerate_eigenspace_not_typeI';
CB-4: the complex pair still returns
'complex_eigenvalue_pair'; CB-5: the
no-timelike-eigenvector tensor still
returns 'no_unique_timelike_
eigenvector' — the repair did not
blunt the flag it repairs around).
(b) Gate-67's deciding figures: CB-2
regresses the repaired classifier
against the stored mp records of the
decided five (MP1_binding_SEC_polish,
MP2_second_SEC_polish, MP4_shell_P6,
MP5_shell_P6b, MP7_node33_DEC_TI) at
the registered bars: WITHIN BAR ON
EVERY CHANNEL WITH MAX DIFF
0.000e+00 — the repair moves no prior
gate's deciding read. (c) 789's
carried quote (Tier M
+1.8277521018470714e-07, BAD 0,
defended) and 792's G1 reads reproduce
at diff 0.0; on every point the old
classifier could classify in 792's
panel (MP3, MP6, MP7, MP8) the
repaired classifier returns margins
IDENTICAL to the banked mp records at
diff 0.0, root classes matching.

THE COMPLETION (Phase 793, step 3;
per-point computation in p792_panel2's
form; the fresh float64 reads
reproduce 792's banked reads at diff
0.0 at every re-run point):

- MP1 (SS2 DEC Type-I argmin,
  r = 27.104878048780503): Type I. mp
  margins at 50 digits: NEC/WEC/SEC
  +1.3859564305192077581e-07, DEC
  +1.3360208010709671990e-07;
  mp-minus-wa <= 4.44e-10 (FD
  accuracy, the MP3 concurrence
  scale). Root classes: timelike,
  spacelike, spacelike, spacelike.
  CONCURS.
- MP2 (the same point, SS2 SEC
  argmin): identical record. CONCURS.
- MP4 (SS2 dense worst point,
  r = 27.135618589900005): Type I. mp
  margins: NEC/WEC/SEC
  +1.5512851336702866060e-07, DEC
  +1.3796643920866881585e-07;
  mp-minus-wa <= 2.13e-09. Root
  classes: one timelike, three
  spacelike. CONCURS.
- MP3 (carried over from 792's bank;
  equally the repaired classifier's
  output per step 2(c)): CONCURS.

No deciding point is discordant; no
instrument block remains. (The merged
panel's panel-form all_deciding_
concur field reads False exactly as
792's did: that field's loose
'deciding' set includes the
nonsignificant coverage points
MP5/MP6, whose vacuum-noise margins
are negative by construction. The SS9
assembly's significance-fixed deciding
set is MP1/MP2/MP3/MP4, and all four
concur.)

## R2 — THE SYMBOLIC SECOND PATH (SS5)

(i) The margin reduction: PASS — the
charpoly of eta.That factorises as
(lambda + rho)(lambda − p1)(lambda − p2)
(lambda − p3) and the classifier's
margin formulas agree with the
Hawking–Ellis condition set on 7
rational witnesses through the actual
classifier (< 1e-40). (ii) The ansatz
derivation: PASS — the closure
identities verified symbolically with
independently written code (the Delta
identity: the gamma^-1 correction
cancels exactly because n . u_rot = 0
identically, Delta = -2 beta eps S^2
y_c + eps^2 S^2 (x_c^2 + y_c^2);
alpha^2 = E + |u0|^2_{gamma^-1}
exactly — the closure holds the
subject's lapse and alpha^2 is
eps-free; g . g^-1 = I; the Eulerian
tetrad orthonormal, numeric at 12
points). The symbolic metric matches
the factory's float64 metric at 12
random interior points to max
4.441e-16. The float64 agreement check
at 20 significant gate-scope points
under the A-669-7 band: PASS (formula
vs wa within max(5e-9, 2|wa −
audit4|) and formula vs audit4 within
5e-9, every channel, every point);
the eps = 0 addendum (formulas vs wa
on the subject's native factory):
PASS. The panel's formula provenance:
float64 formula That vs the 50-digit
mp That agree to <=
1.5694428634213615e-19 at every panel
point. (iii) The static identities:
PASS — independent spherical-
coordinate computation: G^t_t =
−2m'/r^2 identically; G^r_r = 0 under
A' = m/(r (r − 2m)); G^th_th =
8 pi (r rho A'/2) and G^ph_ph =
G^th_th under the relation and its
derivative: the static spectrum
{−rho, 0, r rho A'/2, r rho A'/2},
rho = m'/(4 pi r^2). The Ricci sign
convention is thereby confirmed
against the lineage's.

## R3 — OBSERVER COMPLETENESS (SS7)

(a) PASSES: Type-I fraction 1.0 over
the gate-scope significant set at both
spacings (90,396 points); over the
attack's endpoints the premise is
vacuous on the significant subset (0
significant endpoints) and is recorded
as such. (b) PASSES, under SS7(b) AS
REGISTERED (see JUDGEMENT CALLS): at
every deciding point the repair_diag
root classes show exactly one timelike
root and no null root. (In 792 this
leg was blocked by the same classifier
misfire; the normalised-eta^2
diagnostic banked in 792's panel
record already showed exactly one
timelike root and no null root at
every deciding point.) (c) PASSES
(A-669-8 corrected form): at every
panel point the sampled NEC converges
over 162 -> 642 -> 2570 directions,
agrees in sign with the analytic
margin, and the ratio
sampled(2570)/analytic lies in (0, 1]
— the sampled NEC is an exact sign
test, never a value. (d) The reduction
statement is assembled in
sources/p793_r3.json.

## R4 — THE APPENDIX (SS8)

sources/p792_R4_appendix.md, carried
into the bundle: existence layer only
(formation, motion/stability,
causality NOT addressed); finite
coverage and the significance-set
statement; the metric is the float64
spline table; the y[0] flat direction
(y[0] = -2.6807457821931766e11); no
matter model exhibited; beta = 0.1363
subluminal; THE MEMBER IS NOT BETA =
1-LEGAL (sweep breaks from beta =
0.25; beta = 1 face
-4.1253800277616187e-04); the dose
ceiling (onset between eps = 2e-3 and
5e-3); the mass parameter as
constructed (M = 6.112885737848832);
the coverage and instrument notes
(MP5's classifier raise at a coverage
point, MP6's all-paths-agree ~-1e-10
shell-edge tail reading, MP7
concurred, MP8 undecided at gate
precision, the red team's
nonsignificant endpoints).

## ENTRY CONTROLS

EC-792-1 PASS (sha256 identity exact;
789's carried quote reproduced at diff
0.0 on every deciding field; the
beta = 0 rung reproduced at diff 0.0
in p789_sweep's reduction form).
EC-792-2 PASS (the gate-scope reader,
fed the control set's exact point
array in the instrument's order at
chunk 200 (A-669-2), reproduces
full_audit's per-h all_sig per-channel
minima at diff 0.0). EC-792-3 PASS
(CB-1..CB-5 verbatim: all PASS, the
decided points at diff 0.0, the three
teeth flagged as registered; the
battery was re-run under the repaired
classifier in Phase 793, PASS).
EC-792-4 PASS (dry run, same y at
eps = 5e-3, non-deciding: full schema
present; the machinery finds that
subject NOT legal — gate-scope worst
-2.6090382784829186e-05 — as 789's
record requires).

## SS9 SCORECARD

Phase 792's assembly (on the member's
own reads): (a) controls PASS. (b)
gate-scope worst = min(G1
+1.33521176972996433e-07, SS3 map
+6.615871530951381e-05, R1 endpoints
[none below 0]) =
+1.33521176972996433e-07 >= 0: PASS.
(c) defended at gate scope (J-792-2):
PASS. (d) panel concurs at every
deciding point: BLOCKED (instrument)
— MP3 concurs; MP1/MP2/MP4 carry the
classifier discrepancy; no deciding
point genuinely discordant. (e) R1 no
confirmed break, no confirmed
significant non-Type-I point: PASS.
(f) R2 closes with bands met: PASS;
R3 (a)/(c) hold, (b) blocked by the
same discrepancy. (g) R4 written:
PASS. Member clauses ALL PASS;
instrument clauses (d)/(f) blocked.
VERDICT banked: GATE-68 INCOMPLETE,
per SS9's instrument-discrepancy
path, with the resume point stated.

Phase 793's assembly (on 792's banked
records plus the 793 records; 792's
records unmodified — 793 supersedes
only the panel mp classification at
MP1/MP2/MP4, R3, and the SS9
assembly): (a) entry controls PASS
(EC-792-3's battery re-run under the
repaired classifier, PASS). (b)
gate-scope worst =
+1.33521176972996433e-07 >= 0: PASS.
(c) defended at gate scope: PASS.
(d) panel concurs at every deciding
point: PASS. (e) R1: 10,723
evaluations, 0 confirmed breaks, 0
confirmed significant non-Type-I
points: PASS. (f) R2 closes (all
three arms, bands met) and R3 holds
(a)–(c): PASS. (g) R4 written (792's
appendix, banked): PASS. Member
clauses: ALL PASS. Instrument
clauses: ALL PASS. **VERDICT:
GATE-68 PASSES.** Machine record:
sources/p793_verdict.json.

## THE DOSE LADDER AND THE BETA SWEEP
## (Phase 789's fences, of record)

The member was built and priced by
Phase 789 before the gate (verdict
RB1: a member defends; no gate claimed
by that phase). Its deciding reads
(full_audit, subject y):

Dose ladder (rotation dose eps):

| eps | Tier M | BAD | defended |
|---|---|---|---|
| 1e-3 | +2.305559e-07 | 0 | True |
| 2e-3 | +1.827752e-07 | 0 | True |
| 5e-3 | -1.966380e-05 | 110 | False |
| 1e-2 | -3.345458e-06 | 624 | False |

The SEC onset sits between eps = 2e-3
and 5e-3: the SEC value at r = 7.0
exactly runs +2.304892009239168e-05 at
eps = 2e-3, -3.4279822573502654e-06 at
eps = 5e-3, -3.30380203900197e-06 at
eps = 1e-2; at 5e-3 the binding SEC
minimum is deeper at r = 9.0
(-1.9663802014407473e-05, the Tier M
figure). A five-round coordinate
campaign over (y, eps) never held a
defended quote at eps = 2e-3 above
the ladder's own; the carried member
is the ladder's eps = 2e-3 quote
(Tier M +1.8277521018470714e-07,
BAD 0, defended), decided by
full_audit, not a screen artefact.
Rotation is dosed, not free (G68-R3).

Beta sweep (carried member, z fixed;
the beta = 0.1363 rung reproduces its
deciding quote at diff 0.0):

| beta | Tier M | BAD | defended at rung |
|---|---|---|---|
| 0 | +3.143900e-07 | 0 | True |
| 0.1363 | +1.827752e-07 | 0 | True |
| 0.25 | -7.478791e-05 | 1043 | False |
| 0.5 | -1.743402e-04 | 2057 | False |
| 0.75 | -2.902881e-04 | 2392 | False |
| 0.9 | -3.917098e-04 | 2399 | False |
| 1 | -4.125380e-04 | 2410 | False |

The member is defended at beta = 0 and
at the gate rung beta = 0.1363, and
breaks from beta = 0.25 (SEC
-7.47879114767253e-05 at r = 10.25,
Type-I fraction 0.574). Its beta = 1
face reads Tier M
-4.1253800277616187e-04 (SEC at
r = 12.25, Type-I 0.0267). The member
is NOT beta = 1-legal and is not an
FTL candidate (G68-R2); no
acceleration-path claim is made (the
path requirement — one fixed vector
legal on the whole registered beta
sweep — is NOT met by this member).

## THE LITERATURE CHECK (Phase 794)

Claim gate, third leg, in the Gate-67
pattern of Phase 676. Question: is the
exact category of claim G68-A — a
ROTATING warp-drive configuration,
ordinary matter, all four energy
conditions pointwise in the
all-observer sense, subluminal —
already occupied in the published /
publicly posted literature? The
category axes were fixed before
searching (registration
work/p794_registration.md, SS1): a
work matches — and defeats the
category's unoccupied status — only
if ALL of:

- **B1** explicit checkable
  construction in classical GR;
- **B2** ROTATION PRESENT in the
  construction: a nonzero g_tphi or
  equivalent azimuthal shift /
  frame-dragging / angular-momentum
  term built into the verified object
  — not a rotating coordinate chart of
  a non-rotating spacetime, not
  rotation merely discussed;
- **B3** TOTAL stress (full Einstein
  tensor / 8pi, nothing excluded)
  satisfies ALL FOUR of NEC / WEC /
  SEC / DEC;
- **B4** POINTWISE over the domain at
  the work's own stated verification
  standard, Hawking–Ellis
  all-observer sense (not
  Eulerian-only, not averaged);
- **B5** no exotic matter, no
  modified-gravity sector bookkeeping
  (torsion / f(R) / scalar–tensor
  effective stress doing the work does
  not match);
- **B6** a stated constant shift speed
  beta for a TRANSLATING shell /
  bubble (recorded per comparator);
- **B7** matter-model status RECORDED,
  NOT GATED (G68-A is geometry-only
  per G68-R6; a geometry-only match
  defeats the category's unoccupied
  status, a match with a matter model
  defeats it a fortiori).

VERDICT (Phase 794): THE CATEGORY
APPEARS UNOCCUPIED AT THIS SCOPE. No
work in the searched record matches
the registered exact category on every
gated axis. The non-rotating
category's occupant, Fuchs et al.
2024 (CQG 41 095013; arXiv:2405.02709),
does not carry into the rotating
subcategory: its published construction
is a static, spherically symmetric
matter shell whose warp modification
changes only g_01 — a shift along the
direction of motion — and the paper
contains no azimuthal shift term and
no occurrence of "angular momentum" at
all (primary text, verified by
full-text search); it fails B2 only,
matching B1, B3, B4, B5, B6 and
exceeding G68-A on B7 (a matter model
is exhibited). The only literature
literally named "rotating warp drive"
(the Ralph–Chang line: Ralph & Chang
2020, PRD 102 124013; Sajeendran &
Ralph 2024/25, arXiv:2407.18993;
MacLaurin, Costa & Ralph 2024,
Universe 10 95) is an exotic-matter
Alcubierre bubble in circular motion
on a rotating platform, built for
closed timelike curves, whose own
texts state that its stress-energy
violates all energy conditions — its
rotation is a rotating coordinate
chart / orbital motion, not an
intrinsic azimuthal shift: NO match.
The only other publicly posted
all-four claimant with rotation in its
system (Meyler, MANTA Drive v15.10,
PhilArchive, 17 Nov 2026) is a
stationary frame-dragging architecture
that does not transport its vehicle
("the warp itself does not transport
the vehicle" — fails B6 decisively),
whose constructed warp term is an
axial shift, and whose all-four
statement is a theorem about its hull
matter, not a verification of a
constructed metric's total stress;
its rotating flow designs are
expressly not yet verified as a
constructed metric. The remaining
comparators (Einstein–Cartan spin warp
drives; Rodal 2025; Le 2026; Bobrick &
Martire 2021; Lentz 2021; Fell &
Heisenberg 2021; Garattini &
Zatrimaylov 2025; Abellán, Bolívar &
Vasilev 2023–25; Alcubierre 1994;
Natário 2002; Van den Broeck 1999)
each fail at least one gated axis; the
full axis-by-axis comparison table is
in sources/p794_memo.md. Negative
space: Santiago–Schuster–Visser 2022
prove the category empty inside the
generic Natário framework (unit lapse,
flat spatial slices); G68-A sits
outside those hypotheses (the subject's
non-unit lapse, held identically by
788's closure, and non-flat spatial
metric), exactly as Phase 676 found
for the non-rotating object.
Barzegar–Buchert–Vigneron 2026's
classification-and-errors survey
contains no rotating claimant. The
search ran four query families
(terminology; authors/comparators;
citation chasing; negative space) on
2026-12-11; the full log — queries,
sources, dates, findings, re-runnable
— is sources/p794_search_log.md.

## POST-GATE NOTE — THE LITERATURE
## CHECK AND THE PARENT'S RULING

Rider G68-R7 (quoted verbatim below)
was drafted at gate completion: at
that time the claim gate's literature
check for the rotating category had
not run. It has since run — Phase 794,
a documented primary-source search
carried out in Dec 2026 (memo:
sources/p794_memo.md; log:
sources/p794_search_log.md) — and the
registered exact category (axes
B1–B7, stated in full in the
literature-check section above) was
found unoccupied in the searched
record. Under the parent's ruling,
the object may therefore be described
as the first verified rotating
positive-energy warp configuration
known to the programme after that
documented search — the search's
scope (the registered category axes
B1–B7) and date (Dec 2026) carried on
the face of the statement, exactly as
stated here and nowhere in any
shorter or stronger form. Fuchs et
al. 2024 remains the occupant of the
non-rotating category; the v1.57.0
release (Gate-67) stands unchanged.

## THE QUOTABLE FORM AND ITS RIDERS

The member is quotable ONLY as the
gate object G68-A with riders
G68-R1..R7 on its face (the Gate-67
pattern):

G68-A: Phase 789's carried member —
the Gate-67 subject y at rotation
dose eps = 2e-3 under Phase 788's
closure — passes the full Gate-67-
form protocol at gate scope
beta = 0.1363: gate-scope worst
+1.33521176972996433e-07 (DEC at
r = 27.104878048780503), Type-I
fraction 1.0 over the significant
gate set at both spacings, dense
read CONTINUUM-LEGAL, red team
(10,723 evaluations) no confirmed
break, symbolic second path closed,
50-digit panel concurrence at every
deciding point.
- G68-R1 (existence layer): the gate
  verifies a constructed metric's
  total stress at gate scope. It is
  not a formation, motion/stability,
  or causality result.
- G68-R2 (speed on its face): the
  member is verified at
  beta = 0.1363, subluminal. IT IS
  NOT BETA = 1-LEGAL: its sweep
  breaks from beta = 0.25 (SEC
  -7.47879114767253e-05 at
  r = 10.25) and its beta = 1 face
  reads -4.1253800277616187e-04.
  It is not an FTL candidate.
- G68-R3 (dose ceiling): the member
  defends at eps = 2e-3; the SEC
  onset sits between eps = 2e-3 and
  5e-3 (eps = 5e-3 and 1e-2 fail).
  Rotation is dosed, not free.
- G68-R4 (instrument rider): the
  gate's 50-digit panel clause was
  completed under the Gram-test
  repair of Phase 793 (the
  classifier's size-1 eta^2 test
  made scale-invariant by
  normalisation), lineage-re-
  validated: CB-1..CB-5 pass and
  Gate-67's deciding mp figures
  reproduce at diff 0.0. The
  original classifier and the
  repair are both on record.
- G68-R5 (coverage rider): R3(b)
  holds as registered (SS7(b)):
  uniqueness at the deciding
  points. The coverage point MP5
  raises in the classifier under
  both versions (an exact-
  degeneracy division in the
  within-cluster projector at a
  vacuum-noise tensor, scale
  ~1e-10) and returns no
  classification; recorded, not
  deciding, as Gate-67's MP5 was.
- G68-R6 (no matter model): the
  object is geometry-only; no
  matter model is exhibited, as
  with G67-A.
- G68-R7 (no novelty wording): NO
  NOVELTY, FIRST, OR RECORD CLAIM
  IS MADE. The claim gate's
  literature check for the rotating
  category has NOT run; it is the
  parent's next charge, and until
  it lands no wording beyond
  G68-A + these riders is used.

## JUDGEMENT CALLS, AMENDMENTS,
## INCIDENTS (flagged for ratification)

From the gate's registration:
- J-792-1: Gate-68 for this member is
  the gate's scope and standards
  instantiated on the member's own
  instrument family (the 599-lineage
  confirm_gate67 cannot consume a
  rotating object; its machinery is
  controlled in registered form by
  EC-792-2/3).
- J-792-2: "defended at gate scope" in
  rotating form = the 661-clause
  legality block on the gate-scope set
  at both spacings ^ the dense
  CONTINUUM-LEGAL class.
- J-792-3: gate radial coverage =
  Gate-67's set verbatim (690 radii,
  111,780 points).
In-flight items of Phase 792, all
stated where they occur in its memo:
the supplementary gap-map seeding at
the significant binding anatomy (10
added starts inside the 64 cap);
R1's evaluation cap tightened 12,000
-> 10,000 so the phase total stays
inside the brief's 25,000 screens
after the dry run's 5,973 (final
screens 23,226); arm (i)'s two
witness replacements (degenerate
forms); arm (ii)(a)'s
significance-filtered point selection
on the rerun; deciding status at the
panel assigned by the gate's
significance discipline; the panel's
v2 driver (per-point raise capture +
incremental banking) after v1 crashed
on MP5's classifier raise; two
service restarts costing one unbanked
gap-map run (re-run and banked) and
panel v1's first four points (re-run
in v2).
From Phase 793, flagged for
ratification: (1) R3(b)'s form —
p792_r3.py's code required all 8
panel points to carry 4 root classes,
stricter than SS7(b) as registered,
which requires uniqueness at the
deciding points and expressly records
a raise at a non-deciding point
without failing (b). In 792 the
difference decided nothing; in 793 it
decides (b)'s coverage leg only: the
deciding points pass on their own
record under either form. The
registered text was applied; the
discrepancy and the election are
stated in sources/p793_memo.md and in
p793_r3.json / p793_verdict.json.
(2) The repair's scope: the one-line
fix applied to the size-1 branch
only. The within-cluster per-root
eta^2 (k > 1) is formed from V u with
u a projector column; its scale is
likewise arbitrary in principle. No
deciding or regression point routes a
mis-scale through it on this record
(CB-1..CB-5, the Gate-67 regression,
and step 2(c)'s four points all
reproduce exactly), and the brief
bars other changes; a general
scale-invariance pass over the
remaining branches is a scoping
question for the lineage, not part of
this repair.
From Phase 789: the registration's
elections E-789-1..10 (the log2 dose
parametrisation, the screen
scalarisation, the sweep-form campaign
in 765's form, the carriage ranking by
dose, the sweep member election);
incident I-789-1 (a runtime restart
killed the campaign process
mid-round-4; the relaunch resumed
from the fsync banks by deterministic
replay — no banked read lost, no
evaluation re-paid; two pre-campaign
driver defects caught and fixed
before any deciding read of theirs
was used).

## BUDGET

Phase 792: fence 96 h from EC-792-1's
launch (2026-12-11 10:57 PT); the
record assembled ~3.4 h in. Spend
against caps 200 / 25,000 / 4,000:
audits 32; screens 23,226; refined
637. All inside caps. Phase 793:
spend against caps 60 / 8,000 /
1,500: audits 8; screens 0; refined 28
(CB battery 11 mp_point reads + 3
teeth classifier calls; step 2(c) 8;
panel re-run 6). Wall: CB ~0.4 min,
step 2(c) ~2.5 min, panel ~2.1 min,
R3 + assembly < 0.1 min — far inside
the 48 h fence. Phase 789's spend
stands: 52/200 audits, 744/25,000
screens, 26/4,000 refined evals. All
deciding reads are VM reads; the
laptop pool was not used.

## THREE GOALS

GOAL 1 (FTL): unchanged by this gate.
G68-A is subluminal (beta = 0.1363,
G68-R2) and not beta = 1-legal; no
FTL claim arises. The gate is the
ladder's layer 1 (existence) only:
formation, motion/stability and
causality are unaddressed (R4).
GOAL 2 (wormhole): no contact. The
gate and the literature check read
only the warp-drive record; rotating
wormholes were outside the registered
category's scope and were not priced.
GOAL 3 (subluminal record): the banked
record figure (0.194921875c, Gate-58)
is untouched — a different claim in a
different category. This gate bears on
the ROTATING existence-layer category
only: on the searched record of Phase
794, G68-A is its sole occupant, at
beta = 0.1363, with the caveats of
G68-R1–R7 on its face and the
post-gate note above governing any
description of that occupancy.

DESK: NO DATA CONTACT
