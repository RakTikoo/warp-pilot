# Phase 1083 — THE β″ REDESIGN — MEMO

**Charge:** ledger entry 2154 (phase 1081's priced
successor (a), charged by the parent's disposition).
**Verdict: D3 — THE REDESIGN CANNOT BE POSED**
(detail in `p1083_verdict.json`; registration
`work/p1083_registration.md`; entry controls
`p1083_stage0.json`; construction algebra
`p1083_construction.json`). No path is banked, no
QS audit was spent, and stages 2–3 never ran: the
kill-test was decided by the stage-1 algebra, which
is what a stage-0 kill-test is for.

**One-line anatomy:** the β″ batch sits at the
bottom of the grid (segment [1.01, 1.06], 25 of the
28 grid points above its b0), so every re-placement
in 1068's genus either rescales its jets — which
poisons the assembled spec at 24–25 grid points,
whose QS re-verification alone exceeds the phase
envelope on all three units — or keeps its jets
(f_d = 1), which forces the segment to start below
β = 1.0 and puts the batch partially on at the
pose's start, changing the object being morphed;
and the term the redesign was priced to vanish —
the batch's ddf-weighted value-jet contribution at
the kill radius — already reads exactly 0.0 there.

## Scope receipts (on the face, as charged)

- **V-a′:** all TD reads are in the CENTRE-FIXED
  frame. No verdict here transfers to a translating
  pose.
- **996 receipt:** a TD carry is a LEGALITY
  statement, not persistence; 982's member's
  equilibrium question is inherited, not addressed.
- **Gate-69 inheritance:** the pose is built on
  982's member, whose continuum defence Gate-69
  REFUSED (entry 2041). Every instant inherits the
  comb. **Gate-70 is not engaged.** The TD leg's
  scope is Tier D (192 radii × 26 directions,
  7 slices) — SAMPLED strength, the strength of
  1018/1022/1032/1034/1066/1068/1081's TD reads. No
  continuum or interval claim is made by any number
  in this phase.

## Entry controls (stage 0) — ALL PASS, diff 0.0

REPRODUCTION class, same code path as 1081 (the
phase-local machinery is 1081's copied verbatim
with only spend plumbing redirected, caps changed,
identifier renames, and header provenance — verified
by normalised diff at registration; the deciding
modules are the shared files, byte-identical).
Banked targets loaded programmatically. Spend:
21 audits / 1,054 screens / 16 refined — the
registered expectation to the unit.

- **EC-1083-PATH:** the loaded redesigned path
  equals `p1068_path.json`'s record exactly —
  140 writes, max deviation 0.0, minimum turn-on
  width 0.050000000000000044.
- **EC-1083-FAST:** T = 31 reproduces
  `p1068_probes.json`'s T31.0 entry EXACTLY:
  carries False, debt_post_mp_total 12, per-slice
  {u = 0.2113…: 12, else 0}, per-slice debt_f64
  equal at all 7 slices.
- **EC-1083-T100:** T = 100.0 reproduces the
  T100.0 entry EXACTLY: carries True, debt 0 at
  all 7 slices, debt_f64 0 at all 7 slices.
- **EC-1083-T35.9:** T = 35.88735758884336
  reproduces 1081's probe-3 entry EXACTLY (debt 4,
  per-slice and debt_f64 equal), AND its 4 kills'
  QS attributions reproduce 1081's attribution
  records field-for-field (qs_mm
  0.012265583312250299 / 0.012258510768619231 /
  0.012259851580772169 / 0.012255942521271317,
  qs_bad False, radius 24.2656185899, dirs
  4/9/12/17) — the β″ attribution at diff 0.0.

## Stage 1(a) — the batch, as registered

Writes 24–27 (sigma/da/dm/dS, centre
24.2656185899, width 0.006) on the common segment
[1.01, 1.06] — identified from the record, exactly
the pre-registered set. Their design instant is
β_d = 1.06 (992's k_add = 11, LADDER24[11]; the
jets are float-identical across the
992/1032/1034/1068 records).

## Stage 1(b) — the JBB anatomy at the kill address

Measured through PoseJets1083 at
(β_s, r) = (1.016746824526945, 24.2656185899)
(jets init uncharged, as in 1066 stage 0):

