# Phase 1122 — Memo: THE MULTI-DWELL KILL-TEST

**Verdict: K1 — THE BAR PASSES. THE MULTI-DWELL
CARRIES T = 12.6976 OUTRIGHT.** Under the multi-dwell
schedule (1120's dwell plus a sixth knot at
u_f = 0.7886751345948129 carrying the dwell's own
s-value 0.8244645862195998), the deciding probe at
T = 12.6976 reads **debt 0** — F17 zero, D / E /
other zero, C zero — and the carry control at
T = 15.872 also reads **debt 0**, stronger than its
standing-schedule value (debt 5 = C's set). The
fragile slice is a dwell centre: β =
1.2061161465549 bit-for-bit with β̇ = β̈ = 0.0
exactly, so the BDR carrier of writes 116–119 has
its only factor zeroed there, and the slice reads
its frozen state — healthy at
+0.001509352865239063…+0.0031446328053517693. No
f64-bad event occurred at either probe (debt_f64 0
at all 14 slices): the carries hold already at f64
strength, and no mp adjudication or QS attribution
was needed. T* ≤ 12.6976 within the re-timed
schedule family, on the audit grid — the registered
instrument limitation stands on the face (section
5). Registration: `p1122_registration.md`. Machine
records: `p1122_schedule_table.json`,
`p1122_stage0.json`, `p1122_probes.json`,
`p1122_verdict.json`, `p1122_spend.jsonl`.

## 1. Entry controls — all pass

EC-1122-PATH (1105's 156 writes diff 0.0; QS record
28/28 holds), EC-1122-F17SET (1105's classification
D 0 / E 0 / F17 5 / C 18 / other 0, sets and the
five attribution qs_mm at diff 0.0), EC-1122-SCHED
(the multi-dwell's KNOTS_S equals 1121's scoped
tuple at diff 0.0; β bit-equal to 1120's dwell at
every slice; centres' jets exactly 0.0; the new
centre's β == 1.2061161465549; mesh monotone; mesh
peaks 0.06739462575604846 / 0.16343365189944817,
1121's figures), EC-1122-PROBES1120 (1120's dwell
record as the comparison: control 26, rung 29 =
other 26 + C 3, bar (i) True / (ii) False, K2),
EC-1122-T15.872 and EC-1122-T12.6976 (both standing
probes reproduce `p1105_probes.json` canon-equal at
diff 0.0 — debts 5 and 23 — verifying the copied
lineage end-to-end through the deciding code path).
Stage 0 spend: 14 audits / 728 screens / 28 refined,
the registered projection.

## 2. The carry control (T = 15.872, multi-dwell)

**Debt 0, carries outright** — against the standing
schedule's debt 5 (= C's set at u = 0.5) and 1120
dwell's debt 26 (the R_F break). Classification
D 0 / E 0 / F17 0 / C 0 / other 0; per-slice debt 0
at all 7 slices; no control damage (non-C kills 0,
so no channel attribution was owed). C's read: 0 —
the u = 0.5 slice reads its frozen state (β̇ = β̈ =
0 exactly at the centre), and the anchor's frozen
margins are dust-positive, so the banked 5 shrank
to zero, the pre-registered expected direction.
Tier M nonvac by slice: 3.41e-14 (u = 0) down to
2.04e-14 at the one moving non-centre slice
(u = 0.21132486540518708) — all positive.

## 3. The deciding probe (T = 12.6976, multi-dwell)

**Debt 0, carries outright** — against the standing
schedule's debt 23 (F17 5 + C 18) and 1120 dwell's
debt 29 (other 26 + C 3). Classification D 0 / E 0 /
F17 0 / C 0 / other 0. THE BAR, clause by clause:

- (i) F17 zero kills: **PASS** (n_F17 = 0; the three
  F17 slices are centres and read their frozen
  states, whose margins are the banked
  +3.80e-06…+4.89e-06).
- (ii) No D / E / other kills, WITH THE FAST SLICE
  NAMED: **PASS** — n_D = n_E = n_other = 0; total
  debt at R_F = 24.5156185899 is **0** (the 1120
  break, all 26 directions, is gone: at u_f the
  slice's jets are exactly (β, 0.0, 0.0) and
  JB1·β̇ ≡ 0); total debt at the
  u = 0.7886751345948129 slice is **0**, C included.
- (iii) C not materially changed: **PASS** — C read
  0 at the rung and 0 at the control, against
  banked sets of 18 and 5 (section 4).

The one moving non-centre slice,
u = 0.21132486540518708 (β = 1.0343574207223685,
β̇ = 0.013919991353960118, β̈ = −0.01435031589584902
at the rung), holds with Tier M nonvac
1.560689048411807e-14 — positive, no bad event in
any direction. Every centre slice reads exactly
its frozen Tier M (u = 0.3: 3.365694225217234e-14;
u = 0.5: 3.278836971329077e-14; u = 0.6:
3.235841781730112e-14; u_f: 3.204135455462539e-14).

## 4. Cluster C, centre by centre

C's reads against the pre-registered expectation
(centres read C's shrunken set; the mp route
decides hairlines by D3n sign):

