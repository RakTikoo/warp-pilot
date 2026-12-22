# Phase 1126 — Memo: TD-DENSE-13 — THE
# BETWEEN-SLICES AUDIT AT T = 8.126464

**VERDICT: K3 — THE DECIDING PROBE DID NOT
COMPLETE AT MP STRENGTH (ENVELOPE STOP,
I-1126-3); THE BANKED PARTIAL IS THE f64
CENSUS, AND IT IS NOT CLOSE.** The centre
half of the bar passes in full: the 7 centre
slices reproduce 1125's re-probe canon-equal
(debt 0). The mid-slice half was read at f64
strength and stopped there: all 6 mid-slice
f64 reads completed, then the adjudication
loop exhausted the refined cap (500 of 608
f64 bad events) and the cap guard raised;
the in-memory slice records and the 500
completed adjudications were lost with the
run. A no-adjudication recovery re-read
banked the f64 census: **608 f64 bad events
at 5 of the 6 midpoints** — whole radial
bands, im_over_scale to 0.9998, ordered by
the midpoints' β̇. **The deciding (mp)
mid-slice debt is UNREAD and is not claimed
anywhere in this record.** The bar does not
pass (its second clause was not decided);
the verdict routes K3 under registration
section 6 (an envelope stop before the
probe completes; a non-finite read
population beyond the envelope's
adjudication), with the successor priced in
section 5.

## 1. The instrument

TD-DENSE-13 (1125's scoping, charged at
entry 2205): a Tier D read over the 13-slice
grid — the 7 centres of `H1018.SLICES_D`
plus the 6 interval midpoints of the
extended knot set (0.10566243270259354,
0.25566243270259353, 0.4, 0.55,
0.6943375672974064, 0.8943375672974064) —
at T = 8.126464 under 1125's extended
(seven-knot) form, unchanged. Each
interval's peak |β̇| sits at its midpoint;
the grid reads exactly where each piece's
jets are largest. The named midpoint is
u = 0.55 (β = 1.14782, |β̇| =
0.1053041027438257, the schedule's global
peak). The machinery change is the scoped
one: `run_schedule` takes a `slices`
parameter and iterates it; every deciding
read is the shared code, verified
end-to-end by the stage-0 canon-equal
control. The probe was executed as the
stage-0 centre run plus the stage-1
mid-slice run, assembled (slice reads are
independent; registration section 2).

## 2. Entry controls (stage 0 — all pass)

- EC-1126-PATH / EC-1126-F17SET (record
  level): 1105's path (156 writes, diff 0.0)
  and QS record (28/28, holds) reproduce;
  1105's classification and the F17/C family
  sets reproduce at diff 0.0.
- EC-1126-SCHED13 (algebra): the extended
  schedule's jets at all 13 grid slices
  equal the filed p1126 table at diff 0.0;
  the 7 centre rows equal 1125's filed
  extended rows; the per-piece peak |β̇|
  values recomputed equal 1125's filed
  piece peaks at diff 0.0, and the β̇ at
  each grid midpoint equals the filed peak
  value at diff 0.0. (First run stopped on
  a label-equality wording — the filed
  mesh argmax label on [0.0, u_w] sits 1 ulp
  below the exact midpoint; the bar was
  amended to the value before any live read:
  I-1126-1, registration sections 2/5.)
- EC-1126-PROBES1125 (record level): 1125's
  re-probe (debt 0, K1, centre fidelity
  pass) and the comparison base (1124's
  six-knot rung, debt 7 all at u_w, K3,
  BDR summed share 0.9975133327736129)
  reproduce from the primary records.
- EC-1126-CENTRES (live): the 7 centre
  slices under the extended form reproduce
  1125's re-probe **canon-equal** (entry +
  slices + adjudications + attributions,
  diff 0.0, the schedule provenance string
  excluded), debt 0. (The control's first
  run was vacuous — the new parameter was
  shadowed by its local, zero slices read;
  the control FAILED on presence diffs as
  designed, the local was renamed, the
  vacuous records unbanked, the re-run
  canon-equal: I-1126-2.)

Stage 0 spend: 7 audits / 350 screens /
0 refined — the scoped figure exactly.

## 3. Stage 1: the stop (I-1126-3)