- The batch's amp_derivs at β_s:
  (f, df, ddf) = (0.019864561731870838,
  +8.175344405700532, **+2045.4415106171662**) —
  the same for all four writes; ddf is the
  S″(u_s)/0.05² the pricing expected
  (u_s = 0.13493649053890155).
- The FAST slice jets: β̇ = 0.006720430107526881,
  β̈ = 0.0015019517928970495.
- **The batch's JBB vector at the kill radius is
  exactly 0.0 in all four profiles; the TOTAL JBB
  there is exactly 0.0; and NO other write has a
  nonzero |ddf·CONTRIB| at the radius either.**

The structural reason (measured on the same
algebra, disclosed as a post-stage-1 probe of the
banked construction record): the batch's writes
are Hermite jet writes whose value jet at their
own centre is their j0 — and j0 = 0.0 for all four
writes. The sigma write's contribution at the
centre radius is (value, d1, d2) = (0.0,
+2.864101107653431, −42.42398573034679) — exactly
its (j0, j1, j2). The machinery's JBB channel
accumulates ddf·(value contribution) only, so at
the centre it reads the j0 channel: zero. Compact
support zeroes every other write's value
contribution at the radius as well (all
contributions vanish two radius steps away). The
flanking radii (±0.003) DO carry the term — the
sigma value contribution there is ∓0.006293…/
±0.006020… (odd in Δr, as a j1-dominated bump must
be) and JBB_σ reads −12.872875436067241 /
+12.31327735633533 — but the auditor's point
evaluation is at the centre, where it is 0. JB at
the radius, by contrast, is large in the
derivative components (σ: (0, +23.415012967815173,
−346.8306944081098); a: (0, +0.19994133481604803,
+467.04266990913186); m: (0, −1.5309938059134554,
0); S: (0, −12.607173484325369, −7.523881897682445)).

