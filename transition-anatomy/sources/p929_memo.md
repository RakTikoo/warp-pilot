# PHASE 929 — THE BAND_LEFT CARRIAGE — MEMO

Verdict: **N2 THE CARRIAGE TRADES.**
Registration: phase929/work/p929_registration.md
(E-929-1..10). Verdict record:
phase929/results/p929_verdict.json. Spend
{audits 87, screens 7631, refined 1112} against
caps {120, 18000, 1200}. DESK: NO DATA CONTACT.
NO ledger append.

## The one-paragraph version

The nominated band_left write (pieces[1][0]
shifted delta = -0.020 to 12.5325, shelf_bl =
(12.5506185899, 12.5806185899, 0.40226115248638)
at q = 0.5) was verified at every rung of its
ladder and composed on 924's terminal member.
On the composed member EVERY carriage leg
passes except one: the on-lattice debt is
decided 0 at both scopes, additivity is exact,
floors924 hold at zero spend, the eigenvalue
clause clears, F11 holds. The single failing
leg is the extended form's zone guard (b): the
band_left zone's decided total RISES from the
seed's 91 (gate) / 93 (beta1) to 104 / 104,
the whole excess at one offset radius,
mid 12.5406185899. The edge shift pulls that
radius — which on the seed sits just OUTSIDE
the window, flagged only by stencil spill
(FD 13 gate / 15 beta1) — INTO the widened
left sub-ramp, where it is genuinely
non-Type-I in all 26 directions (FD and the
exact instrument agree: 26 / 26). The member
is therefore NOT banked; 924's terminal
composition remains the standing best.

## Stage 0 — entry (PASS, all checks at diff 0.0)

(a) 923's carried member through build923:
signature canon-equal, legs rt-equal on
SCALARS, floors923 holds at spent [], beta1
debt equal, gate map 52 with frac and ext
blocks equal to 923's banked records; the
neighbour r_nb = 12.6156185899 reads FD 2 at
beta1 / 0 at gate on the base and is
exact-adjudicated clean at beta1 (the baseline
decided block 26 / 26).
(b) 924's terminal member through build923:
legs / objectives rt-equal to its banked comp
records, signature canon-equal, floors924
dict equal and holding at spent [], gate debt
{26, 0, 26}, beta1 debt equal, gate map frac
0.9978070175438597 / bad 26 / ext blocks
equal, eigenvalue summary equal and clearing.
(c) 925's nominated state reconstructed: the
shelf floats equal the nomination record's;
its deciding read reproduces
p925_conf_m020_d150_block.json at diff 0.0
(legs on SCALARS, both step legs
0.9977226720647774 / 0.9974696356275303,
objectives, signature, floors923 holding,
beta1 debt {bad_radii 2, bad_total 30,
doorway 26, inscope 4}).
(d) The level form at q = 0.5 on the
edge-shifted states of BOTH bases returns
0.40226115248638 exactly — the nominated
level is base-independent, as its form
predicts.

## Stage 1 — the verification ladder

Bases: delta = -0.020 holds floors923
outright; delta = -0.010 holds outright;
**delta = -0.0225 is VERIFIED OUTRIGHT** —
its deciding read holds floors923 in full
(spent []), so the registered F8/F9
re-decision never had to run.

Rungs (confirming read + 925's coverage form;
the four 925-covered rungs reuse 925's banked
coverage summaries, the two depth neighbours
were read in full here):

  centre        (-0.020, 0.015)   ACCEPTED
  delta nbr     (-0.0225, 0.015)  ACCEPTED
  delta nbr     (-0.010, 0.015)   ACCEPTED
  also-posable  (-0.0225, 0.0175) ACCEPTED
  depth nbr     (-0.020, 0.0175)  ACCEPTED
  depth nbr     (-0.020, 0.0125)  NOT ACCEPTED

The shallow depth neighbour refuses on its
own floors: floors923 spends F7 (span), F8
(beta1 dense refined) and F9 (beta1 dense
worst -5.597125e+00) — at depth 0.0125 the
shelf is too shallow and the beta1 dense
window collapses somewhere inside it (its
r_bl / r_nb exacts are clean; the failure is
not at the named addresses). The nominated
point (d = 0.015) is verified sharp from
below exactly as 921's doorway ladder was:
0.0025 of depth down breaks the member.

## Stage 2 — the carriage battery

On the composed candidate (924's terminal
state + the nominated write):

- floors924 HOLD, spent []. floors923 /
  floors905 / floors911 / floors915 hold.
