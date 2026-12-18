# Phase 1018 — The Pose Under the Time-Dependent Auditor

**Charge** (ledger entry 2083): audit 992's banked v2 pose —
982's member plus 120 morph writes, carrying β = 1.0 → 1.25
with debt 0 at 24 instants in the QUASI-STATIC form — in the
TIME-DEPENDENT form (entry 2007 clause (c): the deciding form
for any pose claim), using 1003's validated auditor
(`phase1003/work/p1003_lib.py`). Registration:
`phase1018/work/p1018_registration.md`, filed before any
deciding read, with Amendment A-1018-1 (below).

## Verdict, per schedule class

Schedules: β(t) = 1 + 0.25·s(t/T), s the quintic
smootherstep; FAST T = 31 (one transit time), MEDIUM T = 310,
SLOW T = 3100 (one hundred transit times). Deciding set:
Tier D — 192 radii, a registered subset of the 1,627 extended
audit radii (all extended radii within ±0.075 of a morph
centre, every 16th outside those spans, the dust attainer
always included), 26 directions, 7 time slices per schedule.
The β-range is [1.0, 1.25] only: 992's record carries no
sub-1 pose segment, so no 0 → 1.25 control arm exists
(registration §3).

- **SLOW (T = 3100): T1 — THE POSE CARRIES IN THE
  TIME-DEPENDENT FORM** on this schedule class. Debt 0 at all
  7 slices. Thinnest TD instant: u = 1.0 (β = 1.25),
  Tier-M-nonvac +3.166782786427843e-14 — the endpoint, a
  zero-acceleration state, where the thinnest margin is the
  member's inherited dust attainer (r = 2.5906185899, SEC
  leg) at exactly its quasi-static value. Thinnest interior
  instant: u = 0.7887 (β = 1.2333), +3.1800500618379316e-14.
  At SLOW the TD terms perturb the quasi-static margins only
  at the 1e-15 level.
- **MEDIUM (T = 310): T2 — TD-BOUNDED.** Debt 21 at one
  slice: u = 0.3 (β = 1.0408), all 21 events at
  r = 24.2509739290 (16 non-Type-I; 5 Type-I with SEC margins
  −0.00325 … −0.01018). Every other slice debt 0.
- **FAST (T = 31): T2 — TD-BOUNDED.** Debt 26 at u = 0.2113
  (β = 1.0167, r = 24.2156185899, 26/26 non-Type-I) and 26
  at u = 0.3 (β = 1.0408, r = 24.2509739290, 26/26
  non-Type-I). Debt 0 at the remaining slices — including
  u = 0.5, the β̇-maximum slice, where the thinnest margin
  is TD-reduced to +1.645598788815129e-14 (vs the
  quasi-static +3.2788369713287944e-14 at β = 1.125) but
  stays positive.

All 73 kill events were mp-adjudicated: **73/73 confirmed
bad, 0 overturned** (the five MEDIUM margin breaks reproduce
their f64 SEC values in mp to ~1e-17 absolute).

## The kill anatomy

The kill is **acceleration-driven and heals as the ramp
slows; it is not schedule-independent.**

- *Attribution:* all 73 kill events are quasi-static-LEGAL
  at the same (β, radius, direction), with QS margins
  +0.0191 … +0.1211. The kills are purely time-dependent
  effects; nothing in the QS record at those addresses is
  bad.
- *Driver:* the kills sit at u = 0.2113 (the β̈ extremum of
  the schedule) and u = 0.3, and NOT at u = 0.5 where β̇ is
  maximal and β̈ = 0 (debt 0 there at every schedule). The
  second-derivative TD terms (F_tt ∝ β̈·F_β, with the
  β̇²·F_ββ terms at the same 1/T² scaling) drive the kill.
- *Addresses:* both kill radii are anchor-cluster addresses
  and are exactly the centres of morph-write batches that
  are mid-turn-on at the kill instant: r = 24.2156185899
  (batch segment [1.015, 1.020]; kill at β = 1.0167) and
  r = 24.2509739290 (batch segment [1.040, 1.045]; kill at
  β = 1.0408). This is 992's v1 partial-turn-on weakness,
  now priced by the actual time derivatives instead of the
  quasi-static interpolation: while a batch turns on, the
  shape's β-velocity is concentrated at its own centre, and
  the β̈-weighted TD terms overwhelm the local margins
  (QS margins there are only +0.019 … +0.121).
- *Healing:* at r = 24.2509739290, u = 0.3 — debt 26
  (T = 31) → 26 (T = 100, im/scale 0.925) → 21 (T = 310,
  worst margin −0.01018) → 0 (T = 1000, +0.01644) → 0
  (T = 3100, +0.01882, QS limit +0.0191). The defect
  (QS margin − TD margin) falls 0.029 → 0.0026 from T = 310
  to T = 1000, a ratio of ~11 over a T-ratio of 3.2 —
  consistent with the 1/T² (β̈) scaling. Healing scale
  T* ∈ (310, 1000) by reads, ≈ 3.9e2 by extrapolation.
  At r = 24.2156185899, u = 0.2113 — debt 26 (T = 31,
  non-Type-I) → 26 (T = 100, Type-I but margin −0.21224) →
  0 (T = 310, +0.06818) → QS +0.1211; T* ∈ (100, 310).

## Controls and consistency

