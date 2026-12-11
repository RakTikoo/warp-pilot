# PHASE 793 — THE GRAM-TEST REPAIR AND
## GATE-68 COMPLETION
## GATE-68 PASSES

Charge: parent brief (work/p793_brief.md),
ledger entry 1822 — 792's named resume
point. NO ledger append. The pre-repair
classifier is untouched and recoverable
(phase663/work/p663_mp.py); the repair
lives in phase793/work/p663_mp.py. 792's
banked records are unmodified; this
phase's records supersede only the
panel mp classification at MP1/MP2/MP4,
R3, and the SS9 assembly.

## THE SUBJECT

Phase 789's carried member: the Gate-67
subject y (phase668 defended candidate,
sha256 77fe178fff435332dbe81d1b7f528214
b8cf62e4b7253cb2ac5edebe6bcbc117) at
rotation dose eps = 2e-3 under Phase
788's closure, at gate scope
beta = 0.1363.

## STEP 1 — THE REPAIR

The defect (proven in 792's banked
projector diagnostic): in
margins_mp_repaired's size-1 cluster
branch, the eta^2 classification was
made on the Riesz projector's pivot
column UNNORMALISED. eta^2 is a
quadratic form — it carries the
column's arbitrary scale — yet it was
compared against the absolute
GRAM_TOL = 1e-15. At MP1/MP2 the
largest root's first surviving pivot
column has norm 1.34e-10, so its raw
eta^2 is 1.80e-20 and a genuinely
spacelike root (normalised eta^2 =
+0.99999999999999999996) was classified
'null', returning
'no_unique_timelike_eigenvector'. At
MP4 the same mechanism: pivot norm
5.42e-10, raw eta^2 2.94e-19,
normalised +0.99999999999999999941.

THE FIX (one logical change, the
k == 1 branch only): normalise the
projector basis vector before _eta2.
diff against the original is exactly
that block (4 lines). Identification:
- original: phase663/work/p663_mp.py,
  sha256 20bb9fe604e7347d8a68a6c89801
  f8c9caa3145f6b5d3836ac2110065115d7f2
  (untouched);
- repaired: phase793/work/p663_mp.py,
  sha256 4de0410300791bc5c3084c2c2ef6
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
their original arithmetic (their
quantities are covered by the CB
teeth and the Gate-67 regression
below, and none of the deciding
points routes through them).

## STEP 2 — LINEAGE RE-VALIDATION:
## ALL THREE CLAUSES PASS

(a) CB-1..CB-5 under the repaired
classifier (p793_ec_cb.json): ALL
PASS. CB-1: MP3 and MP8 Type I with
margins in both forms; MP6 returns
'complex_eigenvalue_pair' in both
forms. CB-3: the exactly degenerate
pair still returns
'degenerate_eigenspace_not_typeI'.
CB-4: the complex pair still returns
'complex_eigenvalue_pair'. CB-5: the
no-timelike-eigenvector tensor still
returns 'no_unique_timelike_
eigenvector' — the repair did not
blunt the flag it repairs around.

(b) GATE-67's DECIDING FIGURES: CB-2
regresses the repaired classifier
against the stored mp records of the
decided five (MP1_binding_SEC_polish,
MP2_second_SEC_polish, MP4_shell_P6,
MP5_shell_P6b, MP7_node33_DEC_TI) at
the registered bars (max(1e-25,
|stored| x 1e-18)). Result: WITHIN
BAR ON EVERY CHANNEL WITH MAX DIFF
0.000e+00 — nec, wec, sec, dec,
rho_eig and all p_all reproduce the
Gate-67 record EXACTLY, not merely
within bands. The repair moves no
prior gate's deciding read.

(c) 789's CARRIED QUOTE AND 792's G1
READS AT DIFF 0.0 (p793_step2c.json):
- p789_lib.quote_record reproduces
  the carried quote (Tier M
  +1.8277521018470714e-07, BAD 0,
  defended) at diff 0.0 on every
  deciding field; the beta = 0 rung
  (+3.143900241046519e-07, BAD 0)
  reproduces at diff 0.0 in
  p789_sweep's reduction form.
- On every point the OLD classifier
  could classify in 792's panel —
  MP3, MP6, MP7, MP8 — the repaired
  classifier returns margins
  IDENTICAL to the banked mp records
  at diff 0.0 (all four channels,
  rho_eig, rho_plus_min_p, all
  p_all), with root classes matching.
  MP3 is the sharp test: all four of
  its clusters are size-1, so all
  four of its eta^2 tests pass
  through the repaired branch; its
  margins do not move by one digit.
THE REPAIR VALIDATES. (A pre-existing
RuntimeWarning from p658_lib's log
evaluation appears on the quote path,
as in the lineage's own runs; the
reproductions are unaffected, at
diff 0.0.)

## STEP 3 — THE COMPLETION

PANEL (p793_panel.json; per-point
computation in p792_panel2's form;
the fresh float64 reads reproduce
792's banked reads at diff 0.0 at
every re-run point):
- MP1 (SS2 DEC Type-I argmin,
  r = 27.104878048780503): Type I.
  mp margins at 50 digits: NEC/WEC/
  SEC +1.3859564305192077581e-07,
  DEC +1.3360208010709671990e-07 —
  against the float64 formula
  margins (+1.3859564305182238e-07 /
  +1.3360208010695787e-07) and wa's
  FD reads (DEC +1.3352117697299643
  e-07); mp-minus-wa <= 4.44e-10
  (FD accuracy, the MP3 concurrence
  scale). Root classes: timelike,
  spacelike, spacelike, spacelike.
  CONCURS.