The mid-slice run (`run_schedule` over the
6 midpoints, adjudication on) read all 6
slices (6 audits / 300 screens), then
adjudicated in the standing order. The f64
bad-event population was 608 — against a
lineage adjudication reserve of 70 refined
and a campaign cap of 500. The 500th
adjudication charge brought refined to the
cap; the 501st raised the guard inside
`run_schedule`, which banks nothing before
adjudication completes, so the run's slice
records and its 500 completed
adjudications were lost. The stage file
records the stop; **the lost adjudications
are not quoted as reads anywhere** (their
outcomes are unbanked; the printed log
tail is not a record).

Recovery (stage 1b, registered as the
partial): the 6 mid-slices re-read with
adjudication off (6 audits / 300 screens /
0 refined), banking the f64 slice records
and the full bad-event census
(`p1126_probes.json`: `mid_slices_f64`,
`mid_f64_census`). Precedent noted for
future registrations: a probe whose event
population can exceed the refined reserve
must checkpoint its slice records before
adjudication, or adjudicate in capped
tranches.

## 4. The f64 census (the partial)

f64 strength only. `debt_f64` counts the
deciding form's bad events (non-finite mm,
mm < 0, or not typeI_free) before any mp
adjudication:

| mid u | interval | β | β̇ | debt_f64 | Type-I-flag* | margin-only | max im |
|---|---|---|---|---|---|---|---|
| 0.10566243270259354 | [0.0, u_w] | 1.0171787103611842 | 0.037511947187746905 | 62 | 38 | 24 | 0.9998255231712969 |
| 0.25566243270259353 | [u_w, 0.3] | 1.0375637103611843 | 0.01668516659225983 | **0** | 0 | 0 | — |
| 0.4 | [0.3, 0.5] | 1.082885 | 0.0971709528276997 | 254 | 192 | 62 | 0.9950897321684208 |
| 0.55 (named) | [0.5, 0.6] | 1.14782 | 0.1053041027438257 | 215 | 143 | 72 | 0.9607780084267274 |
| 0.6943375672974064 | [0.6, u_f] | 1.18837807327745 | 0.04338318453302809 | 63 | 55 | 8 | 0.9230395031976242 |
| 0.8943375672974064 | [u_f, 1.0] | 1.22805807327745 | 0.04791304929812951 | 14 | 5 | 9 | 0.27038410902208976 |

*Type-I-flag = the f64 record's typeI_free
reads False (mm non-finite at those
points); "margin-only" = typeI_free True
with mm < 0. Total: **608**.

What the census establishes, at f64
strength, stated as observation — NOT as
the channel attribution (section 5):

- **The population is β̇-ordered.** The
  only clean midpoint is the one with the
  smallest |β̇| (0.0167, on the short
  [u_w, 0.3] piece); the two dirtiest are
  the two largest |β̇| (0.0972, 0.1053).
  Every midpoint with |β̇| ≥ 0.0375 is
  dirty.
- **The breaks span whole radial bands**,
  not single addresses: at u = 0.4 the
  involved radii run
  9.4406185899–12.600973929 (18 radii) and
  22.7906185899–24.3656185899 (13 radii),
  plus the anchor radius; at u = 0.55, the
  same inner band (18 radii) and
  22.7906185899–24.4656185899 (11 radii),
  plus the anchor. At u = 0.10566 the band
  is the 24.1156185899–24.2656185899 group
  plus 17.6156185899 and the anchor.
