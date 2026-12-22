# Phase 1123 — Memo: THE RE-TIMED DESCENT,
# RUNG T = 10.15808

**Verdict: K1 — THE RUNG CARRIES OUTRIGHT.**
Under the multi-dwell schedule carried verbatim
from 1122 (the rung changes T only), the deciding
probe at **T = 10.15808** reads **debt 0** —
D 0 / E 0 / F17 0 / C 0 / other 0 — and the carry
control at T = 12.6976, discharged as the live
entry control EC-1123-T12.6976-MD (canon-equal
reproduction of 1122's banked read), reads
**debt 0** again. No f64-bad event occurred at
any of the rung's 7 slices (debt_f64 0
throughout): the carry holds already at f64
strength, and no mp adjudication, QS attribution
or channel attribution was needed. T* ≤ 10.15808
within the re-timed schedule family, on the audit
grid — the registered instrument limitation
stands on the face (section 5). Registration:
`p1123_registration.md`. Machine records:
`p1123_schedule_table.json`, `p1123_stage0.json`,
`p1123_probes.json`, `p1123_verdict.json`,
`p1123_spend.jsonl`.

## 1. Entry controls — all pass

EC-1123-PATH (1105's 156 writes diff 0.0; QS
record 28/28 holds), EC-1123-F17SET (1105's
classification D 0 / E 0 / F17 5 / C 18 / other 0,
sets and the five attribution qs_mm at diff 0.0),
EC-1123-SCHED (KNOTS_S equals 1122's tuple at
diff 0.0; β bit-equal to 1122's multi-dwell at
every slice at all three Ts; centres {0.3, 0.5,
0.6} jets exactly (0.0, 0.0) at all Ts; u_f
exactly (0.0, 0.0) at the banked Ts and the
registered ulp values at the rung —
β̇ = 1.6927118651840899e-31,
β̈ = 3.0018651262004953e-16, the (u_f·T)/T round
trip landing 1 ulp above the knot at this T;
mesh monotone; mesh peaks 0.08424328219506057 /
0.25536508109288775), EC-1123-PROBES1122 (1122's
record as the carry comparison: both probes
debt 0, classification all-zero, bar passes,
verdict K1), EC-1123-T15.872-MD and
EC-1123-T12.6976-MD (both of 1122's multi-dwell
probes reproduce canon-equal through this code
path at diff 0.0 — the probe entry's `schedule`
provenance string, which names the producing
module, is the single excluded field — debts 0
and 0). Stage 0 spend: 14 audits / 700 screens /
0 refined, the registered projection.

## 2. The carry control (T = 12.6976, multi-dwell)

**Debt 0, carries outright** — 1122's banked
read, reproduced live as EC-1123-T12.6976-MD
(registration section 5: the schedule form is
unchanged — no new centre was added before the
rung probe — so the carry control is a
reproduction, not a new read). Against the
standing schedule's debt 23 (F17 5 + C 18) and
1120 dwell's debt 29 at this T. The second
banked probe, T = 15.872, likewise reproduced
at debt 0 (EC-1123-T15.872-MD).

## 3. The deciding probe (T = 10.15808, multi-dwell)

**Debt 0, carries outright.** Classification
D 0 / E 0 / F17 0 / C 0 / other 0. THE BAR
(registration section 5: debt 0 outright):
**PASS** — n_D = n_E = n_F17 = n_C = n_other = 0;
the named conditions read debt 0 at R_F, debt 0
at the u_f slice, and debt 0 at the watch slice.

Per-slice Tier M nonvac at the rung:

| u | Tier M nonvac |
|---|---|
| 0.0 | 3.4117836201304046e-14 |
| 0.21132486540518708 (watch) | 9.424718923459605e-15 |
| 0.3 | 3.365694225217234e-14 |
| 0.5 | 3.278836971329077e-14 |
| 0.6 | 3.235841781730112e-14 |
| 0.7886751345948129 | 3.204135455462539e-14 |
| 1.0 | 3.166782786427843e-14 |

