# Phase 1086 — THE CORRECTLY-AIMED REDESIGN — MEMO

**Charge:** ledger entry 2158 (phase 1085's priced
successor, charged by the parent's disposition on
its memo — a committed construction at 1083's
measured envelope). **Verdict: H1 — BDR READS 0.0
AT THE KILL RADIUS ON THE NEW PATH, THE QS RECORD
HOLDS, AND FAST CARRIES OUTRIGHT** (detail in
`p1086_verdict.json`; registration
`work/p1086_registration.md`; entry controls
`p1086_stage0.json`; construction
`p1086_construction.json`; the new path
`p1086_path.json`; the QS record
`p1086_qs_record.json`; the probes
`p1086_probes.json`).

**One-line anatomy:** the batch that carried the
redesigned path's last FAST debt acted through
one factor — df at the slice β_s, the only
β_s-dependent factor of its first radial jet JB1
— and re-placing the batch's segment so the
slice IS the segment's lower endpoint makes that
factor exactly zero; with JB1 ≡ 0 at the kill
radius the BDR channel is closed by
construction, the quasi-static record survives
the re-placement intact (28/28 debt 0), and the
fastest registered schedule, which failed with
12 kills all on that channel's slice, now
carries with debt 0 on every slice — not one
f64-bad event remained to adjudicate.

## Scope receipts (on the face, as charged)

- **V-a′:** all TD reads are in the CENTRE-FIXED
  frame. No verdict here transfers to a
  translating pose.
- **996 receipt:** a TD carry is a LEGALITY
  statement, not persistence; 982's member's
  equilibrium question is inherited, not
  addressed.
- **Gate-69 inheritance:** the pose is built on
  982's member, whose continuum defence Gate-69
  REFUSED (entry 2041). Every instant inherits
  the comb. **Gate-70 is not engaged.** The TD
  leg's scope is Tier D (192 radii × 26
  directions, 7 slices) — SAMPLED strength, the
  strength of 1018/1022/1032/1034/1066/1068/
  1081's TD reads. The QS audits are the
  governing extended form through the true
  frame. No continuum or interval claim is made
  by any number in this phase.

## Entry controls (stage 0) — ALL PASS, diff 0.0

REPRODUCTION class, same code path as
1081/1083/1085 (the phase-local machinery is
1085's copied verbatim with only spend plumbing
redirected, caps changed, identifier renames,
and header provenance — verified by normalised
diff at registration: the caps lines are the
only non-rename difference in the lib, and the
td diff is renames plus header prose). Spend:
14 audits / 756 screens / 12 refined — the
registered expectation to the unit.

- **EC-1086-PATH:** the loaded redesigned path
  equals `p1068_path.json`'s record exactly —
  140 writes, max deviation 0.0, minimum turn-on
  width 0.050000000000000044.
- **EC-1086-FAST:** T = 31 reproduces
  `p1068_probes.json`'s T31.0 entry EXACTLY:
  carries False, debt_post_mp_total 12,
  per-slice {u = 0.2113…: 12, else 0}, per-slice
  debt_f64 equal at all 7 slices.
- **EC-1086-T100:** T = 100.0 reproduces the
  T100.0 entry EXACTLY: carries True, debt 0 at
  all 7 slices.
- **EC-1086-JBB** (pure algebra, uncharged): the
  batch (writes 24–27) amp_derivs at β_s equal
  1083's recorded values ((f, df, ddf) =
  (0.019864561731870838, +8.175344405700532,
  +2045.4415106171662) for each write); the
  batch's JBB at the kill radius is exactly 0.0
  in every profile; the total JBB there is
  exactly 0.0; no other write has a nonzero
  |ddf·CONTRIB| at the radius; AND the full JB
  vector at the kill radius equals 1085's
  JB_at_kill record (diff 0.0) — JB1 as
  recorded: σ +23.415012967815173,
  a +0.19994133481604803, m −1.5309938059134554,
  S −12.607173484325369.
- **EC-1086-BDR31:** 1085's T = 31 channel
  record reproduced in full — IC-1 at T = 31
  float-exact (full and empty masks, diff 0.0);
  all 56 masked reads (14 distinct masks ×
  dirs 4/9/12/17) equal `p1085_decomp.json`'s
  stored reads (diff 0.0); the per-direction
  telescoping / leave-one-out / alone shares
  equal `p1085_verdict.json`'s decomposition
  (diff 0.0); the summed defect_sum
  (0.06880671531108393) and summed telescoping
  shares equal the verdict's summed entry —
  the summed BDR share == 0.9991500069687148,
  the charge's named figure.

## Stage 1 — the construction (pure algebra)

