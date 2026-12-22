# PHASE 1160 MEMO — THE B1 RE-RUN UNDER THE
# AMENDED GUARD (ENTRY 2256)

**VERDICT: B2 STOP.** Both ladders pass rung 1
under the amended guard — the rung that stopped
1137 and 1138 is immaterial under entry 2256's
terms, exactly as the amendment's evidence said
(gate DEC share 4.31% / 4.32%, counts flat, the
key far above its floor). Both ladders then
TRIP the amended guard at rung 2, on the SHARE
limb: the rung-2 step spends ~15.8% of the gate
DEC key's standing level in a single rung
against a 10% per-rung cap, and 20.09% / 20.12%
cumulatively against the 20% cumulative cap.
The step-family continuation from ladder A's
rung-1 landing searched the full 1139 region
at the rung-2 target — 369 candidates by direct
reads — and found NO amended-clean candidate;
its best member, (a, b) = (-0.8, -0.8), still
spends 13.46% of standing in the rung. The
deepest all-amended-clean state is rung 1 of
either ladder (tau_3 = 98.23873207047686 on
route A), a x1.26 fall — short of the x3 bar
for B2p and far short of x10. The genus
re-closes under the amended terms with the
anatomy below. No further amendment is
proposed (entry 2257's term).

## 1. Entry controls (registration S.2)

ALL PASS. EC-A1 (reproduction): identity, 376
writes, 3 s_redesigns. EC-B (reproduction):
the baseline certificate reproduces 987's bank
and 1133's banked baseline at diff 0.0 (Lambda
= tau_3_Lrr = 124.23316547102235, floor_m =
-366.3800466848893, wrapper == cell_
certificate); the coupling reproduction matches
1133's banked kappa for all four writes on
every quantity at diff 0.0 (w100 at delta =
0.2: 128.72941810137127); invariance exact.
EC-G (reproduction): the standing guard keys
reproduce 982's banked recount rows at diff
0.0 at both scopes, and the registration's
S.1 table equals the bank it was taken from.
EC-R1 / EC-R2 (reproductions): 1137's and
1138's rung-1 certificates and guard deltas
reproduce at diff 0.0 — and both banked rung-1
states evaluate AMENDED-CLEAN under S.1, as
entry 2256's evidence predicted. EC-T
(reproduction): four of 1139's banked
candidates (the member control; the best
extension candidate (-0.8, -0.8); a bad-count
candidate (0.15, 0.4); a fail-only-on-gate-dec
interior candidate (-0.4, -0.4)) re-scored by
direct reads at diff 0.0 against 1139's filed
deltas. EC-X (comparison): 1139's search-path
member-control deltas vs 1137's rung-path
filed deltas — max abs diff 0.0 against the
1e-12 summation-order bar. Both ladder tables
re-derive at diff 0.0 from the banked steps.
Spend for stage 0: 104 refined / 4 screens.

## 2. The ladders under the amended guard

Every certificate read in-model at every rung
read (tau_3 deviations 0.138 / 0.139 at rung 1,
0.553 / 0.557 at rung 2, against the 1.242
tolerance): the smooth coefficient's response
tracks its linear model exactly as it did in
1137/1138. Nothing on the certificate side
ever faltered; the guard is the whole story,
as it was before — now under the amended
terms.