What this does and does not say, on the face:
1081's banked healing law — the defect at the
address is β̈-dominated, ∝ 1/T² to ~2% — is a
measurement and stands untouched; nothing here
re-reads it. What the present measurement says is
that the carrier of that β̈-dependence at the
point is NOT the value-jet JBB channel at the
point, which is the term successor (a)'s pricing
named ("re-places the segment so the slice sits
where the JBB contribution vanishes"). That term
is already zero at the address. Which channel
carries the β̈-dependence into the point read is
an open anatomy question this phase poses and
does not settle (the flanking-radii JBB structure
and the JB derivative components are the measured
facts it must start from). The redesign's verdict
below does not rest on this finding — the search
decides it independently — but the finding is a
second, independent reason the (a) genus was
aimed at the wrong term, and it is recorded so
the successor's registration cannot price against
the same premise.

## Stage 1(c) — the placement search

Twelve registered records: seven placements
constructed and measured, five anchors failing
arithmetically before construction. Constraints
(as registered): C1 width ≥ 0.05 (the machinery's
floor), C2 batch off at β = 1.0, C3 batch ddf at
β_s exactly 0.0 on the branch read, C4 design
instant preserved by J/f_d (assembly deviation
≤ 1e-11 at β_d), and the envelope test of
section 3(d) — stage-0 actuals (21/1,054/16) +
846 screens / 124 refined / 2 audits per dirty
point + stage-3 fixed (14/712/30) ≤ caps
(55/9,000/1,200). The envelope admits **at most 8
dirty points** (screens binding: 9 points give
9,380 > 9,000).

| placement | C1 | C2 | C3 | C4 | f_d | dev@β_d | dirty | envelope |
|---|---|---|---|---|---|---|---|---|
| u=0, w=0.05 | ✓ | ✓ | ✓ (0.0) | ✓ | 0.9801354382681292 | 0.0 | **24** | ✗ (83/22,070/3,022) |
| u=0, w=0.10 | ✓ | ✓ | ✓ (0.0) | ✓ | 0.3750242174732154 | 3.5e-18 | **25** | ✗ |
| u=0.5, w=0.05 | ✓ | ✗ (f=0.0346) | ✗ (−1.28e-11) | ✓ | 1.0 | 0.0 | 13 | ✗ (61/12,764/1,658) |
| u=0.5, w=0.10 | ✓ | ✗ | ✓ (0.0) | ✓ | 0.9972312875383219 | 0.0 | 27 | ✗ |
| u=0.5, b1′=β_d | ✓ | ✗ (f=0.1717) | ✓ (0.0) | ✓ | 1.0 | 0.0 | 13 | ✗ |
| u=1, w=0.05 | ✓ | ✗ (f=0.7877) | ✓ (0.0) | ✓ | 1.0 | 0.0 | 13 | ✗ |
| u=1, w=0.10 | ✓ | ✗ | ✓ (0.0) | ✓ | 1.0 | 0.0 | 13 | ✗ |

Arithmetic failures (never constructed): u=0 with
b1′ = β_d — width 0.043253175473055 < 0.05 (C1);
u=0.5 with b0′ = 1.01 — width 0.013493649053890167
(C1); u=1 with b0′ = 1.01 — width
0.006746824526945083 (C1); u=0 with b0′ = 1.01 and
u=1 with b1′ = β_d — anchors impossible (u=0
forces b0′ = β_s; u=1 forces b1′ = β_s).

The anatomy in one paragraph per failure mode:

- **The only genus-faithful placements bust the
  envelope by > 2.4×.** u=0 (slice at the segment
  endpoint, S″ = 0) with the batch off at β = 1.0
  is the unique S″-zero geometry the constraints
  leave; both widths satisfy C1–C4 with the
  assembly bit-exact (deviation 0.0 and 3.5e-18
  against the 1e-11 bar). But f_d ≠ 1 (0.98014 /
  0.37502), so J′ ≠ J, and under the float-exact
  spec-identity rule every grid point where the
  batch is active in the old path is dirty: the
  batch's segment starts at 1.01, so that is 25
  of the 28 grid points — all but β_d itself,
  whose round-trip is bit-exact and which is
  therefore spec-identical. 24–25 fresh QS audits
  cost 48–50 audits / 20,304–21,150 screens /
  2,976–3,100 refined — over the caps on screens
  and refined BY THEMSELVES, before stage 0 or
  stage 3 spend a unit. This is the mirror image
  of 1068: batch 1 sat at high β with 9 exposed
  grid points and a dirty set of 8; this batch
  sits at the bottom of the grid and exposes all
  of it. The asymmetry is the address, not the
  construction.
- **Every f_d = 1 placement breaks the start
  identity — and busts the envelope anyway.**
  Keeping the jets (f_d = 1) requires b1′ ≤ β_d;
  with the slice on an S″ zero and width ≥ 0.05,
  the segment must then start below β = 1.0
  (b0′ ∈ {0.99175, 0.97349, 0.96675, 0.91675}),
  putting the batch 3.5% / 17% / 79% / (w=0.10)
  on at β = 1.0: the path would no longer start
  at 982's member — a different object, out of
  genus (C2). Their dirty sets are the family's
  minimum (13), and even 13 points give totals
  61 audits / 12,764 screens / 1,658 refined —
  over every cap. There is no width at which the
  family's dirty set fits: the minimum over the
  family is 13, the envelope admits 8.
- **The naive midpoint is not an exact zero.**
  u=0.5 at w=0.05 lands at u′_s =
  0.50000000000000111 in the segment's own float
  arithmetic, where S″ ≈ −3.2e-14 and the branch
  read gives ddf = −1.2789769243681836e-11 ≠ 0.0
  — C3 fails on the deciding read, not the
  formula. (The b1′ = β_d-aligned midpoint IS
  exact — u′_s = 0.5 by an exact halving, ddf =
  0.0 — and fails C2 instead.) At this β_s, the
  slice sits 0.0067 above the old segment's b0
  and 0.0167 above β = 1.0; that smallness is what
  simultaneously forces the width failures, the
  start violations, and the float inexactness.

**Disposition: D3-algebra.** No placement
satisfies C1–C4 within the envelope, so no path
was banked, the design-instant audit did not run,
and stages 2–3 did not run. Per the charge, the
fattening (b) stands as the successor (priced
below).

## The successor (D3's registered consequence) — priced

**Fattening, 1034's genus (1081's successor (b),
restated):** raise the QS margin floor at the
address from 0.0122559 to ≥ 0.0176859 (×1.442 —
FAST's worst measured defect, dir 17's 0.0176859),
so the defect is absorbed at the margin instead
of removed. On 1081's measured healing law the
crossing moves by 1/√1.442: **T\* ≈ 31.3** — FAST
nearly carries, but the defect remains and still
prices every faster schedule. Price by 1034's
measured fattening stages (1081's figures): a
targeted search at the address, QS re-verification
of the affected grid neighbourhood, and the FAST /
T100 probe set — **≈ 45–55 audits / ≈ 8,000–9,000
screens / ≈ 1,000 refined**. Two notes from this
phase's measurements, for its registration:
 (α) the fattening is robust to the open carrier
     question of section 1(b): it absorbs the
     defect at the margin whatever channel carries
     the β̈-dependence, and needs no premise about
     JBB at the point;
 (β) its QS exposure must be MEASURED at its own
     registration, not inherited from 1034's
     pricing: 1034's fattening writes sat at a
     high-β address, where the spec-identity dirty
     set is a small neighbourhood; a fattening
     batch added at THIS address (β ∈ [1.01, 1.06])
     changes jets, and under the same rule its
     dirty set runs to every grid point where the
     added writes are active — the 13–25-point
     character measured here. The envelope above
     is 1081's, by 1034 analogy, and is flagged as
     exposed to exactly that re-measurement.
Also available, uncharged: the carrier anatomy
(which channel carries the β̈-dependence into the
point read at the kill radius, given the value
channel reads 0 there while the flanking radii
carry ±12.9) is a pure-algebra + frozen-scan
question — the td lib's frozen_scan machinery
reads the frozen surface around the address
directly; priced at ≈ 15–25 audits / ≈ 1,500
screens / ≤ 100 refined at its own registration,
if a successor wants the mechanism before it
prices a construction against it.

## Incidents and spend

- **I-1083-1 (registration drafting tension,
  disclosed):** section 1's C1 ties the width
  floor to the machinery's own assert
  (b1′ − b0′ ≥ 0.05 − 1e-12), while section 6
  phrases the bar as ≥ 0.05 on the segment's
  floats. The u=0.5, w=0.05 candidate's width is
  0.049999999999999933: C1 passes on the section-1
  reading and fails on the strict section-6
  reading. Both readings are recorded per
  candidate in `p1083_construction.json`
  (C1 / C1_width_strict). No outcome depends on
  it: that candidate fails C2, C3 and the envelope
  independently, and no other candidate's width
  is within 1e-12 of the floor.
- No guard stop, no cap approach, no deciding
  read repeated or lost. (The p752 RuntimeWarning
  in the logs is inherited machinery noise,
  present across the pose phases.)
- **Spend: 21 audits / 1,054 screens / 16 refined**
  — inside caps (55 / 9,000 / 1,200), and entirely
  stage 0: the construction algebra is uncharged
  and stages 2–3 never ran. One append-only spend
  file, `results/p1083_spend.jsonl`, in this
  phase's own directory (path verified at
  registration); the QS scratch was never created,
  as no QS-route work was charged. The guard was
  consulted inside every slice loop via
  `charge1083` (entry 2132: charges before every
  slice pass at 1 audit / 50 screens, the smallest
  registered read unit of the sweep).

