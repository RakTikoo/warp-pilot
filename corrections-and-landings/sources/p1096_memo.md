# Phase 1096 memo — THE CARRIER SOLVED AT THE ADDRESS

Charged at ledger entry 2169 as a stage-0
kill-test under the Intake-62 discipline (caps
3,000 screens + 1,200 refined). Registration:
`p1096_registration.md` (no amendments).
Records: `p1096_stage0.json` (entry controls),
`p1096_anatomy.json` (the start anatomy + the
frozen scale table), `p1096_design.json` (the
ascent: full evaluation log + candidate
states), `p1096_reads.json` (the deciding true
read, clause assembly, banking disposition),
`p1096_spend.jsonl` (mirrors: stage0_controls,
anatomy, design, reads). Verdict: **S3** —
`p1096_verdict.md`. Nothing banks; 1084's bank
stands unedited, and the joint bank and 1080's
amplitude-first state also stand unedited.

## 1. What was asked

Every carrier attempt on 1084's far-side bank
before this phase either GRAFTED a train onto
it (1091: the full 72-jet family,
certificate-in-loop, absolute-normalised
coordinates, transplant-seeded — X3) or
TRANSPLANTED 1080's solved train onto it
(1093 absolute: a non-perturbative overwrite,
response negative and quadratic; 1094 relative
units: B tamed at every rung, level response
negative at every amplitude). 1094's anatomy
named the transplant's failure as
address-specificity: u* was solved against the
joint base's attaining cells 4/5, and at this
base's attaining cells 1/8 its first action is
to erase the base's small positive minimum.
This phase is the construction the transplants
skipped: SOLVE the carrier row set at cells
1/8, on this host — in the family's pure form
(j0-only, 24 coordinates: 1080's solved train
had five nonzero jets, all j0) and in the
host's own units (relative units: train =
rho_F * (w . SCALE), rho_F =
0.0016488814255649817, so w ~ O(1) is
perturbative on this host per 1094's datum),
with the two-sided band in the loop from the
start (1091's 286-row set verbatim: T rows at
A_DESIGN = 2e-08, BAND top 1e-06, BCAP at
1.1e-08, FD/FM at the bank's own floors, MG
guards), by exact-evaluation coordinate ascent
(1080's Amendment-A1 instrument). Kill
question (S1/S2/S3): can a carrier solved at
the address hold sampled_D >= 1e-08 at cells
1/8 without breaking the bank's floors or
definedness?

## 2. Entry controls (p1096_stage0.json)

ALL PASS, first attempt. EC-A exact (all three
files round-trip; carrier_spec(joint, u*) is
the amplitude file; carrier_spec(far-side, 0)
and this phase's spec_of(0) are the far-side
bank file; rho_F arithmetic exact). EC-BASE
(REPRODUCTION, diff 0.0): the far-side bank's
true read reproduces 1084's banked record
exactly — 0 undefined legs; floor_proper
-0.0004637862470357366; floor_D_finite
-6.943061650020158e-10; sampled_D at cells 1/8
= 1.4582506127388126e-12 /
1.458250612746034e-12, B_D 6.957644156147545
e-10 / 6.957644156146082e-10. EC-GENUS
(COMPARISON): the amplitude file's true read
reproduces 1080's design_lam1 record inside
the 1e-09 bars (cells 4/5 D sampled
3.9155742335208346e-08 — the genus builds
amplitude where it is solved). EC-TRANSPLANT
(COMPARISON): the partial read of
carrier_spec(far-side, u*, rho_F) at cells 1/8
reproduces 1094's R_lam1.0 record inside the
1e-3 rel bars, definedness exact — delta
-1.4580065356374348e-12 < 0, the transplant
failure this solve must not repeat in disguise.
EC-F clean (sixteen foreign spend files
unchanged; own advance exactly 408 refined /
0 screens = 183 + 183 + 42).

## 3. The anatomy (p1096_anatomy.json)

F64 route, steering strength; one full
touched-set evaluation at w = 0. Identical to
1091's start, as it must be (same base, same
row set): start merit sqrt(18) = 4.2380
exactly (the 18 T rows at residual -1; FM 2/10
violated by surrogate dust -1.268e-12 at cells
0/9, whose true floor is exactly at the bar —
steering-side only). B at cells 1/8 is
SAFETY*tay-dominated on both legs (sec 19-20x
smaller); the tay shares are radial — D leg
Lr 1.77e-10 / Lrr 1.61e-10 (of tay 3.48e-10),
m leg Lr 1.22e-04 / Lrr 7.31e-05; angular terms
negligible — 1087's corrected channel,
confirmed again on this base. The bank's D3n
maximum over the touched set is
1.225642341637764e-10 (at (2.6525,
0.5497787143782138)): the BAND top is ~4
orders away everywhere; the level must be
CREATED at cells 1/8, not redistributed. The
scale table froze from this evaluation.

