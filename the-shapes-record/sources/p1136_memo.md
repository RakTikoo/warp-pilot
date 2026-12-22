# Phase 1136 — THE VISITED-STATE FIELD AND THE RE-FLIGHT: MEMO

**VERDICT: R3** — the deciding pairs reprice the successor
materially. The dip repair PASSES its guard and banks (the
276-write path is the standing path; QS record re-completed
28/28), and stage 1's measurements land exactly as charged.
But the visited-state field's fixed-point iteration does
not converge in the registered 4 rounds: the dip repair's
own writes opened a NEW deep narrow budget well at
beta in [1.1263, 1.1287] — at the repair segment's lower
edge — and each round's located well moves the schedule's
visited states by ~0.009 in beta, oscillating rather than
contracting. No re-flight was posed: a schedule built on
any round's field visits states ~0.01 away from the located
states, which is precisely the interpolation failure mode
1131 convicted. **The carried densified record stands at
212.8425681004271 (1129).** Spend: 19 audits / 11,565
screens / 1,283 refined against caps 85 / 30,000 / 4,700.

## 1. Entry controls (stage 0) — ALL PASS, uncharged

EC-1136-SPEND (ledger and QS scratch in this phase's own
directory; caps {85, 30000, 4700}), EC-1136-OBJECT (1131's
banked path loads at 224 writes; its QS record holds 28/28;
its field record carries 12.916686866374045 /
25.83337373274809), EC-1136-FLIGHT1131 (1131's flight
reproduced at its deciding points from the primary records:
census 66, mp debt 66, per-slice {0.4: 14, 0.6: 52}, the
kill census {(0.4, 24.4656185899): 14,
(0.6, 24.4906185899): 26, (0.6, 24.500973929): 26}, QS
split 48 motion-carried / 18 frozen-bad, BDR summed tele
share 1.00004).

## 2. Stage 1 — the deciding pairs (spend {0 / 29 / 18})

The deciding points first reproduced through the code path:
JetSchedule reads at 1131's own slice jets reproduce the
banked per-radius bad sets and bad dirs' mm at diff 0.0 at
all three (state, radius) groups.

**Pair A** (u = 0.4's state, beta = 1.1348216613512516,
betaddot = 9.592286075764385e-05, r = 24.4656185899;
ceiling = the flight's own failed betadot
0.012445406457426835): **located bracket
[0.007195000608199889, 0.007389460084097183]**. The
interpolation it convicts: E_interp = 0.024890815403603217
from 1131's field — **the measured interpolation error is
a factor 3.4595x** (the ledger's ">2x" was a lower bound).

**Pairs B** (u = 0.6's state, beta = 1.178050820099292,
betaddot = -0.0007085965588141844, r = 24.4906185899 and
r = 24.500973929): **floor_breaks at both radii** — no
betadot budget exists at that state pre-repair; the frozen
state itself is bad. The interpolation error there is not
a finite factor (E_interp = 0.009282719214709993 against a
state with no budget at all).

**The dip anatomy:** exactly 9 f64-negative directions at
each dip radius at beta_d (18 total, matching 1131's
frozen-bad count), mm from -3.31e-6 to -2.88e-5; **all 18
mp-confirmed kills** (mm_mp negative at every one; worst
-2.8785890553760404e-05 against f64 -2.8785890553760865e-05).
The mesh (frozen_radius_margin at beta_d + {-0.01, -0.005,
-0.0025, 0, +0.0025, +0.005, +0.01}) shows the dip is a
needle in beta: negative ONLY at beta_d itself (n_bad 9 at
both radii); at beta_d - 0.0025 the margins are already
positive (+8.15e-6 / +8.08e-6), at beta_d + 0.0025
+1.47e-4. Stage spend inside the priced {0 / ~100 / ~30}
for the pairs; the full stage (anatomy + mesh + mp)
{0 / 29 / 18}.

## 3. Stage 2 — the dip repair: LANDED (spend {3 / 2798 / 60})

Pre-write recount at beta_d on the QS route: **debt 18**
(the dip, on the audit route). Targets by the I-1130-3
rule: 13 radii in [24.4906185899, 24.6906185899]. One
construction round in 1092's form (design instant beta_d,
segment [1.128050820099292, 1.178050820099292]): one
cluster, residual 1.42e-14, **+52 writes** (the path now
carries 276). Acceptance, all three clauses pass:
recount at beta_d **18 -> 0**; band clean on the QS route;
both dip radii frozen-clean through the TD route at
beta_d AND at every mesh beta — with margins not hairline
but O(1): min_mm at beta_d = **+1.1642183423725685**
(r = 24.4906185899) and **+1.1646574238937117**
(r = 24.500973929), and +1.12…+1.34 across the mesh. (The
fattening solve lifted the dip radii's whole band, not
just the needle.) Dirty set: 8 of 28 grid points
{1.15, 1.1706400000000001, 1.175, 1.1875, 1.2, 1.225,
1.2332531754730547, 1.25} — exactly the points above the
segment's start, as the form predicts.