| centre u | banked C set | control read | rung read |
|---|---|---|---|
| 0.3 | 5 of the rung's 18 | 0 | 0 |
| 0.5 | control 5; rung 7 of 18 | 0 | 0 |
| 0.6 | 6 of the rung's 18 | 0 | 0 |
| 0.7886751345948129 | 3 under the dwell (1120) | 0 | 0 |

C read ZERO at every centre at both probes — the
shrunken set in its limit form. At every centre
β̇ = β̈ = 0.0 exactly, so C's DEV terms (ct =
β̇·v_S, ctt_head = β̈·v_S) vanish identically and
the slices read their frozen states, whose anchor
margins are dust-scale positive; not one hairline
direction survived at f64 strength, so the mp
route was never invoked. No C kill at any
non-centre slice; counts 0 ≤ 18 / 0 ≤ 5; **no
material change**. PROMOTED was not fired; C was
not a target, and is not acted on.

## 5. What the pass means, and its strength

The schedule genus at this path is now decided in
the multi-dwell's favour: of the four scoped forms,
the 1120 dwell failed on its own redistribution,
the longer-T and β̇-capped forms were struck by
measurement (1121), and the multi-dwell — the form
aimed by the complete anatomy, the fragile slice
made a centre — passes its kill bar in full. The
mechanism is the registered one, confirmed by
intervention a second time: every attaining slice
of every banked setter family (D at u = 0.3, E and
the F17 u = 0.5 point at u = 0.5, F17 at u = 0.3 /
0.6, C at its centres, and the BDR address at u_f)
is a dwell centre of this schedule, where the time
jets are exactly zero and the slice reads its
frozen state. Under this schedule form those
families are off AT EVERY T, by construction — the
descent's remaining moving part is the single
non-centre slice u = 0.21132486540518708, whose
jets grow as 1/T (β̇) and 1/T² (β̈).

**Strength, stated plainly (the registered
instrument limitation):** the TD auditor reads its
7-slice grid. The schedule's peak |β̇| =
0.06739462575604846 occurs at u = 0.55, BETWEEN
audit slices, and peak |β̈| = 0.16343365189944817
at u ≈ 0.579; a between-slice break is outside
this test's strength. The pass reads: T = 12.6976
carries under the multi-dwell schedule ON THE
AUDIT GRID, with debt 0 outright (not modulo C).
The standing schedule's own record (T* ∈
(12.6976, 15.872] modulo C) is untouched as a
record about that schedule.

## 6. The re-timed descent campaign, priced (K1)

The descent re-posed under the multi-dwell
schedule form: one rung per phase at T × 0.8 per
step, each rung a kill-test of this phase's
structure — entry controls (record-level sets +
canon-equal reproduction of the previous rung's
multi-dwell probes), the carry control at the
previous rung, the deciding probe at the new rung.

- **Next rung: T = 10.15808**, priced at this
  phase's envelope: **28 audits / 4,000 screens /
  500 refined** (expected actuals ~28 / ~1,450 /
  ~30–90, from this phase's 28 / 1,428 / 28 at
  zero kills; a failing rung spends its
  adjudications and attributions inside the same
  envelope — 1120's failing probes spent 83
  refined phase-wide).
- **Design constraints carried (1121's budgets):**
  (1) every slice a schedule visits is read
  against the SLICE-LOCAL β̇ budget of the frozen
  state it actually visits there — pair D
  0.004548329093764448 at β = 1.2061161465549,
  pair S 0.09306015506867427 at
  β = 1.2332531754730547; a global peak cap is
  not a substitute. (2) The centre set {0.3, 0.5,
  0.6, 0.7886751345948129} is schedule-form state,
  extended whenever a new fragile slice is
  anatomised. (3) The only slice whose jets grow
  under this form is u = 0.21132486540518708
  (β̇ 0.017399989192450148 at T = 10.15808); its
  frozen-state budget is unmeasured — the rung
  probe is its test, and a failure there takes a
  1121-form anatomy (priced ~0 audits / ~100–200
  screens / ~50 refined; 1121 actuals 0 / 84 / 0)
  before any new schedule form is posed. (4) The
  instrument limitation is carried on every rung's
  face: the between-centre peak |β̇| grows ×1.25
  per rung, outside each rung test's strength.
- Charging the campaign is the parent's call;
  nothing here is committed.

## 7. Spend and incidents

Total: **28 audits / 1,428 screens / 28 refined**
against caps 28 / 4,000 / 500 (stage 0: 14 / 728 /
28; carry control: 7 / ~350 / 0; deciding probe:
7 / ~350 / 0 — the two probes spent no refined,
having no bad events to adjudicate). The audits
land exactly on the registered envelope
(14 + 7 + 7), as priced. The QS mirror stayed at
zero (absent file; no QS-route work). No guard
stop fired; no cap was approached on screens or
refined.

Incidents: **none.** One observation, not an
incident: the stage-1 log carries a pre-existing
`RuntimeWarning` from `p752_lib` at import (a
guarded log evaluation in the shared lineage,
present in prior phases' runs); no deciding read
touched it — every deciding read of this phase
was finite, and both probes read debt_f64 0 at
every slice.

Deliverables: `p1122_registration.md`,
`p1122_schedule_table.json`, `p1122_stage0.json`,
`p1122_probes.json`, `p1122_memo.md`,
`p1122_verdict.json`, `p1122_spend.jsonl` (+ the
QS mirror at zero). No ledger append by this
phase.