## Files

- `results/p1083_stage0.json` — the entry
  controls (all pass, diff 0.0) with the three
  reproduced schedule summaries and the T35.9
  attributions.
- `results/p1083_construction.json` — the batch
  identification, the JBB anatomy, the full
  twelve-record placement search with per-candidate
  constraints, dirty sets and envelope totals, and
  the D3-algebra disposition.
- `results/p1083_verdict.json` — D3, the search
  summary, spend vs caps.
- `results/p1083_spend.jsonl` — the spend file.
- `results/p1083_stage0.log`,
  `results/p1083_stage1.log` — the run logs.
- `work/p1083_registration.md`,
  `work/p1083_lib.py`, `work/p1083_td.py`,
  `work/p1083_stage0.py`, `work/p1083_stage1.py`,
  `work/p1083_stage2.py` (written, unrun),
  `work/p1083_stage3.py` (written, unrun),
  `work/p1083_verdict.py`.

*Standing reminder: this is a pose-form,
centre-fixed-frame, legality-only kill-test on
Tier D, on a member whose continuum defence stands
refused. It closes the by-construction β″ redesign
in 1068's genus at this address — the segment
family as constrained by the pose form admits no
placement whose QS re-verification fits the
envelope, and the term it was priced to vanish
already reads zero at the address — and it prices
the fattening as the successor. It defends
nothing, banks no new member or path, and engages
no gate.*