**Stage 2b — QS re-completion: HOLDS 28/28.** The 8 dirty
points audited fresh in 1101/1105's form: all pass
(debt 0, reposed_ok, Tier_M_nonvac == 1105's record at
diff 0.0); the 20 untouched points carry 1131's reads on
float-identical specs. **The 276-write path is BANKED at
p1136_path.json, superseding 1131's path as the standing
path on its face.** Stage spend {16 / 6938 / 992} (the 8
audits at exactly 1131's measured rate {2 / 846 / 124}).

## 4. Stage 3 — the visited-state field: NO CONVERGENCE

Control first: 1128's feasibility on 1131's envelope
reproduces T_min(sf = 1) = 12.916686866374045 at diff 0.0
— PASS. Candidate sets per the registration (101 pairs
over the 11 interior visited states; bd_ref = 0.04;
TOL_BETA = 2e-6, TOL_BDD = 2e-5). Four rounds ran; every
round located its states' pairs in full; **no floor_breaks
at any visited state in any round** (the dip stayed
repaired everywhere the schedules went). The iteration:

| round | T_in | T_out | max dBeta | max dBetaddot | converged |
|---|---|---|---|---|---|
| 0 | 30.9944 | 37.7203 | 0.050204 | 0.009988 | no |
| 1 | 37.7203 | 32.1344 | 0.017437 | 0.011701 | no |
| 2 | 32.1344 | 34.6606 | 0.008878 | 0.003698 | no |
| 3 | 34.6606 | 31.6550 | 0.009729 | 0.003806 | no |

The contraction stalls at ~0.009 in beta and T oscillates
(37.7 / 32.1 / 34.7 / 31.7): the fixed point is not
reached, and the last step moves AWAY. The cause is
measured, not inferred — **a new budget well**: on the
repaired path the located envelope collapses at the
visited states of u = 0.5, 0.55, 0.6 (beta = 1.1263314008399954,
1.1272336460072938, 1.1287224153799378) to
**E = 0.00078125** (bracket [0.00078125, 0.0009375] at
r = 24.4656185899 for u = 0.5; at r = 24.4906185899 and
r = 24.500973929 for u = 0.6; 0.00140625 at u = 0.55),
against 0.0227–0.0284 (the anchor pair) at every other
visited state. Those betas straddle the dip-repair
segment's lower edge (1.128050820099292): inside the
writes' turn-on ramp, their beta-jets are new JB content
at the band radii, and the BDR channel — the channel that
carried the whole of 1131's defect — prices it at ~1e-3.
(The frozen margins there are O(1) after the repair; the
well is a MOTION well, not a frozen one: budget ~=
margin / BDR coefficient, and the coefficient grew.) On
round 3's envelope (an account of an unconverged field,
quoted for scale only, NOT a banked field): T_min(sf = 1)
= 15.825139092371426, sf = 0.5: 31.650278184742852, with
the well's three segments [1.1263, 1.1329] costing 4.64 of
15.83 over delta-beta = 0.0065. Each round's located well
re-prices the time map, which moves the next round's
visited states by ~0.01 in beta at the mid slices — the
iteration chases its own well. Stage spend {0 / 1800 / 213}.

Because the field never converged, NO field record was
written, the pose was never filed, and stages 4/5 (the
re-flight) did not run. Posing a flight on an unconverged
round's field would visit states ~0.01 in beta from the
located states — 1131's failure mode, reintroduced by
construction. The design rule of this phase forbids it.

## 5. Incidents

- **I-1136-1** — stage 2b was SIGTERM'd externally at
  ~57 min with 6 of 8 fresh QS audits banked (all
  passing); the restart-safe resume completed the
  remaining 2 with no deciding read lost and no re-charge
  of banked audits (1130's I-1130-4 pattern). Stage 2's
  first launch was likewise lost to a session teardown
  before its first bank; the relaunch resumed from the
  banked spend/QS-scratch state (exactly one pre-write
  recount was ever charged).
- **I-1136-2** — the stage-3 sub-guard was rescaled
  {0 / 1200 / 300} -> {0 / 6000 / 1200} on measured prices,
  on the record's face, before the resume: located pairs
  at bd_ref = 0.04 cost exactly 10 reads (1130's 5.16
  screens/pair average was dominated by ceiling_clean
  2-read pairs; on the repaired path the band budgets bind
  at most visited states) and hairline adjudications ran
  ~1.4/pair. The phase caps remained the hard guard
  throughout, as the registration states (precedent
  I-1130-1). Final stage-3 spend {0 / 1800 / 213} — the
  rescale funded rounds 2–3; the binding limit was the
  registered 4-round cap, not spend.

## 6. The successor, priced from this record

The well attack at the new address, in 1130's form:
(i) deciding pairs + the dependence at the well states
(beta ~= 1.1263–1.1287; r = 24.4656185899,
24.4906185899, 24.500973929) — stage-1-priced
{0 / ~100 / ~30}; the question is 1130's own: does the
budget there follow the frozen margin, and what does the
BDR coefficient do under writes whose ramp does NOT sit
under the flight's visited mid-states (the repair segment
ended AT beta_d = 1.178050820099292 and ramped over
[1.128, 1.178]; the well sits at the ramp's foot — a
construction whose turn-on completes BELOW the visited
band, or whose design instant is the well's own beta with
the segment placed accordingly, is the posed variant);
(ii) the construction round + QS re-completion at this
phase's measured actuals (construction {3 / 2798 / 60};
an 8-point dirty scope {16 / 6938 / 992}; worst case the
charge-2213 full-recompletion envelope {59 / 26616 / 3592});
(iii) the visited-state field re-run (measured
{0 / 1800 / 213} for 4 rounds) and the re-flight at the
re-accounted floor (1129/1131 actuals {19 / 1002 / 17}
expected; envelope {28 / 4000 / 900}). What this phase
banks permanently: the dip is repaired and the path's QS
record is complete on the repaired path; stage 1's
measured interpolation error (3.4595x at pair A; no budget
at all at the B pair) is the deciding-pair record for any
future field claim; and the well at the repair segment's
foot is located, bracketed, and attributed to the ramp's
beta-jets through BDR.