The batch is identified from the record exactly
as pre-registered (indices 24–27, profiles
[sigma, da, dm, dS], centre 24.2656185899,
segment [1.01, 1.06]). The aim baseline on the
old path reproduces EC-1086-JBB's JB_at_kill
(diff 0.0, internal consistency). The
pre-registered placement — 1083's search record
"u=0.0 w=0.05" — is constructed by 1083's own
arithmetic (segment floats [1.016746824526945,
1.0667468245269451] built as (β_s − 0.0·0.05,
+ 0.05); f_d from the machinery's amp_factor at
β_d) and passes the ENTIRE verification battery
(`p1086_construction.json`, checks all true):

- segment floats equal 1083's record exactly;
  width 0.050000000000000044 (C1 on both
  readings — no I-1083-1 ambiguity at this
  width);
- C2: the batch's amp factor at β = 1.0 is
  exactly 0.0 — the path still starts at 982's
  member;
- C4: f_d == 0.9801354382681292 (1083's banked
  float, diff 0.0) and the assembly deviation
  max |f_d·J′ − J| over the batch's 12 jet
  components at β_d == **0.0 exactly** — the
  design instant is preserved bit-exactly, not
  to rounding;
- C3 (re-aimed): the batch's df at β_s is
  exactly 0.0 on the branch read AND on the new
  path's own amp_derivs (which read (0, 0, 0)
  for each batch write at β_s — the slice is
  the segment's lower endpoint); ddf likewise
  0.0;
- slice identity: Schedule(31).beta_jets(u·31)
  returns β_s as a float — the aim read is
  taken at the auditor's own evaluation point;
- **THE AIM: JB1_new at (β_s, kill radius) ==
  0.0 exactly in all four profiles** (σ, a, m,
  S all read 0.0, against the old path's
  +23.415 / +0.1999 / −1.531 / −12.607), and
  the BDR term table at the FAST slice jets
  (sc·JB1_new·β̇ per profile) is exactly 0.0
  everywhere. The aim was verified BEFORE any
  QS audit was spent, per the charge's stop
  rule — it did not fire;
- the dirty set, measured by float-exact spec
  comparison over the enlarged 28-point grid,
  equals 1083's recorded 24-point set exactly;
  the spec-identical set is {1.0, 1.005, 1.01,
  1.06} as registered;
- the envelope test on stage 0's ACTUAL spend:
  14 + 48 + 14 (+0 reserve audits) = 76
  audits; 756 + 20,304 + 712 + 56 = 21,828
  screens; 12 + 2,976 + 30 = 3,018 refined —
  inside caps (85 / 22,500 / 3,100) on every
  unit.

Disposition: POSED. The new path was banked
(`results/p1086_path.json`) before any audit.

## Stage 2 — the QS record: HOLDS

Fresh deciding audits (audit_instant_true992,
true frame, governing extended form) at all 24
dirty points; the 4 spec-identical points
inherit 1068's banked record. **Every fresh
audit reads debt 0 with reposed_ok True** —
28/28 points debt 0, the record holds
(`p1086_qs_record.json`: fresh 24, inherited
4). The design instant β_d = 1.06 is among the
inherited points (its preservation is stage
1's algebra: deviation exactly 0.0). One read
worth naming on the face: the fresh audit at
β_s itself — the point where the assembled
spec changed most (the batch reads off there
on the new path, 1.99% on on the old) — returns
Tier_M_nonvac 3.3925017755485344e-14,
float-identical to the banked grid value at
that point; the audit's nonvac floor is
attained at radii the batch does not touch.
No break, no guard stop, no repair (none is
permitted in this genus). Stage-2 spend:
48 audits / 20,305 screens / 2,976 refined.

## Stage 3 — the deciding probes

Two full Tier D schedule reads on the NEW path
(`p1086_probes.json`):

- **PROBE FAST (T = 31) — CARRIES OUTRIGHT.**
  debt_post_mp_total **0**; per-slice post-mp
  debt 0 at all 7 slices; debt_f64 0 at all 7
  slices — there was not one f64-bad event to
  adjudicate (stage-3 refined spend: 0). The
  old path's read at the same schedule: total
  12, all on u = 0.2113, all at
  r = 24.2656185899. The kill slice's Tier M
  nonvac on the new path reads
  2.719979397203156e-14 (a slice statistic,
  reported as read; the deciding number is the
  debt, 0).
- **PROBE T100 (T = 100.0) — CARRIES**, debt 0
  at all 7 slices, the carry control clean.

Stage 3(b) did not run: it is conditional on a
FAST failure, and there is none. The DEV
residue (1085: 0.085% of the defect) does not
surface at FAST on the new path — at debt_f64
0 there is nothing for it to surface as; no
stronger statement is made.

## What H1 settles, and what it does not

The redesigned path's T* bracket stood at
(35.88735758884336, 41.54523982933913] (1081),
with FAST (T = 31) failing below it. FAST is
the fastest schedule in the registered set;
the new path carries it, so **the pose now
carries at every registered schedule and
T* ≤ 31** — the bracket's question is closed
from below the registered set, and the binding
constraint that set it (the BDR cluster) is
removed at construction, not absorbed at a
margin. What is NOT settled: the member's
continuum defence (Gate-69's refusal is
inherited by every instant of this pose,
unchanged); persistence (the 996 receipt);
anything about a translating pose (V-a′); and
the value of T* itself below 31 — no current
read names the next setter.

## The successor (H1's registered consequence)
## — priced, not charged

**The sub-FAST T* descent:** bracket the new
T* below 31 by geometric descent in the
lineage's probe form (each probe a full Tier D
schedule read, ≈ 7 audits / ≈ 350 screens /
adjudication refined at the failing probe's
measure). Five probes at ratio 0.8 (T = 24.8,
19.84, 15.872, 12.6976, 10.15808) cost
≈ 35 audits / ≈ 1,750 screens / refined at the
first failure's adjudication count (FAST's old
measure was 12; budget ≤ 60) and bracket the
crossing to ratio 1.25 wherever it lands in
[10.16, 31]; if all five carry, the descent
extends at the same rate and the setter lies
below 10.16. The first failing probe's kills
are QS-attributed in the same run, so the new
setter is named by the descent itself. That
registration must also decide the schedule
set's own question — FAST was defined as the
fastest REGISTERED schedule; schedules below
31 are new registrations, not extensions of
this phase's bars.