- Gate map: bad_total 1 (band_left 1 — the
  neighbour's single FD point), step frac
  0.9999156545209177 = 1 - 1/11856.
- Beta1 FD debt 4 (all at the neighbour);
  beta1 dense step 0.9996626180836707 =
  1 - 4/11856; beta1 dense refined exactly
  1.0; beta1 dense worst
  +8.211979711590172e-08 (the F9 reference
  value, unchanged).
- The exact reads at r_bl = 12.5656185899
  and r_nb = 12.6156185899 are EXACTLY CLEAN
  at both scopes (0 genuine bad directions
  of 26, mp concurring). DECIDED ON-LATTICE
  DEBT: 0 gate / 0 beta1.
- The eigenvalue clause CLEARS (consistent,
  both spacings).
- Tier M legs bit-identical to the seed's
  (gate +2.1117244022261854e-07, beta1
  +8.315388894943352e-08); the ONLY legs
  differing from 924's member are the two
  step legs, both exactly as predicted.
- ADDITIVITY EXACT on every leg: predicted
  FD block tables {band_left 1 gate / 4
  beta1, all other blocks 0} = read;
  predicted decided totals {0, 0} = read;
  step-leg predictions exact.
- F11 HOLDS: r* = 4.5156185899 strictly
  interior to the doorway shelf, the beta =
  1.0 anchor clean, the threshold outcome
  GONE (no onset in (1.1875, 2.0]).
- The q-scan controls (screen form, E-929-8):
  q = 0.25 (level 0.622190813982778): band_left
  FD block {gate 2, beta1 6}, beta1 refined
  1.0, worst +8.211979711590172e-08;
  q = 0.75 (level 0.18233149098998203): block
  {gate 0, beta1 2}, same refined / worst.
  Controls only; the carriage carries
  q = 0.5.

## The extended form — the one failing leg

The fixed-baseline recount (THE SEED = 924's
terminal member; E-929-6):

- Out-of-block decided totals HOLD with
  equality: candidate 74 / 78 = the seed's
  74 / 78.
- Guard (a) no displacement: PASS (every
  candidate-bad decided offset radius is
  seed-flagged or inside a fixed block).
- Guard (c) the cluster shell untouched:
  PASS (exactly the seed's two radii at 26
  per family per scope outside the A1
  blocks).
- Guard (d) unexplained negatives: PASS
  (empty; the flagged points at irr
  4.700973929 adjudicated exact-positive at
  both scopes).
- Guard (e) on-lattice blocks held: PASS
  (doorway 0, band_left DECIDED 0, pairs 0,
  others 0, both scopes).
- **Guard (b) zone totals: FAIL — band_left
  only.** Doorway decided 74 / 78 = the
  seed's; band_right 103 / 104 and cf_17p4
  103 / 104 at their bars; band_left decided
  **104 gate / 104 beta1 against the seed's
  91 / 93**.

The anatomy, per radius (decided form):

  radius              seed    candidate
  mid 12.5406185899   13/15   26/26   <- the excess
  irr 12.5509739290   26/26   26/26
  mid 12.5906185899   26/26   26/26
  irr 12.6009739290   26/26   26/26

(gate / beta1.) On the seed, mid
12.5406185899 lies 0.0119 BELOW the window
edge 12.5525 — outside the window; its
banked counts (FD 13 / 15) are the stencil
spill of the edge. The shift moves the edge
to 12.5325, and the radius falls inside the
widened left sub-ramp [12.5325,
12.5506185899], 0.0081 above the new edge.
There it reads FD 26 / 26 and the exact
instrument confirms 26 genuinely bad
directions at both scopes — the same
sub-ramp-interior phenomenon 922 measured
throughout the analytic class: a bare ramp
interior is non-Type-I at every radius. The
candidate's band_left zone anatomy (FD,
per family): below_shelf 26 (this radius,
mid), shelf_span 26 (irr 12.5509739290),
second_subramp 52 (mid 12.5906185899 + irr
12.6009739290).

So the write does exactly what 925 scoped on
the lattice — it clears the last on-lattice
block at zero floor cost — and pays for it
in the extended form at exactly one offset
radius the shift drags into the ramp. This
is 923's Stage-2 lesson one address further
out: on this ramp the binding constraint was
never the target radius; it is what the
write's own geometry does to its
neighbourhood under honest sampling.

## A control-form note (no decided count affected)

The doorway control at gate scope (E-929-6
(a)) reported FAIL and the recount fell back
to fresh exact reads at every doorway
radius, as registered. The cause is a
comparison-form defect, found on inspection:
at mid 4.2906185899 every direction's
margins are NaN in BOTH the candidate's
read and 924's banked record (the address is
non-Type-I in the strongest sense), and
NaN != NaN tripped the field-equality test.
The genuine-bad sets and mp-bad sets agree
exactly, and the fresh reads reproduced
924's banked doorway decisions at every
radius (26 / 22 / 26 / 0 gate; zone totals
74 / 78 = the seed's). The beta1 control
(irr 4.700973929) passed and its radius was
decided by reuse. Cost of the fallback:
126 extra refined evals; total spend stayed
inside caps. Any future control of this form
should compare NaN-aware.

## What stands, and what would reopen this

924's terminal composition remains the
standing best (on-lattice 26 / 26, band_left
alone). The composed candidate of this phase
is banked read-by-read in phase929/results
(p929_cand_* records) but is NOT carried as
a member: it dominates the seed on the
lattice (decided 0 / 0) and on both step
legs, and is worse than the seed at exactly
one extended-form address.

Reopening conditions, posed for the parent
(not charged here): (i) a band_left write
whose left sub-ramp does not contain the
offset radius 12.5406185899 in its interior
— e.g. a smaller edge shift that still
clears r_bl on the lattice (925's map holds
the base's feasible window on delta in
[-0.020, 0]; the offset radius enters the
window at delta < -0.0118814101, so a shift
in (-0.0118814101, 0) keeps it outside —
but 925's coverage reads found no posable
geometry short of -0.020 on the lattice
side, so this is a new scoping question,
not a rung); (ii) a different transition
kind at the band_left left edge (903's exit
(i), the same exit the analytic branch is
parked at); (iii) a standards ruling on
whether a zone-total guard compares against
the seed's banked FD-based count at an
address the seed never adjudicated — NOT
recommended by this phase: the candidate is
worse there in FD form too (13 -> 26), so
no instrument asymmetry is doing the work.

## Records

phase929/results/: p929_entry.json,
p929_ladder.json (+ the per-rung reads),
p929_base_m0225.json (verified outright; the
replication / re-decision files were never
needed), p929_cand.json (the carriage record:
additivity, decided debt, exacts, summary),
p929_recount.json, p929_guards_cand.json,
p929_debtmap.json, p929_cand_thr_stage.json,
p929_carriage.json (eligibility: every leg
true except extended_leg_confirms;
carried false), p929_verdict.json,
p929_spend.json. No member record banked
(N2). All banked records of other phases
untouched; no running phase disturbed.
