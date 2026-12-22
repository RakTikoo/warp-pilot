# Phase 1218 — Memo (CONTINUUM LINE): THE VALLEY FLOOR MAP COMPLETED, AND THE SPLIT-BACKGROUND ATTRIBUTION

**Verdict: K1p POSITIVE** (met on both registered limbs
independently). All deciding reads on the corrected read
(transplant-background assembly, adopted entry 2365; additivity
caveat on its face). No bar was amended after any number was seen.

## Entry controls — ALL PASS, diff 0.0

- EC-994A: DEV and every EOM component reproduce at diff 0.0 at all
  three banked 994 knots through stage 2's own Hermite-jet path.
- EC-B1: B1's z at 24.218 re-reads at DEV 0.001427169208119374,
  maxE 5.379586734063626e-05, diff 0.0.
- EC-FLOOR: 1216's achieved floor point at 24.21875 (sweep-mu100)
  reproduces at diff 0.0 (DEV 0.15517104505143195,
  maxE 4.1867952843661145e-06).
- EC-SPLIT: SPLIT-375 centre reads reproduce 1205's banked EC-A
  values at diff 0.0 at L15/L16/V2, both betas; the construction is
  multiset-equal to the banked 1204 split list (168 writes).
Record: `p1218_entry_controls.json`. EC spend {0 / 73 / 6}.

## Arm F — the two unread floors, both ACHIEVED

Method per knot: the 1214 Arm T / 1216 genus (mu = 1 frozen-J
continuation from the knot's banked v5 z, then the 1214 mu-grid
sweep), seeded from the corrected-read baseline. Both baselines
reproduce 1213's restated corrected reads exactly (24.2165:
DEV 0.005393266216119353, maxE 0.2486250248233905; 24.2195:
DEV 0.005012625885602031, maxE 0.3057453222594676). Both
continuations converged inside their envelopes (segments 5 and 4;
no segment cap reached, no extension needed, no K1 event on any
read). Per-point records: `p1218_knot_24.2165.json` (14 points),
`p1218_knot_24.2195.json` (13 points).

**24.2165 — floor read, ACHIEVED strength.**
F(1.0e-03) = 0.001869121734941976 (62.30× the DEV bar 3.0e-05), at
the sweep-mu100 point (maxE 6.921406305974485e-09). Secondary
log-log interpolation: 0.0027697336265037377 (bracket
sweep-mu0.333333 / cont2). Asymptote: a DEV plateau at ~1.87e-03 —
across the whole search DEV spans only 0.001830535400536819
(at maxE = 1.0) to the floor value, while maxE spans five-plus
orders of magnitude. The clauses do not trade at this knot.

**24.2195 — floor read, ACHIEVED strength.**
F(1.0e-03) = 0.002569702320126431 (85.66× bar), at sweep-mu100
(maxE 2.3444309390399316e-08). Secondary interpolation:
0.0025827811528207735 (bracket sweep-mu0.333333 / cont3).
Asymptote: DEV plateau ~2.57e-03 (search span
0.0025336958094406407 – 0.002569702320126431). No trading either.

**The valley floor map is now complete** (all five knots, corrected
read, achieved strength unless noted):

| knot | F(1e-3) | × DEV bar | source |
|---|---|---|---|
| 24.2165 | 0.001869121734941976 | 62.30 | 1218 |
| 24.21725 | untraced — plateau ~0.176, maxE ≥ 0.169 | — | 1216 |
| 24.218 | 0.0014253969341617293 | 47.51 | 1214 |
| 24.21875 | 0.15517104505143195 | 5,172 | 1216 |
| 24.2195 | 0.002569702320126431 | 85.66 | 1218 |

Anatomy: the two edge knots sit in the CENTRE knot's class (within
1.31× / 1.80× of 24.218's floor), not the spike knots' class. The
valley floor is low at the centre and at both edges; the DEV wall
is concentrated at the two spike knots flanking the centre —
24.21725 (untraceable, plateau ~0.176, two orders above the centre
class) and 24.21875 (5,172×). 1216's open observation is decided:
the unread knots' low v5 baselines did mean low floors. The
full-valley premise stays decided negative (1216), but the map now
shows its shape precisely: three low knots, two spike walls.

## Arm A — split-background attribution (1,168 refined)

Group-removal attribution in the 1196 genus over the 8 deciding
cells, on SPLIT-375 (168 writes; 7 groups in the span: the two
resident groups at L15/L16, the HDN-4 group at V2, and the four
split sub-anchor groups). The fresh split base read reproduces
1204 stage-1's banked cell values at diff 0.0 on all 8 cells, all
four leg fields — the table below rests on verified base reads.
Record: `p1218_attribution.json` (per-group cells, both binding
tables, falls, runner-ups).