Every centre slice reads exactly the frozen
Tier M it read at T = 12.6976 and T = 15.872
(the digits are identical — the form's
structural claim, confirmed a third time: at a
centre the time jets vanish at every T, so the
slice's read cannot move with T). The ONLY
slice whose read moved is the watch slice,
u_w = 0.21132486540518708 (β = 1.0343574207223685,
β̇ = 0.017399989192450147,
β̈ = −0.022422368587264093 at the rung): it holds,
Tier M nonvac **+9.424718923459605e-15**,
positive in every direction, no bad event.

**The watch slice's trend, carried forward:**
its Tier M nonvac reads 2.035204195057579e-14
at T = 15.872, 1.560689048411807e-14 at
T = 12.6976, 9.424718923459605e-15 at
T = 10.15808. The erosion per ×0.8 step GROWS
(4.7e-15, then 6.2e-15) — consistent with a
1/T²-carried component in the slice's TD defect
(the β̈ and β̇² channels scale ×1.5625 per step
against the β̇ channels' ×1.25). The slice is
not near a break at this rung (its margin is
~9.4e-15 of dust-scale headroom, and the rung's
bar is debt, not margin size), but the trend is
the campaign's named forward risk: on a naive
continuation the margin reaches the line within
a few rungs, and each rung probe remains its
budget test (its frozen-state β̇ budget is still
unmeasured — no pair of 1121's is its state).

## 4. Cluster C, centre by centre

C's reads against the pre-registered expectation
(1122's record under this form: 0 at every
centre at both probes; any C kill at the rung
would be a material change):

| centre u | 1122 record (both probes) | carry read (T = 12.6976) | rung read (T = 10.15808) |
|---|---|---|---|
| 0.3 | 0 | 0 | 0 |
| 0.5 | 0 | 0 | 0 |
| 0.6 | 0 | 0 | 0 |
| 0.7886751345948129 | 0 | 0 | 0 |

C read ZERO at every centre at the rung, and no
C kill at any non-centre slice — the expectation
met exactly. At every centre the DEV terms
vanish (β̇ = β̈ = 0.0 exactly at {0.3, 0.5, 0.6};
ulp-level at u_f, section 1), so the slices read
their frozen states, whose anchor margins are
dust-scale positive. **No material change.**
PROMOTED was not fired; C was not a target, and
is not acted on.

## 5. What the pass means, and its strength

The re-timed descent's first campaign rung
carries: the multi-dwell form, aimed by 1121's
complete anatomy, descends from T = 12.6976 to
T = 10.15808 with debt 0 outright. The structural
reason is the registered one, now confirmed at
three durations: every banked setter family's
attaining slice is a dwell centre and reads its
frozen state at every T; the descent's only
moving part is the watch slice, whose jets grow
as 1/T (β̇) and 1/T² (β̈) and whose margin is
eroding superlinearly (section 3). The campaign
question from here is narrow and named: how far
the ×0.8 ladder descends before the watch slice
(or a between-slice instant this instrument
cannot read) reaches the line.

**Strength, stated plainly (the registered
instrument limitation):** the TD auditor reads
its 7-slice grid. The schedule's peak |β̇| =
0.08424328219506057 occurs at u = 0.55, BETWEEN
audit slices, and peak |β̈| = 0.25536508109288775
at u ≈ 0.57885; a between-slice break is outside
this test's strength. The pass reads:
T = 10.15808 carries under the multi-dwell
schedule ON THE AUDIT GRID, with debt 0 outright
(not modulo C). The standing schedule's own
record (T* ∈ (12.6976, 15.872] modulo C) is
untouched as a record about that schedule.

## 6. The next rung, priced (K1)

The descent continues under the multi-dwell
schedule form: one rung per phase at T × 0.8,
each rung a kill-test of this phase's structure
— entry controls (record-level sets + the
schedule control + canon-equal reproduction of
the previous rung's multi-dwell probe as the
carry control), the deciding probe at the new
rung, the bar debt 0 outright, any debt
attributed in 1121's channel form and routed
K2/K3 by whether the form manufactures it.

- **Next rung: T = 8.126464**, priced at this
  phase's envelope: **28 audits / 4,000 screens /
  500 refined** (expected actuals from this
  phase's 21 / 1,050 / 0: stage 0 14 / ~700 / 0,
  the rung probe 7 / ~350 / adjudications and
  attributions as its kills require; a failing
  rung spends its channel attribution inside the
  same envelope — the 1121-form anatomy is
  priced at ~0 / ~100–200 / ~50).
- **Design constraints carried:** (1) the
  slice-local β̇ budgets (1121, located
  brackets): pair D 0.004548329093764448 at
  β = 1.2061161465549, pair S
  0.09306015506867427 at β = 1.2332531754730547;
  a global peak cap is not a substitute. (2) The
  centre set {0.3, 0.5, 0.6, 0.7886751345948129}
  is schedule-form state, extended by a
  successor registration only after a 1121-form
  anatomy of a break. (3) The watch slice's
  Tier M trend (section 3) is carried on the
  next rung's face; its probe remains its budget
  test. (4) The u_f evaluation note is carried:
  at Ts where (u_f·T)/T lands an ulp off the
  knot, the evaluated centre jets are ulp-level
  nonzero and are recorded, never claimed as
  exact 0.0. (5) The instrument limitation is
  carried on every rung's face: the
  between-centre peak |β̇| (u = 0.55) grows
  ×1.25 per rung (0.10530410274382571 at
  T = 8.126464) and is outside each rung test's
  strength.
- Charging the next rung is the parent's call;
  nothing here is committed.

## 7. Spend and incidents

Total: **21 audits / 1,050 screens / 0 refined**
against caps 28 / 4,000 / 500 (stage 0: 14 / 700
/ 0; rung probe: 7 / 350 / 0 — the probe spent
no refined, having no bad events to adjudicate).
The QS mirror stayed at zero (absent file; no
QS-route work). No guard stop fired; no cap was
approached.

Incidents: **none.** One observation, not an
incident: the stage logs carry the pre-existing
`RuntimeWarning` from `p752_lib` at import (a
guarded log evaluation in the shared lineage,
present in prior phases' runs); no deciding read
touched it — every deciding read of this phase
was finite, and all probes read debt_f64 0 at
every slice.

Deliverables: `p1123_registration.md`,
`p1123_schedule_table.json`, `p1123_stage0.json`,
`p1123_probes.json`, `p1123_memo.md`,
`p1123_verdict.json`, `p1123_spend.jsonl` (+ the
QS mirror at zero). No ledger append by this
phase.