## Incidents and spend

- No incidents, no amendments, no guard stop,
  no cap approach, no deciding read repeated
  or lost. (The p752 RuntimeWarning in the
  logs is inherited machinery noise, present
  across the pose phases.)
- **Spend: 76 audits / 21,761 screens / 2,988
  refined** — inside caps (85 / 22,500 /
  3,100). By stage: stage 0 = 14 / 756 / 12
  (the registered expectation to the unit);
  stage 1 = 0 (pure algebra); stage 2 =
  48 / 20,305 / 2,976 (24 audits at the
  uniform rate; screens 1 over the rate
  estimate, inside the registered headroom);
  stage 3 = 14 / 700 / 0. One append-only
  spend file, `results/p1086_spend.jsonl`, in
  this phase's own directory (path verified at
  registration), with the QS scratch mirrored
  by sync_qs after every audit. The guard was
  consulted before every QS audit (2 / 900 /
  150) and before every probe (7 / 400 / 50),
  and `charge1086` charged before every slice
  pass and every BDR31 read (entry 2132: at or
  below the smallest registered read unit of
  each sweep).

## Files

- `results/p1086_stage0.json` — the entry
  controls (all pass, diff 0.0), the reproduced
  schedule summaries, the kill-slice events,
  the EC-1086-JBB record, and the BDR31 reads
  with their shares.
- `results/p1086_construction.json` — the
  batch identification, the aim baseline, the
  full verification battery, the envelope
  test, the disposition.
- `results/p1086_path.json` — THE NEW PATH
  (banked): 1068's redesigned path with the
  BDR batch (writes 24–27) re-posed on the
  u = 0 segment [1.016746824526945,
  1.0667468245269451], jets J/f_d.
- `results/p1086_qs_record.json` — the
  28-point QS record (24 fresh + 4 inherited),
  holds True.
- `results/p1086_probes.json` — FAST and T100
  on the new path (both carry, debt 0).
- `results/p1086_verdict.json` — H1, the
  deciding reads (JB1 before/after, both
  probes old vs new), spend vs caps.
- `results/p1086_spend.jsonl` — the spend
  file; `results/p1086_stage0.log`,
  `results/p1086_stage2.log`,
  `results/p1086_stage3.log` — the run logs.
- `work/p1086_registration.md`,
  `work/p1086_lib.py`, `work/p1086_td.py`,
  `work/p1086_stage0.py`, `work/p1086_stage1.py`,
  `work/p1086_stage2.py`, `work/p1086_stage3.py`,
  `work/p1086_stage3b.py` (written, unrun —
  its condition did not arise),
  `work/p1086_verdict.py`.

*Standing reminder: this is a pose-form,
centre-fixed-frame, legality-only construction
on Tier D, on a member whose continuum defence
stands refused. It removes — by construction,
at exactly zero — the β̇ derivative-jet channel
that carried the redesigned path's last FAST
debt, verifies the removal before spending an
audit, re-verifies the quasi-static record at
every point the re-placement touches, and
reads the fastest registered schedule carrying
outright. It defends nothing, banks no new
member, and engages no gate. The pose line's
open question is now the value of T* below the
registered schedule set, priced above.*