Binding B (max over the sub-row's cells), split vs unsplit (1196):

| sub-row | leg | split base | unsplit base | split argmax payer (fall) | unsplit payer (fall) |
|---|---|---|---|---|---|
| 24.2165 | m | 37.74 | 34.93 | none (all falls ≤ 1.06) | B-G2 resident L15 (2.654×) |
| 24.2165 | D | 77.83 | 154.23 | A-RES-L15 (4.842×) | B-G2 resident L15 (9.969×) |
| 24.218 | m | 42.92 | 94.71 | none (all falls ≤ 1.0) | B-G4 resident L16 (7.195×) |
| 24.218 | D | 65.48 | 23.66 | A-RES-L16 (4.076×) | B-G4 resident L16 (1.529×) |

Runner-ups on the split D legs: A-SPLIT-L15p 1.298× (sub-row
24.2165) and 1.731× (sub-row 24.218). No removal floor-certifies
any cell; no group pays ≥ 10× anywhere on the split background.

The measured differences from the unsplit payer structure:

1. **Payer identity on the D legs is unchanged in kind.** The
   resident groups at the pair centres pay both sub-rows' D bounds
   on both backgrounds. The split sub-anchor groups — the groups
   the split added — pay nothing material anywhere (largest fall
   1.731×): splitting created no new payers.
2. **The resident D falls move in opposite directions**: L15's
   shrinks 9.969× → 4.842×; L16's grows 1.529× → 4.076×.
3. **On the m legs the payer structure dissolves.** Unsplit, the
   residents pay 2.654× / 7.195×; split, no single group pays
   either sub-row's m bound (all falls ≤ 1.06, several < 1.0 —
   e.g. removing A-SPLIT-L16p RAISES sub-row 24.2165's B_m ~1.93×,
   so that group is a net B_m reducer). The m bound on the split
   background is ensemble-priced, not group-priced.
4. **The base B profile reshuffles between sub-rows**: the split
   halves sub-row 24.2165's D bound (154.23 → 77.83) and sub-row
   24.218's m bound (94.71 → 42.92), but nearly triples sub-row
   24.218's D bound (23.66 → 65.48); that sub-row's refusal mode on
   the split background is sampled-m (slack −65.43,
   sampled_m −1.677 — the band failure 1205 localised), not
   B-bound.

This closes the attribution read carried on every continuum memo
since 1204: on both backgrounds the variation bound at the
deciding cells is priced by the resident anchor groups, and the
split — which moved the base profile substantially — did not move
the payer identity at all.

## Verdict basis

- K1 PASS — not met. No knot reached the joint corner on any
  corrected read (the K1 check ran on every Arm F read; the
  closest floor stands 62.30× over the DEV bar).
- K1p POSITIVE — met on BOTH limbs independently: (Arm F) both
  floors read at achieved strength with asymptotes named, the
  valley map complete; (Arm A) the split payer structure named
  with measured differences from the unsplit one.
- K2 FAIL — not applicable; both arms produced their reads.

## What remains (per the registration's K2 clause, carried)

- Angular D support (~0.5k refined scoping, carried).
- Council G3 via the supply genus (~2–5k screens, carried).
- NOT priced as viable: a full-valley strong tier. The completed
  map removes its premise at the spike knots (plateau ~0.155–0.176
  there, and 24.21725's frontier does not reach EOM-at-bar in this
  genus); at the three low knots the floors are plateau-bound in
  the same no-trade shape as 24.218, where 1213 already measured
  the basin wall.
- BRED3-HDN-4's recount/acceptance guard remains UNREAD (carried
  open item since 1186) — not part of this charge.

## Accounting

Spend {0 audits / 5,388 screens / 1,174 refined} against caps
{20 / 40,000 / 8,000} — inside every axis. Stage 0 closed at
{0 / 499 / 6} against the sub-cap {6 / 15,000 / 4,000} (entry
controls + first knot's baseline + sweep start, closed at
24.2165 cont2 on the banked record). Per arm: EC {0 / 73 / 6};
Arm F 5,315 screens (24.2165: 2,738 of its 8,000 envelope;
24.2195: 2,577); Arm A 1,168 refined (base 146 + 7 groups × 146).
No cap guard was softened; no projection refusal occurred. JSON
only; no pickle anywhere.

## Incidents

- I-1218-1: inherited p752 RuntimeWarning (standing; appeared in
  every driver run; no deciding read affected).
- I-1218-2: the first Arm A run crashed in the base-consistency
  block (KeyError 'legs' — 1204 stage-1 cell records are flat,
  not nested) AFTER the split base read was banked and charged
  (146 refined). The driver was fixed (flat keys) and made
  resume-from-bank; the re-run reused the banked base read with
  no second charge (the spend file shows armA-base exactly once).
  No deciding read affected.