- **The anchor radius (2.5906185899,
  cluster C's address) carries f64 bad
  events at every dirty midpoint** (10 /
  12 / 12 / 8 / 9 per slice, 51 total). At
  f64 the radius rule would classify them
  C if they survive adjudication; their mp
  classification is unread. This is not a
  material change of the centre record (C
  read 0 at every centre, reproduced
  canon-equal); it is the registered
  mid-slice C exposure, now measured at
  f64: C's carriers are live at the
  midpoints, and the anchor breaks there.
- **R_F = 24.5156185899 is clean**: 0 f64
  bad events at R_F across all 13 slices;
  the u_f and watch slices read 0. The
  fragile address the centres protect is
  not where the midpoints fail.
- **Two populations are visible at f64.**
  A Type-I-flag population (433 events,
  mm non-finite, im to ~1.0) spread over
  the radial bands, and a margin-only
  population (175 events) whose deepest
  finite minima at the two [0.6, u_f] /
  [u_f, 1.0] midpoints are dust-scale
  (−2.34e-14 / −2.66e-14 — the anchor
  hairline genus's scale), against
  −0.105 / −0.351 / −0.689 at the three
  high-β̇ midpoints.

## 5. What is NOT decided, and the
## successor (priced)

**Not decided by this phase:** the
mp-strength mid-slice debt (unread); the
classification at deciding strength; the
channel attribution (which carrier —
BDR / DEV / VJ / BDD / BDV — carries the
midpoint breaks, per point and summed);
the 1121-form β̇-budget read at the
midpoint states; and with them the K1/K2
question in its registered form (the
attribution is what separates "the
schedule's motion breaks the rung" from
"a frozen setter sits at a midpoint").
The registered stage 2 requires post-mp
kills; none are banked, and the refined
cap is exhausted, so it could not run.
This is stated plainly as the phase's
limit, not papered over: the census is
f64 evidence of a large, β̇-ordered,
band-wide failure — it is not the
attribution, and no carrier is named in
this record.

**Successor: TD-DENSE-13-MP** (posed and
priced here; charging is the parent's
call):

- **Part 1 — the mp completion.** Re-read
  the 13 slices with slice records
  checkpointed BEFORE adjudication (the
  I-1126-3 repair), adjudicate the 608
  banked f64 bad events at the lineage
  rate (1 refined each), then QS-attribute
  the mp-confirmed kills (1 screen each).
  Price: **13 audits / ~1,300 screens /
  ~700 refined** (608 adjudications + ~90
  reserve). The successor's refined cap
  must be set from this census — the
  campaign envelope's 500 is what stopped
  this phase.
- **Part 2 — the channel attribution.**
  The five-channel decomposition per
  mp-confirmed kill point (1124's stage-2
  form: 17 masked reads per point, the QS
  screen already charged in part 1), the
  carrier named per point and summed, and
  the 1121-form β̇-budget read at each
  dirty midpoint's state. Price: **18
  screens per kill point** (17 masked + 1
  QS), charged against the confirmed set's
  measured size from part 1 (≤ 608 points
  → ≤ ~10,944 screens); audits / refined
  nil. If the confirmed set is large, a
  per-slice / per-radius
  representative-point form is a scoping
  decision for the successor's
  registration, not assumed here.
- **Routing after the successor:** if the
  breaks are motion-carried (BDR/DEV
  through β̇), the centre-addition
  recursion 1125 posed (a knot at each
  dirty midpoint carrying the extended
  form's own s there) is the priced route
  — with the census's caveat on its face:
  the breaks span whole radial bands, so
  the recursion's success is not a
  formality, and each added centre moves
  the untested content to finer intervals
  whose β̇ peaks halve but do not vanish.
  If a frozen component appears (qs_bad
  True at any point), the midpoint setter
  is a frozen-record fact and routes as
  1125's K3 routed.

## 6. The stopping rule (posed, not
## executed — registration section 7)

Centres at every slice of any fixed grid
always leave the between-grid content
unread; densification is a strength
ladder, not a terminus. What would ever
let the campaign call a rung carried at
FULL strength:

- **(A) Two successive densifications
  carrying.** TD-DENSE-13 and TD-DENSE-25
  both read debt 0 outright at the rung.
  A stated convention (two halvings of
  the untested intervals; the second grid
  reads at 0.5625 of each piece's peak
  |β̇|). It bounds nothing between the
  finest grid's points and claims nothing
  there — a convention, named as one.
- **(B) A between-slices β̇-budget
  certificate in 1121's located-bracket
  form.** Located β̇ brackets per binding
  radius on a β-mesh covering the states
  each piece visits, refined until the
  bracket's state-to-state variation is
  inside the margin between the piece's
  peak |β̇| and the bracket; the schedule's
  peaks are then checked against the
  budgets interval by interval. (1121
  located exactly two budgets, both at
  R_F: 0.004548329093764448 at β =
  1.2061161465549 and 0.09306015506867427
  at β = 1.2332531754730547. This census's
  bearing: the dirty midpoints' β̇
  (0.0375–0.1053) sits between those two
  located budgets, at other radii and
  other states — the certificate's mesh
  is the work, and it is a scoping of its
  own.)
- **(C) A TD margin-variation
  certificate.** The QS continuum's
  standing route (986/987's
  margin-variation certificate, validated
  at entry 2044) carried into the TD
  auditor: bound the deciding margin's
  variation over each knot interval from
  the interval's read values and the jets'
  variation across it, certifying the
  interval minimum from finitely many
  reads. The only one of the three that is
  a certificate rather than a convention
  or a budget check; posing it as a
  construction is a scoping of its own.

**TD-DENSE-25, priced for comparison:**
the 13-slice grid plus the 12 quarter
points of the extended knot intervals
(arithmetic filed in
`p1126_schedule_table.json`). Stage 0 =
the 13 reproductions canon-equal to this
phase's probe records (13 audits / 650
screens); stage 1 = the 12 quarter reads
(12 audits / 600 screens); adjudication
at 1 refined per f64 bad event — **at
this rung the 13-grid event population is
already 608, so a 25-grid read here
carries a refined exposure in the
thousands, not the lineage 70 reserve**;
the envelope must be set from the census.
Registered caveats: at the quarter points
|β̇| is 0.5625 of the piece peak, and the
pieces' |β̈| peaks sit at piece fractions
(3 − √3)/6 ≈ 0.21132486540518713 and
(3 + √3)/6 ≈ 0.7886751345948129 — not at
the quarters; TD-DENSE-25 reads near, not
at, the β̈ peaks.

**The census's bearing on the rule:** the
ladder is a strength ladder for rungs that
pass. This rung does not pass at
densified strength, so (A) cannot be the
campaign's next step here — there is no
first densification carry to succeed. The
question the census selects is the
attribution (successor part 2), behind
which (B) and (C) remain the posed
full-strength routes.

## 7. Campaign state

Stated in both strengths, as the routing
requires:

- **Slice-grid strength:** the rung
  T = 8.126464 CARRIES under the extended
  form (1125 K1; reproduced canon-equal
  here). The descent has carried every
  rung T = 15.872 → 8.126464 on the audit
  grid.
- **Densified strength:** the rung does
  NOT carry at f64 strength (608 bad
  events at 5 of 6 midpoints); the
  deciding (mp) read is unread. No
  densified-strength T\* figure is
  quoted. The six-knot form's floor
  (8.126464, 10.15808] and the
  standing-schedule record stand as their
  own.
- **T = 6.5011712 is NOT charged from this
  phase.** Its combined registration
  (1125's scoping) presupposed a densified
  carry at this rung; this record does not
  give one. The campaign's next deciding
  step is the successor of section 5 —
  the mp completion and the attribution at
  the midpoints — not a further descent
  and not TD-DENSE-25 at this rung.

## 8. Incidents

- **I-1126-1** (stage 0, pre-read): the
  SCHED13 peak-location clause demanded
  the filed mesh argmax label equal the
  exact midpoint on every piece; on
  [0.0, u_w] the filed label sits 1 ulp
  below the exact midpoint. The peak
  VALUE at the grid midpoint equals the
  filed peak at diff 0.0 on every piece.
  The bar was amended to the value
  (registration sections 2/5, on the
  face) before any live or deciding read;
  the EC re-ran and passed. Spend at the
  stop: 0.
- **I-1126-2** (stage 0): the first
  EC-1126-CENTRES run was vacuous — the
  new `slices` parameter of `run_schedule`
  was shadowed by its local `slices = {}`,
  so the loop iterated an empty dict (zero
  slices, zero spend, a vacuously-clean
  summary). The canon-equal control caught
  it (presence diffs on every slice key)
  and FAILED as designed. The local was
  renamed `slices_out`; the vacuous
  records were unbanked; the re-run is
  canon-equal. No deciding arithmetic was
  touched by the repair.
- **I-1126-3** (stage 1): the envelope
  stop of section 3 — adjudication
  exhausted the refined cap (500 of 608
  events) and the guard raise inside
  `run_schedule` lost the run's in-memory
  slice records and its 500 completed
  adjudications. Recovery: the stage 1b
  no-adjudication re-read banked the f64
  census (6 audits / 300 screens / 0
  refined). The lost adjudications are
  not quoted as reads anywhere.
- Non-incident observation: the stage
  logs carry the pre-existing p752_lib
  RuntimeWarning at import (present in
  prior phases' runs); no deciding read
  touched it.

## 9. Spend

| stage | audits | screens | refined |
|---|---|---|---|
| stage 0 (entry controls) | 7 | 350 | 0 |
| stage 1 (mid run + adjudications to the stop) | 6 | 300 | 500 |
| stage 1b (f64 census recovery) | 6 | 300 | 0 |
| **total** | **19** | **950** | **500** |
| caps | 28 | 4,000 | 500 |

The refined total sits AT the cap — the
stop's cause, recorded on the face. The
audits and screens land inside the scoped
projection's family (13 planned + 6 for
the census recovery).
