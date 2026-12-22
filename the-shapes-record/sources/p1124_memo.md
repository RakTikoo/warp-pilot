# Phase 1124 — Memo: THE RE-TIMED DESCENT,
# RUNG T = 8.126464

**Verdict: K3 — THE RUNG FAILS ON A SETTER:
THE WATCH SLICE.** Under the multi-dwell
schedule carried verbatim from 1123 (the rung
changes T only), the deciding probe at
**T = 8.126464** reads **debt 7** — and all 7
kills sit at the watch slice
u_w = 0.21132486540518708, the form's only
moving slice, at a single radius
(24.2656185899) in 7 directions. No other debt
exists: D 0 / E 0 / F17 0 / C 0, the named
conditions at R_F and at the u_f slice read 0,
and every centre slice reads its frozen state
digit-identical to the banked rungs. Per the
charge's pre-registered rule, watch-slice-only
debt routes **K3** with the centre-addition
successor priced (section 8) — the addition is
NOT executed inside this phase. The carry
control at T = 10.15808, discharged as the live
entry control EC-1124-T10.15808-MD (canon-equal
reproduction of 1123's banked rung read), reads
**debt 0** again: **the floor of the current
six-knot form is located — T* ∈ (8.126464,
10.15808] within this form, on the audit grid.**
Registration: `p1124_registration.md`. Machine
records: `p1124_schedule_table.json`,
`p1124_stage0.json`, `p1124_probes.json`,
`p1124_channels.json`, `p1124_decomp.json`,
`p1124_verdict.json`, `p1124_spend.jsonl`.

## 1. Entry controls — all pass

EC-1124-PATH (1105's 156 writes diff 0.0; QS
record 28/28 holds), EC-1124-F17SET (1105's
classification D 0 / E 0 / F17 5 / C 18 / other 0,
sets and the five attribution qs_mm at diff 0.0),
EC-1124-SCHED (KNOTS_S equals 1123's tuple at
diff 0.0; β bit-equal to 1123's multi-dwell at
every slice at all three Ts; centres {0.3, 0.5,
0.6} jets exactly (0.0, 0.0) at all Ts; u_f
exactly (0.0, 0.0) at T = 12.6976 and at the
rung — the round trip lands on the knot at this
T — and the recorded ulp values
(1.6927118651840899e-31, 3.0018651262004953e-16)
at T = 10.15808; mesh monotone; mesh peaks
0.1053041027438257 / 0.39900793920763705),
EC-1124-PROBES1123 (1123's record as the carry
comparison: rung debt 0, classification all-zero,
named conditions 0 / 0 / 0, bar passes, verdict
K1; 1123 stage 0 all-pass), EC-1124-T10.15808-MD
and EC-1124-T12.6976-MD (both of 1123's banked
multi-dwell probe records reproduce canon-equal
through this code path at diff 0.0 — excluded
fields: the `schedule` provenance string at
both, and `per_slice_tierM_nonvac` at
T = 10.15808, whose values are compared in full
inside the slices — debts 0 and 0). Stage 0
spend: 14 audits / 700 screens / 0 refined, the
registered projection.

## 2. The carry control (T = 10.15808, multi-dwell)

**Debt 0, carries outright** — 1123's banked
rung read, reproduced live as EC-1124-T10.15808-MD
(registration section 6: the schedule form is
unchanged — no new centre was added before the
rung probe — so the carry control is a
reproduction, not a new read). The second banked
probe, T = 12.6976, likewise reproduced at debt 0
(EC-1124-T12.6976-MD).

## 3. The deciding probe (T = 8.126464, multi-dwell)

**Debt 7 — the bar (debt 0 outright) FAILS, on
the watch slice only.** Classification
D 0 / E 0 / F17 0 / C 0 / other 7, where the 7
"other" kills are all at the watch slice (the
classification rule files by address; the slice
attribution is section 4's). The named
conditions: debt 0 at R_F, debt 0 at the u_f
slice, debt 7 at the watch slice.

Per-slice Tier M nonvac at the rung:

| u | Tier M nonvac |
|---|---|
| 0.0 | 3.4117836201304046e-14 |
| 0.21132486540518708 (watch) | **−0.03595768883802092** |
| 0.3 | 3.365694225217234e-14 |
| 0.5 | 3.278836971329077e-14 |
| 0.6 | 3.235841781730112e-14 |
| 0.7886751345948129 | 3.204135455462539e-14 |
| 1.0 | 3.166782786427843e-14 |

Every centre slice reads exactly the frozen
Tier M it read at T = 10.15808, 12.6976 and
15.872 (the digits are identical — the form's
structural claim, confirmed a fourth time). The
7 kills, all at radius 24.2656185899
(setscale ≈ 0.397 — genuinely nonvac), all
margin kills on the **SEC leg alone**
(nec = wec = dec ≈ +0.163…+0.167,
im_over_scale 0.0 — no Type-I involvement):

| dir | td_mm (= mp mm) | qs_mm (frozen) |
|---|---|---|
| 4 | −0.020021145799874074 | +0.18841648598368843 |
| 9 | −0.032088408518391676 | +0.18719521128393513 |
| 12 | −0.0299737676602419 | +0.1874267502061358 |
| 14 | −0.005278614401524384 | +0.1895932544288102 |
| 17 | −0.03595768883802092 | +0.18675169924650592 |
| 20 | −0.0011577420228305324 | +0.18986329183381112 |
| 22 | −0.004339604773707151 | +0.18965699611118958 |

The mp adjudication confirmed every kill
(mp_failed False; the mp mm equals the f64 mm at
all 7 points), and the QS attribution reads
every kill frozen-healthy (qs_bad False): the
defect is entirely in the slice's time jets.

## 4. The watch slice and its trend — the test's verdict

The registration (section 3) put the trend's
expectation on its face before any read: the
three continuations of the banked Tier M trend
(2.035204195057579e-14 → 1.560689048411807e-14 →
9.424718923459605e-15) bracketed the rung's
Tier M in [−2.349241400692331e-16,
+1.3703405805180733e-15] — the slice AT the line,
within ~1.5e-15 either way. **The trend named
the right slice and the right direction, and it
is refuted in magnitude.** The read is
−0.03595768883802092: an erosion of
0.03595768883803034 this step, ~4.5×10^12 times
the extrapolated step (8.054378342941531e-15,
continuation C).

The anatomy of the refutation is measured, not
inferred (stage 2's growth reads, section 5):
the banked Tier M trend tracked the slice's
MINIMUM margin, which at every banked rung was
attained at dust points (~1e-14). The binding
population at this rung — radius 24.2656185899,
frozen margin +0.187…+0.190 — is a different
population. It already carried a defect of
0.1217…0.1491 at T = 10.15808 (its margins there
read +0.0376…+0.0681: healthy, and invisible in
the min statistic, which the dust points still
attained), growing ×~1.5 per step to
0.1910…0.2227 at the rung, where it crossed the
frozen margin at 7 of 26 directions. A
min-statistic trend tracks whichever population
attains the min; between the last banked rung
and this one, the populations exchanged. The
trend's form (a smooth erosion of the min) was
therefore never a model of the slice's binding
defect, and it is retired as one: the quantity a
successor registration must carry is the
per-population defect at the watch radius (now
banked at two Ts), not the slice min.

## 5. The channel attribution (stage 2)

The 1121-form five-channel decomposition of the
deciding statistic (mm) at the 7 kill points
(`p1124_channels.json`, `p1124_decomp.json`;
IC-1 FULL == banked mm and IC-2 EMPTY == QS
qs_mm pass at diff 0.0 at all 7 points):

- **BDR carries the break**: summed telescoping
  share **0.9975133327736129** (per-point
  0.9972…0.9979; telescoping = LOO = ALONE to
  ~5e-4 at every point). BDR is JB1·β̇ in the
  Ftr slot through the morph writes live at
  β = 1.0343574207223685 at this radius,
  entering the SEC leg quadratically — the
  defect's measured growth across the step
  (×1.49…1.57 per point) matches the 1/T²
  factor 1.5625, 1085's mechanism.
- **DEV carries 0.0024866672263871613** summed
  (per-point 0.0018…0.0028).
- **VJ = BDD = BDV = 0.0 exactly** at every
  point, in all three share forms: no β̈ channel
  and no β̇-quadratic VJ channel is present at
  all.

The routing consequence is exact: BDR's only
schedule factor is β̇ at the slice, and DEV's
terms are β̇·v_S / β̈·v_S — at a dwell centre
β̇ = β̈ = 0.0 exactly, so the centre-addition
zeroes the measured carrier by construction and
the slice reads its frozen state (qs_mm
+0.187…+0.190 at these points; the slice's
frozen Tier M is +9.424718923459605e-15 by the
banked record). This is the same genus as the
D/E/F17 setters and their cures, at the form's
last moving slice.

## 6. Cluster C, centre by centre

C's reads against the pre-registered expectation
(the banked record under this form: 0 at every
centre at every banked T; any C kill at the rung
would be a material change):

| centre u | banked (1122/1123) | carry read (T = 10.15808) | rung read (T = 8.126464) |
|---|---|---|---|
| 0.3 | 0 | 0 | 0 |
| 0.5 | 0 | 0 | 0 |
| 0.6 | 0 | 0 | 0 |
| 0.7886751345948129 | 0 | 0 | 0 |

C read ZERO at every centre at the rung, and no
C kill at any non-centre slice — the expectation
met exactly, on a rung that failed elsewhere.
At every centre the DEV terms vanish (β̇ = β̈ =
0.0 exactly at every centre at this T, u_f
included — section 2 of the registration), so
the slices read their frozen states. **No
material change.** PROMOTED was not fired; C was
not a target, and is not acted on.

## 7. What the failure means, and its strength

The six-knot multi-dwell form has a located
floor: it carries T = 10.15808 outright (1123,
reproduced here) and fails T = 8.126464 at
exactly one slice — its only moving one. Every
banked setter family remains cured at the rung
(D, E, F17, C and the BDR address at u_f all
read their frozen states); the descent's
residual is the watch slice's own BDR defect at
radius 24.2656185899, a setter of the same genus
as every previous rung's, at the address the
form itself left moving. Under the campaign's
registered centre-extension rule, that is a K3
(scoping) outcome, not a failure of the form's
mechanism: the form manufactures nothing here —
its centres all read exactly their frozen
states — it simply has one slice left un-centred,
and that slice's carrier is the measured BDR
channel the centre device exists to zero.

**Strength, stated plainly (the registered
instrument limitation):** the TD auditor reads
its 7-slice grid. The schedule's peak |β̇| =
0.1053041027438257 occurs at u = 0.55, BETWEEN
audit slices, and peak |β̈| = 0.39900793920763705
at u ≈ 0.57885; a between-slice break is outside
this test's strength. The failure reads:
T = 8.126464 fails under the multi-dwell
schedule ON THE AUDIT GRID, at the watch slice,
debt 7; the floor statement T* ∈ (8.126464,
10.15808] is a statement within the six-knot
multi-dwell family on that grid. The standing
schedule's own record (T* ∈ (12.6976, 15.872]
modulo C) is untouched as a record about that
schedule.

## 8. The successor, priced (K3)

**THE CENTRE-ADDITION: the watch slice made a
centre; the rung T = 8.126464 re-probed.** Priced
at the campaign envelope — **28 audits / 4,000
screens / 500 refined** — and NOT executed inside
this phase. Its form:

- A seventh knot at u_w = 0.21132486540518708
  carrying the multi-dwell's own s(u_w), by
  1122's registered conversion (s = (β(u_w) −
  1.0)/0.25 with β(u_w) = 1.0343574207223685 from
  the six-knot interpolant): the extended
  schedule visits β(u_w) bit-for-bit with
  β̇ = β̈ = 0.0 exactly there, zeroing the BDR
  carrier's only factor (section 5).