- MP2 (the same point, SS2 SEC
  argmin): identical record. CONCURS.
- MP4 (SS2 dense worst point,
  r = 27.135618589900005): Type I.
  mp margins: NEC/WEC/SEC
  +1.5512851336702866060e-07, DEC
  +1.3796643920866881585e-07 (formula
  float64: +1.5512851336706516e-07 /
  +1.3796643920869196e-07);
  mp-minus-wa <= 2.13e-09. Root
  classes: one timelike, three
  spacelike. CONCURS.
- MP3 (carried over from 792's bank;
  equally the repaired classifier's
  output per Step 2(c)): CONCURS.
No deciding point is discordant; no
instrument block remains. (The merged
panel's panel-form all_deciding_
concur field reads False exactly as
792's did: that field's loose
'deciding' set includes the
nonsignificant coverage points MP5/
MP6, whose vacuum-noise margins are
negative by construction. The SS9
assembly's significance-fixed
deciding set is MP1/MP2/MP3/MP4, and
all four concur.)

R3 (p793_r3.json): (a) PASSES
(Type-I fraction 1.0 over the
gate-scope significant set at both
spacings, 90,396 points; the
attack's significant endpoints —
none — vacuous as recorded in 792).
(b) PASSES, under SS7(b) AS
REGISTERED (see JUDGEMENT CALLS):
at every deciding point the
repair_diag root classes show
exactly one timelike root and no
null root. (c) PASSES (A-669-8
corrected form: sampled NEC
converges 162 -> 642 -> 2570,
agrees in sign with the analytic
margin, ratio in (0, 1], at every
panel point). (d) The reduction
statement is assembled in
p793_r3.json.

SS9 ASSEMBLY (p793_verdict.json),
on 792's banked records plus the
793 records above:
(a) entry controls PASS (EC-792-1,
EC-792-2, EC-792-4 banked; EC-792-3's
battery re-run under the repaired
classifier, PASS);
(b) gate-scope worst = min(G1
+1.33521176972996433e-07, SS3 map
+6.615871530951381e-05, R1 endpoints
[none below 0]) =
+1.33521176972996433e-07 >= 0: PASS;
(c) defended at gate scope: PASS
(legality LEGAL at both spacings on
the 111,780-point gate set; second
path sign agreement; dense read
CONTINUUM-LEGAL, dense worst
+1.37839609255606995e-07);
(d) panel concurs at every deciding
point: PASS;
(e) R1: 10,723 evaluations, 0
confirmed breaks, 0 confirmed
significant non-Type-I points: PASS;
(f) R2 closes (all three arms,
bands met) and R3 holds (a)-(c):
PASS;
(g) R4 written (792's appendix,
banked): PASS.
Member clauses: ALL PASS. Instrument
clauses: ALL PASS.

**VERDICT: GATE-68 PASSES.**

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

## JUDGEMENT CALLS FLAGGED FOR
## RATIFICATION

(1) R3(b)'s form. p792_r3.py's code
required all 8 panel points to
carry 4 root classes — stricter
than SS7(b) as registered in
p792_registration.md, which
requires uniqueness at the deciding
points and expressly records a
raise at a non-deciding point
without failing (b) ('unless the
point is deciding and no
classification is returned'). In
792 the difference decided nothing
((b) failed on MP1/MP2/MP4
themselves). In 793 it decides
(b)'s coverage leg only: the
deciding points pass on their own
record under either form. The
registered text was applied; the
discrepancy and this election are
stated here and in p793_r3.json /
p793_verdict.json for the parent's
ratification.
(2) The repair's scope: the brief's
one-line fix, applied to the
size-1 branch only. The within-
cluster per-root eta^2 (k > 1) is
formed from V u with u a projector
column; its scale is likewise
arbitrary in principle. No deciding
or regression point routes a
mis-scale through it on this
record (CB-1..CB-5, the Gate-67
regression, and Step 2(c)'s four
points all reproduce exactly), and
the brief bars other changes; a
general scale-invariance pass over
the remaining branches is a
scoping question for the lineage,
not part of this repair.

## SPEND (caps 60 / 8,000 / 1,500)

Phase 793: audits 8; screens 0;
refined 28 (CB battery 11 mp_point
reads + 3 teeth classifier calls;
Step 2(c) 8; panel re-run 6).
All inside caps. Wall: CB ~0.4 min,
Step 2(c) ~2.5 min, panel ~2.1 min,
R3 + assembly < 0.1 min — far inside
the 48 h fence. (792's banked spend
stands: 32 / 23,226 / 637 against
its own caps.)

## DELIVERABLES

results/p793_ec_cb.json (+ .log),
results/p793_step2c.json (+ .log),
results/p793_panel.json (+ .log),
results/p793_r3.json,
results/p793_verdict.json, this
memo. Work: work/p663_mp.py (the
repaired classifier), work/
p663_tolerances.json (byte-identical
copy), work/p793_ec_cb.py,
work/p793_step2c.py, work/
p793_panel.py, work/p793_r3.py,
work/p793_verdict.py.

DESK: NO DATA CONTACT.