All five entry controls pass (banked in
`p1018_stage0.json`): the auditor's static reduction
replicated at max rel ΔG = 0.0 exactly (EC-1018-Vc); the
constant path on 982 reproduced (EC-1018-Va, worst tolerance
ratio 4.09e-08, identical to 1003's own banked control
values); amplitude affinity of the pose jets (EC-1018-AFF,
4.55e-13); the β(t) feeding device verified against direct-β
reads at 8.44e-15 (EC-1018-D — the auditor takes β as a
constant, so the audit feeds β_auditor = 1 with the surface
S̃(t, r) = β(t)·S(t, r), an algebraic identity for
g_tx = −Φ·β(t)·S(t, r)); and the zero-acceleration limit
reproduces 992's banked quasi-static decisions on Tier D at
β ∈ {1.0, 1.125, 1.25} with debt 0 and the attainer SEC
reproduced to ≤ 2.5e-13 relative (EC-1018-QS, as amended).
Inside the TD passes themselves, the endpoint slices u = 0
and u = 1 (zero-acceleration states) reproduce the
quasi-static values exactly at all three schedules.

Tier P (the off-lattice probe set: centre ±0.003 offsets,
midpoints, covering radii — never deciding) reads the known
Gate-69 comb background, essentially schedule-independent
(debts 754/754/754, 1346/1345/1344, 1613×3, 1940/1939/1939
across FAST/MEDIUM/SLOW; worst margin ≈ −13156 constant).
The TD form neither creates nor cures the comb; it is the
static off-lattice anatomy already on record.

## Scope statements (carried on the face)

- The verdict is stated on the registered Tier D subset of
  the extended audit set. The full-lattice all-instants TD
  audit is Gate-70's form, not this phase's.
- **V-a′:** the schedules move the shift parameter β and the
  shape together in the centre-fixed frame; the bubble
  centre never translates. Nothing here audits a translating
  pose, and no verdict transfers to one — 1003's V-a′
  measurement stands (a translating pose does not reproduce
  steady-boost reads).
- **996 receipt:** the pose's shapes inherit the member's
  equilibrium question (996 T2; 994 showed the geometry is
  realisable by an on-equation field at 93 knots). A TD
  carry is a legality statement about the metric family, not
  a persistence statement. Nothing here settles it.
- Gate-70 is the parent's charge, on a T1 verdict. The SLOW
  class is a bona fide TD carry on the registered subset;
  whether Gate-70 attaches to a schedule-class-restricted
  carry is the parent's call. 992's extension probes past
  β = 1.25 were not run (held behind the parent).

## Incidents

- **I-1018-1:** stage-0 attempt 1 crashed inside EC-1018-QS
  on a radius-index rounding boundary (a cluster midpoint at
  a 9-decimal rounding edge); the index was rebuilt as a
  nearest-radius lookup with a 1e-6 assertion and stage 0
  re-run in full. Controls are charged per attempt in the
  spend file (1003 precedent).
- **I-1018-2:** EC-1018-QS as first registered demanded
  992's debt-0 decisions over the off-lattice probe set,
  where the bare member is genuinely bad at β = 1 (Gate-69's
  comb anatomy — every flagged radius lies outside the 1,627
  extended radii, while the attainer reproduced the banked
  values exactly). The control and sampling were redesigned
  before any stage-1 deciding read as **Amendment
  A-1018-1** (two tiers; the QS control on Tier D with mp
  adjudication of dust events). A first pass condition also
  misstated the Tier-M clause (it compared the raw subset
  minimum, which is 0.0 at exact-vacuum events, against the
  non-vacuum banked value); corrected to the reposed
  non-vacuum convention — the underlying reads were already
  debt-0 and exact. Stage 0 ran four times in total across
  these repairs; all runs are charged in the spend file.
- **I-1018-3:** stage 1's first three launches crashed on
  driver bugs (a results-path attribute name, twice; a
  Schedule API call). One Tier D pass (FAST, u = 0) was
  charged but unbanked in the third attempt and re-charged
  on the successful run (+4,992 screens, inside caps).
- **I-1018-4:** the first mp-adjudication pass failed on
  all 73 kill events (`mp.eig` returns its eigenvalues as a
  list; the helper indexed it as a matrix). Fixed; all 73
  re-adjudicated and confirmed. 146 refined charged for 73
  decided events.
- Disclosed uncharged diagnostics: one 26-point smoke probe
  (MEDIUM, u = 0.5, R_NUC) during debugging, and one
  4,992-point β = 1.0 Tier D quasi-static diagnostic read
  used to design the corrected Tier-M clause (its values
  were reproduced by the charged control re-run). The AFF
  control's jets980 evaluations (~930 point-jets over three
  β) were charged under its audit count rather than as
  screens; immaterial against the caps.

## Spend

63 audits / 196,633 screens / 146 refined against caps
250 / 200,000 / 20,000 — all inside. One append-only spend
file (`p1018_spend.jsonl`), mirrored after every stage, the
cap guard reading the cumulative file inside the iteration
loop.

## Files

- `results/p1018_stage0.json` — entry controls.
- `results/p1018_audit.json` — the TD audit record (all 33
  slice records with bad-event lists).
- `results/p1018_stage2.json` — adjudications, QS
  attributions, scaling reads.
- `results/p1018_verdict.json` — the verdict record.
- `work/p1018_registration.md` — registration +
  Amendment A-1018-1; `work/p1018_lib.py`,
  `work/p1018_stage0.py`, `work/p1018_stage1.py`,
  `work/p1018_stage2.py`.