- Contents: a registration (the extended
  schedule table; the centre-set change on its
  face); stage 0 with PATH / F17SET record
  controls, SCHED for the extended form, and
  canon-equal reproductions of the reads the
  extension leaves bit-identical (the
  T = 12.6976 control and the T = 10.15808
  carry — every existing slice keeps its β and
  its zero jets); the deciding probe
  T = 8.126464 under the extended form, bar
  debt 0 outright; C reported centre by centre
  against the extended centre set. Expected
  actuals from this phase's structure: ~21
  audits / ~1,160 screens / adjudications as
  required.
- The structural fact the successor's
  registration must state on its face: with
  u_w a centre, EVERY slice of the audit grid
  is a dwell centre — on the grid, every slice
  reads its frozen state at every T, and the
  extended form's deciding content lives
  entirely between slices (the new
  between-centre peaks on the [0, u_w] and
  [u_w, 0.3] pieces, and the standing peak at
  u = 0.55, are outside its strength). If the
  successor carries the rung, the next rung
  T = 6.5011712 prices under the extended
  (seven-knot) form at the same envelope, with
  that restated limitation as the campaign's
  named open flank.
- Charging the successor is the parent's call;
  nothing here is committed.

## 9. Spend and incidents

Total: **21 audits / 1,162 screens / 7 refined**
against caps 28 / 4,000 / 500 (stage 0: 14 / 700
/ 0; the rung probe: 7 / 357 / 7 — 350 slice
screens + 7 QS-attribution screens, 7 mp
adjudications; stage 2: 0 / 105 / 0 — 7 points ×
15 charged masked/growth reads). The QS mirror
stayed at zero (absent file; no QS-route work
beyond the attribution form, which charges
through the ledger). No guard stop fired; no cap
was approached.

Incidents: **none.** One observation, not an
incident: the stage logs carry the pre-existing
`RuntimeWarning` from `p752_lib` at import (a
guarded log evaluation in the shared lineage,
present in prior phases' runs); no deciding read
touched it — every deciding read of this phase
was finite, and the attribution's controls
(IC-1 / IC-2) tie the masked reads to the banked
records at diff 0.0.

Deliverables: `p1124_registration.md`,
`p1124_schedule_table.json`, `p1124_stage0.json`,
`p1124_probes.json`, `p1124_channels.json`,
`p1124_decomp.json`, `p1124_memo.md`,
`p1124_verdict.json`, `p1124_spend.jsonl` (+ the
QS mirror at zero). No ledger append by this
phase.
