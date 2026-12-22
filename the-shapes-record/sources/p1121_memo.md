# Phase 1121 — Memo: THE FAST-SLICE SETTER, ANATOMY AND SCHEDULE SCOPING

**Verdict: A1 — the anatomy is complete, and one schedule
form's kill-test stands posed and priced.** The 26 kills at
(u = 0.7886751345948129, r = 24.5156185899) are carried by
**BDR** — the β̇ derivative-jet channel of exactly four
morph writes (116–119, the Hermite jet writes centred at
the fragile radius itself) — at share 1.0000 in every
direction. The 3 C hairline kills at the same slice are
carried by a **different** channel, **DEV**, at share
exactly 1.0. The fragile state's β̇ budget is located:
**β̇_break ∈ [0.004320912639076226, 0.004548329093764448]**
at β = 1.2061161465549 — the dwell ran at 6.4× that
budget. Of the three schedule forms scoped: the longer-T
dwell is **struck** (it holds its own fast slice only at
T ∈ [81.26, 85.54], a T* trade against a record of
15.872), the β̇-capped schedule is **struck** (its cap is
bought with peak |β̈| ≥ 1.1035 on the [0.5, 0.6]
interval — 6.8× the failed dwell's own β̈ peak), and the
**multi-dwell** — a dwell centre added at the fragile
slice itself — stands **posed and priced** (28 audits /
4,000 screens / 500 refined, 1120's envelope). Nothing
committed; no path banked; 1105's path and QS record
28/28 stand untouched. Registration:
`p1121_registration.md`. Machine records:
`p1121_stage0.json`, `p1121_channels.json`,
`p1121_decomp.json`, `p1121_headroom.json`,
`p1121_scoping.json`, `p1121_verdict.json`.

## 1. Entry controls — all pass

EC-1121-PATH (1105's 156 writes diff 0.0; QS record
28 points, holds True, 0 neighbour breaks),
EC-1121-PROBES1105 (debts 5 / 23; the fast slice reads
debt 0 under the standing schedule at both Ts),
EC-1121-PROBES1120 (debts 26 / 29; classification
D 0 / E 0 / F17 0 / C 3 / other 26; the 26 kills' set,
im ranges, QS ranges and the C-3 triples reproduced at
diff 0.0 from the primary records), EC-1121-JETS (both
schedule objects reproduce the banked slice jets at
diff 0.0; dwell β̇ = β̈ = 0.0 exactly at the centres).
IC-1 passes at both anatomy addresses (ChannelSurface
FULL == PoseSurface, EMPTY == frozen, max abs diff
0.0); IC-2b passes (JetSchedule reproduces both
schedules' PoseSurface jets float-exactly); IC-2
passes (the FULL masked read reproduces the banked im
per direction at diff 0.0; EMPTY reproduces the banked
qs_mm at diff 0.0). The DEV-split contingency did NOT
fire (DEV's summed share of the 26 is −1.3e-05, below
the registered 0.05 trigger), so DevSplitSurface was
controlled (IC-2b form) but not read — see section 3
for what that leaves open at the anchor, stated
plainly.

## 2. The anatomy of the 26 (charge item (i))

Type-I statistic (1090's form; the kills' mm is
non-finite, so im_over_scale is the deciding
statistic), defect D = S(FULL) − S(EMPTY) per
direction, decomposed over the five channels in
1098/1104's form. Residual 0.0 at every direction.

| channel | tele share per dir | defect-weighted |
|---|---|---|
| VJ | 0.0 (exactly, all 26) | 0.0 |
| BDD | 0.0 (exactly, all 26) | 0.0 |
| BDV | 0.0 (exactly, all 26) | 0.0 |
| **BDR** | **1.000001…1.000019 (all 26)** | **1.0000127** |
| DEV | −1.9e-05…−1.1e-06 | −1.3e-05 |

Telescoping = LOO = ALONE for BDR at every direction.
The carrying control (T = 15.872, chain masks) shows
the identical anatomy (BDR summed share 1.0000,
DEV −2.2e-05): the control's failure is the same
defect at smaller jets, not a second mechanism. The
two Tier D neighbour radii (24.500973929,
24.5406185899) read completely clean under FULL at
the same slice — **the fragility is a point at
R_F = 24.5156185899, not a band**.

**Why the algebra is this clean — the channel census
at (β = 1.2061161465549, R_F).** JB0 ≡ 0.0 and
JBB ≡ 0.0 in all four profiles at this radius, so
BDV (JB0·β̇), BDD (JB0·β̈) and VJ (JBB·β̇²) vanish
identically — there is no β̇-quadratic JBB term and
no β̈ term in play at all. DEV's terms are all small
(v_S = 3.819e-05 at R_F: ct = 1.1e-06, ctt_head =
1.0e-07, ctr = 1.3e-04, cross = 0). The ONLY live
time-jet channel is BDR = JB1·β̇ in the mixed Ftr
slot, and its contributing-writes census is exactly
four writes:

| write | profile | centre | segment | f | df |
|---|---|---|---|---|---|
| 116 | sigma | 24.5156185899 | [1.2, 1.25] | 0.015109051885633874 | 6.915705834389111 |
| 117 | da | 24.5156185899 | [1.2, 1.25] | (same) | (same) |
| 118 | dm | 24.5156185899 | [1.2, 1.25] | (same) | (same) |
| 119 | dS | 24.5156185899 | [1.2, 1.25] | (same) | (same) |

These are Hermite jet writes (their value jet
C[0] ≡ 0 at R_F — which is why JB0 vanishes while
JB1 does not), centred at the fragile radius itself,
barely turned on at the dwell slice's β
(f = 0.0151, turn-on fraction x = 0.1223 of
[1.2, 1.25]) but with df = 6.916: JB1 at R_F reads
(a 0.987345, m 0.656937, S 2.036147, σ 12.193932),
and the BDR term table (JB1·β̇) is σ 0.354957,
S 0.071487, a 0.028741, m 0.019123. JB1·β̇ in Ftr,
squared into the Einstein tensor through the ΓΓ
terms (1085's mechanism), is the whole break: it
eats the frozen state's thin margin first (section
4) and collapses the Type-I leg once β̇ is large.

**Why this radius, why this slice.** The dwell made
two errors at once at u = 0.7886751345948129. It
moved the slice's frozen state from the standing
β = 1.2332531754730547 — where the frozen margin at
R_F is +0.23761011099987606 and the β̇ budget is
0.0931 (section 4) — down to β = 1.2061161465549,
where the frozen margin is only
+0.001509352865239063…+0.0031446328053517693 and
the budget is 0.00455; and it raised the slice's β̇
from 0.01640730006720428 to 0.02910930620009247
(×1.774). At the new state the path's own jet
writes at that very radius are the carriers, and
the dwell's β̇ overshoots their budget by 6.4×.
Under the standing schedule the slice never visits
the fragile state at all. The fragility is a fact
about the (frozen state, β̇) pair, not about the
radius alone and not about the schedule alone.

## 3. The C 3 at the same slice — a different carrier

Margin statistic, chain masks, HAIRLINE strength
(the defects are ~3.8e-14; the mp route decided
these kills in 1120). EMPTY reproduces the banked
qs_mm and FULL the banked td_mm, both at diff 0.0;
residuals 0.0.

| dir | qs_mm | td_mm | defect | DEV share | write channels |
|---|---|---|---|---|---|
| 14 | +3.8170852996447546e-14 | −2.75952888217592e-16 | 3.8450e-14 | 1.0000 | exactly 0.0 |
| 20 | +3.717959429164701e-14 | −2.249388574209505e-17 | 3.7202e-14 | 1.0000 | exactly 0.0 |
| 22 | +3.793673623314772e-14 | −2.782239097293632e-16 | 3.8215e-14 | 1.0000 | exactly 0.0 |

**The C 3 are DEV-carried — a DIFFERENT carrier from
the 26's BDR.** At the anchor, JB ≡ JBB ≡ 0 in all
profiles and J[S] = (1.0, 0.0, 0.0) exactly, so the
only live DEV sub-terms are ct = β̇·v_S =
0.02910930620009247 and ctt_head = β̈·v_S =
+0.0026045816927650588 (cross and ctr identically
0). This is 1104's decided C genus (DEV at the
anchor) appearing at the slice the dwell sped up —
mechanistically disjoint from the 26, exactly as
1103/1104's record kept C disjoint from the BDR
families. At the control (T = 15.872) the same
three directions read FULL mm +7.84e-15…+7.90e-15
(DEV eats 3.03e-14 of the frozen 3.82e-14) —
positive, matching C's zero read at the control.
Stated limit: the CT/CTT split inside DEV at the
anchor is NOT decided by this phase's registered
reads — the DEV-split contingency was registered on
the 26 (whose DEV share is ~0 and did not fire it),
and a two-point linear split across the two probes
is not quoted, because 1104 measured leg-switching
nonlinearity in this family's margin statistic. If
the split is ever needed it is a ~36-screen
micro-read on the controlled DevSplitSurface; it
changes nothing in sections 2–5.

## 4. The standing read and the β̇ headroom (charge item (ii))

Standing-schedule reads at R_F, u =
0.7886751345948129: debt 0 at both Ts, as banked —
min mm +0.2330023674957351 (T = 15.872, β̇ =
0.013125840053763422) and +0.23053915337272368
(T = 12.6976, β̇ = 0.01640730006720428), im 0.0
throughout. The headroom sweeps (JetSchedule;
β and β̈ held at each slice's read values; the
break predicate is the deciding() fold at ≥ 1 of
26 directions; LOCATED brackets, not
interpolations):

| pair | frozen state | β̈ held | β̇ bracket [last pass, first break] | budget (first break) |
|---|---|---|---|---|
| S | β = 1.2332531754730547, frozen min mm +0.23761011099987606 | −0.008952330308538977 | [0.09293197303689923, 0.09306015506867427] | **0.09306015506867427** |
| D | β = 1.2061161465549, frozen min mm +0.001509352865239063 | +0.0026045816927650588 | [0.004320912639076226, 0.004548329093764448] | **0.004548329093764448** |
| D0 | β = 1.2061161465549 | 0.0 | [0.004320912639076226, 0.004548329093764448] | **0.004548329093764448** |

- Pair D0's bracket is IDENTICAL to pair D's at
  every read: **β̈ contributes nothing to the
  boundary at this address** (BDD ≡ 0 and
  ctt_head ~ 1e-07 there — the algebra and the
  sweep agree). The budget is a pure β̇ budget.
- Failure mode as β̇ grows at pair D: margin kills
  first (at the bracket top, 7 dirs {0, 2, 3, 10,
  11, 23, 24}, min mm −7.35e-05, Type-I intact);
  17 bad at 0.005457994912517338; 23 at
  0.007277326550023117; Type-I first fails in
  (0.007277326550023117, 0.014554653100046234];
  at the dwell's 0.02910930620009247 all 26 are
  Type-I breaks with mm non-finite — the banked
  read, reproduced by the sweep's ceiling control
  at diff 0.0 on im.
- Pair S's first break is likewise a margin kill
  (1 dir, min mm −9.02e-05 at the bracket top);
  Type-I never fails in the swept range (im 0.0
  even at β̇ = 0.13125840053763424, 24 margin
  kills). The standing state's budget
  (0.09306015506867427) is 5.67× its own slice β̇
  and 2.52× the standing PEAK β̇
  (0.03691642515120968): the standing schedule is
  nowhere near this address's limit. The dwell
  state's budget is 20.5× smaller — the budget is
  a property of the frozen state a schedule
  visits, and every future schedule form is a β̇
  budget against the state ITS slices sit at,
  not against a global peak.
- The dwell ray (direct reads of the slice under
  DwellSchedule(T)): breaks at T = 15.872 (26,
  control reproduced), T = 31.744 (26, margin
  regime), T = 63.488 (19 bad, β̇ =
  0.005821861240018493 — still above the pair-D
  bracket, as the bracket predicts). T_need,
  located from the pair-D bracket through the
  dwell's exact 1/T jet scaling (β̇(T) =
  0.369618…/T; the β̈-independence of the bracket
  is pair D0's read, and the ray's β̈ only shrinks
  with T): **T_need ∈ [81.26464, 85.54173]**.
  Strength: located via the bracket + exact
  scaling; the ray's registered ceiling (63.488)
  did not contain it, and the direct reads are
  reported as read.

## 5. The schedule genus scoped (charge item (iii))

**(a) The longer-T dwell — STRUCK.** By the
registered rule (struck iff T_need ≥ 15.872):
T_need ∈ [81.26464, 85.54173] — the dwell form
holds its own fast slice only at a morph more
than 5× longer than the standing record, at which
the standing schedule already carries modulo C
with F17's defect exactly 0.0. A T* trade, not an
improvement; nothing is posed.

**(b) The multi-dwell — POSED AND PRICED.** Knots
u ∈ {0.0, 0.3, 0.5, 0.6, 0.7886751345948129, 1.0},
s-values the standing schedule's own at the
standing knots and the DWELL's own s at the new
knot (0.8244645862196, computed from the schedule
objects), s′ = s″ = 0 at every knot, piecewise
smootherstep pieces as in p1120_sched. The fragile
slice becomes a dwell centre: β there is
1.2061161465549 BIT-FOR-BIT (the s-value is
(β_dwell − 1)/0.25 and the rescaling is by powers
of two, exact) with β̇ = β̈ = 0.0 exactly, so the
slice reads its frozen state — healthy at
+0.00151…+0.00314 — and the BDR carrier is off at
the slice because its only factor is β̇. The
anatomy poses no obstacle: the break is
jet-carried at the slice through a single channel
whose factor the centre zeroes. Piece peaks at
T = 12.6976 (β̇): [0, 0.3] 0.020068;
[0.3, 0.5] 0.062189; [0.5, 0.6] 0.067395;
[0.6, 0.7887] 0.027765; [0.7887, 1.0] 0.030664 —
the schedule's global peak |β̇| = 0.06739462575604846
at u = 0.55 and peak |β̈| = 0.16343365189944817 at
u ≈ 0.579 are UNCHANGED from 1120's dwell (the
[0.5, 0.6] piece is untouched) and sit at non-slice
instants, as 1120's did; the deciding slice set
does not read them — the instrument limitation is
inherited and stated on the pose. Kill-test (1120
section 5's clause form, the fast slice named):
entry controls (record level) + carry control
T = 15.872 + deciding probe T = 12.6976 under the
multi-dwell, full 7-slice Tier D reads with mp
adjudication and QS attribution; PASS requires
(i) F17 zero, (ii) n_D = n_E = n_other = 0,
(iii) the u = 0.7886751345948129 slice reads debt
0 in total and 0 at R_F, (iv) C judged by 1120's
material-change definition with the centre set
extended to include u = 0.7886751345948129 — an
amendment stated on the pose's face, since that
slice is a dwell centre of THIS schedule and C's
expectation there is its frozen state, as at the
other centres. **Priced: 28 audits / 4,000 screens
/ 500 refined** (1120's registered envelope for the
identical probe structure; 1120's actuals were
28 / 1,483 / 83; the schedule-table arithmetic is
uncharged). Charging it is the parent's call.

**(c) The β̇-capped schedule — STRUCK.** The
registered arithmetic, computed exactly
(`p1121_scoping.json`): in the smootherstep-piece
form the cap (s′ ≤ 1.875) fails on [0.3, 0.5]
(piece peak 3.158625) and [0.5, 0.6] (3.423); for
ANY C¹ form with zero end-jets the trapezoid bound
Δs ≤ P·L − P²/M makes the binding interval
[0.5, 0.6] (Δs = 0.1825600000000001 over L = 0.1)
force M ≥ 711.665, i.e. peak |β̈| ≥ 1.1035 at
T = 12.6976 — 123× the standing peak |β̈| and
6.8× the failed dwell's own peak |β̈| (0.163434),
concentrated at the u = 0.5 / 0.6 shoulders beside
the very slices the form protects. Clause (1) of
the registered rule fires; the strike rests on it.
Clause (2) does NOT fire, recorded for honesty:
the β̈ channels carry nothing at R_F (BDD share
exactly 0.0, DEV total −1.3e-05) — the capped
form is not struck for poisoning the fragile
address's β̈ channel, but for what it must pay in
β̈ at the F17 shoulders, where ctt_head IS a live
DEV term (1104: +2.27e-04 / −1.29e-04 at
u = 0.3 / 0.6 under the standing schedule).
Independently, the cap itself never protected
this address: the standing peak β̇ (0.03691642515120968)
is 8.1× the pair-D budget (0.004548329093764448) —
a peak cap is a global constraint and the budget
is slice-local (section 4).

**The pose line's remainder, plainly.** Under the
standing schedule the descent still rests at
T* ∈ (12.6976, 15.872] modulo C; F17's cure by
re-timing is now posed in exactly one surviving
form — the multi-dwell (b), priced above — and
the two sibling forms are struck with their
reasons measured, not asserted. The fast-slice
setter 1120 found is fully anatomised: a BDR
address (writes 116–119 at their own centre
radius) with a located β̇ budget of
0.004548329093764448 at the dwell's frozen state
and 0.09306015506867427 at the standing one. Any
future schedule registration must read the
u = 0.7886751345948129 slice against the budget
of the frozen state it actually visits there.

## 6. Spend and incidents

Total: **0 audits / 84 screens / 0 refined**
against caps 20 / 4,000 / 800 (stage 1: 48 screens
— 14 + 6 + 4 masked radius reads, 24 C point
reads; stage 2: 36 screens — 2 standing reads,
31 prescribed-jet reads, 3 ray reads; stage 0 and
the verdict assembly are uncharged algebra over
the records). The QS mirror stayed at zero (no
QS-route work; the file's absence is its zero
state). No guard stop fired; no mp adjudication
was needed (no boundary read was hairline — the
im and mm transitions at both brackets are
O(1e-04)-sharp in β̇).

Incidents:
- **I-1121-1 (filed on the registration's face
  before any read):** the summary figure "qs_mm
  +0.00151…+0.00182" (1120's memo section 3,
  ledger entry 2197, this phase's charge) covers
  only 13 of the 26 directions; the primary
  record's range is +0.001509352865239063…
  +0.0031446328053517693. No deciding consequence;
  this phase quotes the primary range throughout.
- **I-1121-2 (stage-0 script defect, caught
  pre-spend):** the first stage-0 run crashed on
  the QS record's points structure (a dict keyed
  by β, read as a list). Fixed and re-run to all
  pass; no spend and no deciding read preceded
  the crash.