## 4. The design (p1096_design.json)

345 exact evaluations (of the 420 budget; all
four registered sweeps completed — the budget
was not the binding constraint), 280
non-failed, 65 failed (vacuum /
steering-undefined; merit = inf, recorded,
never a pass). The incumbent's merit fell
4.238011465788341 -> 4.235248399856992 (eval
303, an s3 dm c1 j0 probe): the T rows remain
essentially the whole merit (incumbent min row
-0.9999, 20 rows violated — the 18 T rows plus
dust-level FM/BAND items). The incumbent's w
is nonzero only in the dm j0 block (all six
centres, |w| <= 0.0121) and the dS j0 block
(|w| <= 0.0037): a small, smooth, level-type
train — and its surrogate record already shows
the shape of the outcome: sampled_D at cells
1/8 2.013e-12 (x1.38 over the bank), B_D
4.544e-10 (DOWN from the bank's 6.958e-10),
surrogate floor_D -6.621e-10 (better than the
bank), surrogate floor_proper -0.000463888
(1.02e-07 below the bank, attained at cells
2/7).

No evaluated state was surrogate-AMP-true
(FIRST_AMP: none). The sampled_D record at
cells 1/8 over the ascent:

- ceiling over all 345 evaluations: 1.1607
  e-11 (eval 8, a sweep-0 da uniform-j0
  probe) — with B_D 8.878e-09 and the
  surrogate floor_proper at -inf (an m-leg B
  divergence elsewhere in the zone). The next
  four ceiling states (1.152e-11..1.158e-11,
  evals 6/7/9/29/30) are the same sweep-0
  uniform family at B_D 8.6e-09..1.9e-08 and
  floor_proper -0.070..-inf. Every state that
  touched ~1e-11 paid for it with the m leg.
- only 8 evaluations reached sampled >=
  1e-11; NONE reached 1e-10, at any relative
  amplitude in [1e-3, 3], in any of the 24
  j0 directions or the 8 uniforms.
- best among the 74 Pareto-safe states (both
  surrogate floors at-or-better than the
  bank): 2.47693e-12 (eval 243, an s2 dS c4
  j0 probe) — x1.70 of the x6,858 needed.
- the surrogate clause set (AMP with BCAP /
  FD / FM) was satisfied at ZERO evaluated
  states.
- read-list item (iv)'s population: the best
  FAILED state's T-point D3n minimum was
  3.73e-12 (eval 302) — no failed state
  carried a positive profile at the target,
  so item (iv) is vacuous on the merits, not
  on a bookkeeping technicality.

## 5. The deciding read (p1096_reads.json)

One fresh true read (items (ii)/(iii)/(iv)
vacuous). The incumbent, on the true route:
0 undefined legs; sampled_D at cells 1/8 =
2.0130777744899164e-12 / 2.013077774497927e-12;
B_D there 4.5435564519537624e-10 /
4.5435564519531927e-10; floor_D_finite =
-6.621398417017853e-10 (FLOOR_D_84 ✓, MAT_D ✓);
floor_proper = -0.0004638883499540465
(FLOOR_P_84 ✗ by 1.02e-07, attained at cells
2/7 — m sampled -4.3939531217329437e-05, B_m
0.00041994881873671705; MAT_P ✓). AMP ✗.
Clauses: DEFINED ✓, AMP ✗, FLOOR_D_84 ✓,
FLOOR_P_84 ✗, MAT_D ✓, MAT_P ✓ — S1 fails on
AMP and FLOOR_P_84; S2 fails on AMP. **S3.**

SURROGATE FIDELITY AT THE DECIDING READ:
floor_D agrees to 6e-18 absolute (surrogate
-6.62139842299842e-10 vs true
-6.621398417017853e-10 — a 9e-10 relative
agreement at a 1e-10-scale quantity);
floor_proper to 5.8e-13; sampled_D at cells
1/8 to 2e-14 relative. The certificate-in-loop
instrument's faithfulness (1080/1087/1091)
extends to this base and this family: what
failed is not the steering.

## 6. Reading of the result — the ceiling is
## the host's, not the search's

Three measured facts, in order of strength.

(1) THE LEVEL RESPONSE AT CELLS 1/8 TOPS OUT
AT ~1e-11 ON THIS HOST, IN EVERY COORDINATE
SYSTEM TRIED. 1091 (full 72 jets, absolute
units): ceiling 4.531e-11. This phase (j0-only,
relative units, two decades finer at the
perturbative end): ceiling 1.1607e-11. 1093/
1094 (the transplant, both unit systems):
negative at every amplitude. The three
searches disagree about everything except the
conclusion: no carrier train in this family
raises D3n at the far-side bank's attaining
cells past ~1e-11 — 860x below the 1e-08
target at the very best (destroyed-floor)
state, and x2,770 below it at the best
Pareto-safe state — while on the joint base
the same genus, solved the same way, reached
3.9e-08. The deficit is not in the family's
richness (72 jets did no better than 24), not
in the unit system (relative units held the
perturbative regime and changed nothing
decisive), and not in the search resolution
(the fine ladder found the same ceiling the
coarse one did, from the other side).

(2) WHAT RELATIVE UNITS DID BUY IS REAL, AND
IT IS NOT LEVEL. The incumbent is a genuine,
if small, Pareto-style improvement on the D
side: at cells 1/8 the level rose x1.38 while
B_D FELL x0.65 and floor_D improved — the
in-loop B rows and the host-scaled steps kept
the variation tame in a way 1091's
absolute-unit search did not (its incumbent
paid x183 in B_D for its ceiling state; this
phase's failed-evaluation rate was 65/345
against 1091's 113/420). The m leg is where
even this small train pays: floor_proper
degraded 1.02e-07 at cells 2/7 — a dust-level
breach of a zero-headroom bar, not an
explosion (MAT_P holds with 10x room). The
far-side bank's floors are defended at
near-zero headroom, and every train that
moves the D level at all moves the m level
somewhere by ~1e-07. But this is a footnote:
even with FLOOR_P_84 waived, AMP fails by
~5,000x. The binding obstruction is the level
ceiling of fact (1).

(3) THE TWO BASES' DEFICITS REMAIN
NON-COMPLEMENTARY, NOW FROM THREE SIDES.
1091's sentence stands and is strengthened:
the joint base has the response and not the
floors; the far-side bank has the floors and
not the response. This phase removes the last
coordinate-system excuse for the far-side
side of that sentence — the response is absent
at this address in the host's own units, in
the family's pure form, with the certificate
in the loop. A far-side amplitude construction
would need a NEW mechanism (per the anti-loop
rule), and the datum it must answer is now
triply measured: the ~1e-11 level ceiling at
cells 1/8 across the full ladders of 1091 and
1096 and the transplant ladders of 1093/1094.

SUCCESSOR — per the charge's S3 branch, the
certificate-in-loop CAMPAIGN on the JOINT base
(1087's successor (a)) stands as the gap
line's successor: ~15,000 screens + ~2,000
refined, D side closable on 1087's evidence
(amplitude held at 3.33e-08 with B_D cut x74
already at stage-0), m side a ~670x level
problem not expected to close at that price.
It is the parent's to charge; nothing in this
phase reopens the far-side carrier in any
unit system or jet subset of this family.

## 7. Incidents

None. All entry controls passed on the first
attempt; no amendment was filed; the deciding
read was taken once; no read was skipped by
reserve (refined at close 591 of 1,200 — three
further reads would have fit had the read
list named them); 65 steering-side failed
evaluations are recorded in the design log as
failed, never as passes. Trial states are
reported as trial states throughout
(I-1056-3).

## 8. Spend

| stage | screens | refined |
|---|---|---|
| entry controls (EC-BASE 183 + EC-GENUS 183 + EC-TRANSPLANT 42) | 0 | 408 |
| anatomy (1 full evaluation) | 4 | 0 |
| design (345 exact evaluations) | 1,263 | 0 |
| deciding true reads (1) | 0 | 183 |
| **total** | **1,267 / 3,000** | **591 / 1,200** |

Foreign spend files (1056/1061/1064/1065/
1067/1069/1073/1075/1077/1080/1082/1084/1087/
1091/1093/1094) byte-identical at phase close
(md5 in the reads record). No ledger append
was made by this phase. Nothing here changes
982's standing or Gate-69's refusal.