LADDER A (1137's minimum-norm step):
- Rung 1 (lambda_100 = 0.8): tau_3 =
  98.23873207047686, floor_m =
  -314.36797639460093. AMENDED-CLEAN. Gate
  DEC 2.632792760609993 -> 2.519314551318483
  (delta -0.11347820929151009; rung share
  4.310183884933589%; cum share the same; no
  limb near tripping). Beta1 DEC RISES
  (+0.02598353167093781). Counts 0 throughout.
- Rung 2 (lambda_100 = 0.6): tau_3 =
  71.96779246332073, floor_m =
  -261.8026530869809, in-model. TRIP:
  * gate DEC 2.519314551318483 ->
    2.1038296936109275 (delta
    -0.4154848577075554): rung share
    15.78114555477931% > 10% AND cum share
    20.0913294397129% > 20% — both share
    limbs.
  * beta1 DEC 0.6386536988556861 ->
    0.5061058984627611 (delta
    -0.13254780039292502): floor limb (the
    literal reading registered in advance —
    the key stands below the 1.0 floor) AND
    rung share 21.634446639043833% > 10%.
  Ladder A halts. Clean landing: rung 1.

LADDER B (1138's guard-constrained step):
- Rung 1 (lambda_100 = 0.8): tau_3 =
  98.31371925740623, floor_m =
  -314.517937893375. AMENDED-CLEAN. Gate
  DEC delta -0.11384881676945646 (share
  4.32%). The constrained proportions buy
  nothing measurable over ladder A under the
  amended terms, as 1139's ray anatomy said
  they would not (the drop is w100-carried).
- Rung 2 (lambda_100 = 0.6): tau_3 =
  72.11627713270182, in-model. TRIP:
  * gate DEC 2.5189439438405365 ->
    2.103132248589046 (delta
    -0.41581169525149075): rung share
    15.793559655456935% AND cum share
    20.11782013173836%.
  * beta1 NEC/WEC 0.9079724379595085 ->
    0.907249865268663 (delta
    -0.0007225726908455243 each): floor limb
    only (share 0.0796%) — the literal
    reading binding on a 7e-4 decrease, as
    registered in advance.
  * beta1 DEC 0.6341837419303962 ->
    0.49840966919472396 (delta
    -0.1357740727356722): floor limb AND
    rung share 22.161038680822542%.
  Ladder B halts. Clean landing: rung 1.

The full per-key amended tables for every
rung are filed in p1160_rungs.json.

## 3. The continuation (1139's step family)

Route A (the deeper clean landing) from
rung 1; target rung 2 (lambda_100 = 0.6,
f = 0.46249927550134346, tau_3_pred =
72.5211913497946, T = kappa_L . dlambda =
-51.7119...). Candidates scored by direct
guard reads at both scopes, amended status
evaluated against the route's rung-1 state:
- Coarse grid G^2: 225 candidates, 0 clean.
  Best by gate-DEC delta on the grid sat at
  the (-0.4, -0.4) corner, improving toward
  it (1139's anatomy repeating at the deeper
  target).
- Quarter-offset refinement (8): best
  overall (-0.4375, -0.4375), gate DEC delta
  -0.374794333414612 (rung share
  14.235618504503017%; cum share
  18.545802389436605%) — the rung-share limb
  alone trips it.
- Extension (1139's strips + corner to
  -0.8; run under 1139's trigger — see
  I-1160-1): 136 candidates, 0 clean. Best
  overall (-0.8, -0.8): gate DEC delta
  -0.35443897857447526 (after
  2.1648755727440077; rung share
  13.462471633823359%; cum share
  17.77265551875695%) — the rung-share limb
  alone trips it on the gate scope; it also
  trips the beta1 NEC/WEC floor limb
  (delta -0.018222007126068362 each).
TOTAL: 369 candidates at the rung-2 target,
0 amended-clean. The continuation is BLOCKED
at rung 2; targets 3-5 were not posed (the
route cannot advance past a blocked rung).

## 4. Anatomy — why the amended guard binds

The amendment absorbed rung 1 exactly as
designed (4.3% against a 10% per-rung cap).
What it cannot absorb is the rung-2 step's
shape, and the reason is 1139's ray anatomy
operating at one rung's depth: below
lambda_100 ~ 0.85-0.9 the gate DEC minimum is
attained on direction 19's branch, which
falls at ~1.6 per unit lambda_100 and is
w100-carried — insensitive to the other
writes' proportions (ladder B's constrained
step, built to hold DEC flat, lands within
0.0004 of ladder A's rung-2 DEC value). The
step family's compensation (1139: it raises
the whole directional bundle) is real but
bounded: over the family's full searched
region it buys the rung-2 gate-DEC spend
down from -0.4155 (the ladder) to -0.3544 —
a 15% improvement against a cap that needs
the spend at -0.2633 or better (36% down).
And the per-rung limb is not even the
deepest wall: ladder A's rung-2 CUMULATIVE
spend is 20.09% — the cumulative cap is
exhausted by rung 2 on the ladder's own
path, so no re-chunking of the same travel
into smaller steps reaches x10 either; the
remaining rungs (lambda_100 0.6 -> 0.132)
must spend more DEC on direction 19's
branch, against a cumulative allowance that
is already gone. The floor limb never binds
at the gate scope (the key stands at 2.10-
2.16, floor 1.0) and the bad counts never
move (0 in every read of this phase): what
refuses the x10 step at B1, under the
amended terms as under the original ones,
is the SIZE of the centre DEC spend — the
level/variation coupling in guard form,
now measured against a materiality standard
instead of an absolute one, and still too
big by a factor of ~1.35 on the best family
member at the second rung.

DECIDED: (a) the amended guard changes the
rung-1 outcome and nothing deeper — both
ladders' rung-1 STOPs of 1137/1138 do not
recur, and the ladders die one rung later on
the share limb instead of the no-decrease
clause; (b) the step family, exhausted at
the rung-2 target over 1139's full region
(369 candidates), contains no member whose
rung-2 DEC spend fits the per-rung cap;
(c) the coefficient itself remains in-model
at every read — the obstruction is purely
the guard's share budget against direction
19's branch slope. NOT DECIDED: nothing
about addresses outside this write family.
REOPENING (unchanged from entry 2218): (a)
a further standards decision by Rakshit —
none is proposed by the parent (entry
2257); (b) a new write handle at B1 outside
the searched family, whose strong channel
is in its gift. REMAINING DISTANCE, for the
record: from the deepest clean state
(tau_3 = 98.23873207047686), x3 needs a
further x2.37 fall and x10 a further x7.91
fall; the measured price of the next rung
of travel, at the family's best rate, is a
13.46%-of-standing gate-DEC spend against a
10% per-rung cap and a cumulative budget
already 4.31% spent — no continuation
within this family is priceable under the
amended terms, because the block is a share
block, not a search block: the region was
searched entire.

END STATE: no state is claimed under the
bars; the member stands at its baseline
build (the ladders' and family's builds are
records, not adoptions). Registration S.4's
final evaluation is not applicable to a
STOP verdict (filed as such in
p1160_final.json, with the deepest clean
state's full amended table attached from
p1160_rungs.json). Gate-69 clause (3) stands
exactly as refused; nothing in this phase
touches the comb beyond the B1 cell and its
guard radius.

## 5. Spend and incidents

Audits 0 / 40; screens 201 / 120,000;
refined 568 / 6,000 (stage 0: 104; ladders:
4 x 21 = 84; continuation: 380, of which
the candidate guard reads' mp adjudications
on flagged candidates are the bulk). One
append-only spend ledger
(p1160_spend.jsonl), mirrored after every
stage, rung and search block; the cap guard
read the cumulative file inside every loop
and before every sweep; no cap was
approached on any axis. After each ladder's
rung-2 halt, the rung script's sequence
assertion refused rungs 3-5 (no reads ran,
no spend charged) — the halting discipline
working as registered.

Incidents:
- I-1160-1 (extension trigger): the
  registration S.3 restated 1139's extension
  trigger as "the best amended-clean
  candidate on the boundary"; the grid +
  refinement produced no clean candidate, so
  that trigger could not fire. The extension
  was run under 1139's original trigger
  (best candidate by gate-DEC delta on the
  boundary, improving toward it — which had
  fired), and the deviation is disclosed
  here. It changed no outcome: the extension
  found 0 clean candidates and the block
  stands at fuller coverage (369 candidates)
  than the registration's narrower trigger
  would have searched (233).
- I-1160-2 (setup transcription): during
  assembly of this phase's library copy, a
  shell heredoc was misrouted and JSON text
  was appended to the tail of p1160_lib.py.
  Detected before stage 0 ran; the file was
  truncated back to the verbatim copied
  library and the amended-guard section
  appended cleanly, after which the library
  passed an identity sanity check. The
  all-diff-0.0 entry controls are the
  evidence no deciding read was affected.
- I-1160-3 (inherited warning): the p752
  RuntimeWarning (invalid value in log)
  appears in reads throughout, as in every
  phase of this lineage; no deciding read
  affected (the diff-0.0 controls are the
  evidence).

Deliverables: p1160_registration.md,
p1160_stage0.json (entry controls + ladder
tables), p1160_rungs.json (per-rung
certificates, guard reads and amended
tables, both routes), p1160_continuation.json
(the family search record), p1160_final.json,
p1160_verdict.json, this memo,
p1160_spend.jsonl; work/ carries the phase
library and stage scripts. No other phase's
records were touched; the ledger was not
appended by this phase.