- **I-1121-3 (lineage rename miss, caught at
  import, pre-spend):** the first stage-1 launch
  failed on `H.PoseJets1120` — a cross-file
  reference (and, cosmetically, the cap-guard
  error string) that the rename set had missed;
  the normalised-diff verification covers only
  the substitutions applied, which is how it
  passed. Both fixed; the re-run's IC-1/IC-2
  controls (diff 0.0 against the shared modules
  and the banked records) verify the repaired
  copies end-to-end.
- **Scope note (not an incident):** the dwell
  ray's registered ceiling (T ≤ 63.488) did not
  contain T_need; section 4 reports the ray's
  direct reads as read and locates T_need from
  the pair-D bracket with its strength stated.
  The registration's hand figure for form (c)'s
  [0.3, 0.5] piece peak (3.15865) computes
  exactly to 3.158625, and its M ≥ 711.7 to
  M ≥ 711.665 (peak |β̈| ≥ 1.1035); the memo
  quotes the computed values — no disposition
  turns on either difference.

Deliverables: `p1121_registration.md`,
`p1121_stage0.json`, `p1121_channels.json`,
`p1121_decomp.json`, `p1121_headroom.json`,
`p1121_scoping.json`, `p1121_memo.md`,
`p1121_verdict.json`, `p1121_spend.jsonl` (+ the
QS mirror at zero). No ledger append by this
phase.
