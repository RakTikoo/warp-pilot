# Phase 1205 memo — THE SPLIT-ANCHOR
# KILL-TEST (CONTINUUM LINE)

Charge: ledger entry 2348. Registration:
`p1205_registration.md` (no amendments).
Object throughout: valley V2 =
24.2178685899, pair centres L15 =
24.2171185899 / L16 = 24.2186185899, betas
{1.0, 0.1363}, floor F = 1e-08. All
deciding reads exact replays or mp
(that_mp987 lineage, dps 50) through
p1205_lib; entry controls all reproduced
at diff 0.0. Phase 1203's files were not
touched.

## Verdict: K2 FAIL

The split signal does not survive the
kill-test. All three arms land negative,
each at deciding strength:

- **The delta bracket closes around
  0.000375, and 0.000375 is not enough.**
  At full deciding cells, moving delta in
  either direction from 0.000375 makes
  sub-row 2 worse: delta 0.0003 reads
  sub-row slacks -124.71 / -128.26
  (sub-row 2 at 0.75x of the background —
  worse than not splitting), delta 0.00045
  reads -78.33 / -287.46 (0.34x). Sub-row 1
  improves >= 3x at every delta; sub-row 2
  never reaches the 2x line (best 1.48x,
  at 0.000375 itself). No cell
  floor-certifies at any delta (0/16
  across the two bracket variants; 0/8
  banked for SPLIT-375 at 1204). At delta 0.0003 the centres
  additionally fail the held test on the
  D leg: min_margin stays positive
  (+0.134) but D3n collapses to 0.00086 —
  the sub-anchors are too close for their
  D spikes to merge into the broad feature
  0.000375 produces, the mirror image of
  1204's SPLIT-1875 failure at the other
  side.
- **The sub-row-2 m failure is a band
  failure, not an anchor disease.** The
  located scan (SAMPLED, 13 interior radii
  + the 2 sub-anchor radii at theta =
  pi/2, both betas — a located-point scan,
  not a certified interval read) finds
  the pointwise m margin negative in four
  distinct pockets along the sub-row
  (-7.17 at 24.2181071, -3.39 at
  24.2184286, -9.69 at 24.2188571, -0.150
  at 24.2189643), while AT the sub-anchor
  radii themselves the margin is positive
  (+0.751 at 24.2182435899, +0.048 at
  24.2189935899) and at L16 it is +1.41.
  The located minimum (-9.694510813495059
  at r = 24.218857142857143, beta = 1.0)
  sits 1.36e-4 from the right sub-anchor,
  but registration 4.2's recovery
  condition fails — there is no recovery
  to >= 0 at distance >= 0.00075 on the
  left side, because the whole inter-
  anchor band oscillates through zero.
  The disease lives BETWEEN the anchors,
  in the same inter-anchor profile the
  CTRL scan mapped at entry 2298; it is
  not localised to a named address, so no
  local repair is priced.
- **The re-posed centre-solve re-finds
  the opposition on the split
  background.** Decoupling re-verified at
  diff 0.0 (both directions); seed
  controls exact (s = 0.0901443665151126 /
  0.08843744424414678, q =
  -77.72658792391586 / -65.43608530323152).
  The soft form (Powell, t = min(s, q),
  24 evals per centre) finds exactly 2
  feasible (s >= F) evals per centre, and
  the best feasible point at BOTH centres
  is the seed itself. The trade direction
  exists — q rises to -36.99 (L15) /
  -22.47 (L16) — but only at centre slack
  s = -2.16 / -2.99 (binder: min_margin
  at beta = 0.1363): the centre's entire
  split-bought health (s ~ 0.09) is spent
  long before q moves materially, and
  even at total centre loss q remains
  37 / 22 below zero. The hard form did
  not run, under registration section 5's
  registered gate (no feasible point with
  q > q(seed) — the trade does not exist
  inside the constraint). Stage 1b did
  not run (no q >= 0).

K1 is not met (no floor-certified cell;
no centre-held q >= 0). Neither K1p limb
is met, and between-bars is not taken:
limb (a) fails on sub-row 2 at every
delta with the centres-held condition
additionally failing at delta 0.0003;
limb (b) fails its registered recovery
condition outright. The entry 2348 K2
letter names this outcome. Spend
{0 audits / 0 screens / 2,448 refined}
against caps {20 / 40,000 / 12,000};
stage-0 {0 / 0 / 344} against sub-cap
{6 / 20,000 / 8,000} — inside every axis;
no guard softened; no pickle; no
uncharged evaluations (no f64 evaluations
of a charged kind were run at all).
Incident I-1205-1 (section 6).

## Entry controls (both PASS, diff 0.0,
## 10 refined)

EC-A: SPLIT-375 centre reads on a
fresh-tag builder reproduce 1204's banked
values at L15/L16/V2, both betas
(min_margin +1.3733633742044888 /
+1.378302298581968, D3n 0.090144366782753 /
0.08843754290597772 at beta = 1.0). The
construction is multiset-equal to the
split write list banked in
p1204_stage1.json. EC-B: BG-PAIR centre
reads reproduce 1204 Arm P's P0 control
(min_margin -2.3569978245667524, D3n
0.08208129823526449 at L15, beta = 1.0);
BG-PAIR multiset-verified (160 writes).

## Arm B — the bracket (304 refined)

| delta | centres mm | centres D3n | sr1 slack | sr2 slack | sr1 x | sr2 x | held |
|---|---|---|---|---|---|---|---|
| BG-PAIR | -2.357 | 0.082 | -386.20 | -96.52 | 1.00 | 1.00 | — |
| 0.0003 | +0.134 | 0.00086 | -124.71 | -128.26 | 3.10 | 0.75 | NO (D) |
| 0.000375 | +1.373/+1.378 | 0.090/0.088 | -77.73 | -65.44 | 4.97 | 1.48 | yes |
| 0.00045 | +1.714/+1.720 | 0.140/0.138 | -78.33 | -287.46 | 4.93 | 0.34 | yes |
| 0.0005625 | +1.739/+1.745 | 0.145/0.142 | (reduced only, 1204) | | | | yes |

(Slacks are the reduced-cell binding
slacks of registration 4.1; the 0.000375
and 0.0005625 rows are 1204's banked
reads, not re-read.) The delta anatomy is
asymmetric: sub-row 1 is indifferent
between 0.000375 and 0.00045 (-77.7 /
-78.3) and degrades gently at 0.0003;
sub-row 2 has a sharp optimum at 0.000375
and degrades steeply on both sides, on
the sampled-m leg at both bracket points
(sampled_m -4.62 at 0.0003, -8.52 at
0.00045, vs -1.68 at 0.000375). SPLIT-5625's
full-cell completion was NOT run: the
registered condition (0.00045 beats
0.000375 on both sub-rows) failed on
sub-row 2 by a factor of 4.4, so the
bracket moves away from 0.0005625, not
toward it (disposition in
p1205_bracket.json, recorded before the
question of spend arose).

## Arm M — the scan (30 refined)

Full table in p1205_mscan.json. The
pattern along theta = pi/2 in
[24.218, 24.2195] is oscillatory with
wavelength ~ the sub-anchor spacing:
positive at the sub-anchors and at L16,
negative in the gaps — deepest in the
gap right of L16 (-9.69 at 24.2188571),
with a further pocket at the sub-row's
left edge (-7.17 at 24.2181071, inside
L15's split reach). Note the scan's
located minimum (-9.69) is deeper than
the certificate's sampled_m for the
sub-row (-1.677): the two reads sample
different point sets (the scan is denser
in radius along the centre ray), and
both are recorded at their own strength —
the scan is a SAMPLED located-point read,
not a certified interval bound. What the
scan decides is the SHAPE of the failure:
band, not address. A write placed at the
minimiser would face the same disease at
the neighbouring pockets; the repair, if
any, is a band-level construction
(section 7).

## Arm J — the re-posed solve (2,104
## refined of the 2,600 arm budget)

Setup: decoupling verified both
directions at diff 0.0 (L15's group
varied over 1196's S2 test jets, L16's
reduced cells bit-identical, and mirror);
seed controls exact. Soft-form
trajectories (24 evals per centre, every
eval's (s, q, binder) in p1205_solve.json):

- L15: feasible evals 2/24; best feasible
  q = -77.72658792391586 (the seed).
  Best-t eval: t = -36.99 at s = -2.159,
  q = -36.991 (binder min_margin,
  beta = 0.1363).
- L16: feasible evals 2/24; best feasible
  q = -65.43608530323152 (the seed).
  Best-t eval: t = -22.47 at s = -2.988,
  q = -22.468 (binder min_margin,
  beta = 0.1363).

Anatomy in one line: **the centre/cell
opposition is not a property of the
unsplit background — it re-forms on the
split background at the first step of
the trade: the split buys centre health
(s ~ 0.09) and a 5x-better cell slack,
but the exchange rate between them is
unchanged in kind, and the cell slack's
distance to zero (65-78) is two orders
beyond what the centre's health can pay
for at any point of the searched space.**
Combined with 1197 (soft form, unsplit),
1204 J3 (hard form, unsplit) and this
arm (soft form, split; hard form gated
off by its own registered condition), the
centre/cell opposition on this carrier
family is now decided on both backgrounds
in the soft form and on the unsplit
background in the hard form. The
searched space here is the Powell
trajectories named in registration
section 5 — a solver-strength statement,
not a global infeasibility proof, and
this memo does not call it one.

## 6. Incidents

- **I-1205-1:** inherited p752
  RuntimeWarning (invalid value in log)
  in the driver logs; no deciding read
  affected (standing, as at 1196-1204).
- No other incidents. No amendments; no
  cap approached (max axis 20% of phase
  refined cap; Arm J used 2,104 of its
  2,600 budget); no guard softened; the
  hard form's non-run and stage 1b's
  non-run are registered-gate outcomes,
  recorded in p1205_solve.json, not
  incidents.

## 7. What remains (priced, not run)

The split direction closes at kill-test
depth: the bracket is the anatomy
(delta optimum 0.000375, sub-row 2
capped at 1.48x), the m failure is a
band property, and the constrained solve
re-finds the opposition on the split
background. What remains on the anchor
line, logical and wild:

Logical:
- **994-form valley realisation** (a
  smooth on-equation field realising the
  geometry, replacing placed carriers at
  the valley): ~20k screens + row reads
  per valley (1197/1199 pricing, carried).
  This is now the line's lead logical
  route: every placed-carrier form at V2
  (M2, HDN, split, softened, counter-jet)
  has been decided, and the band-shaped
  m disease of Arm M is a statement about
  placed carriers' inter-anchor profile —
  a realised field has no anchors.
- **Attribution on the split
  background:** Arm B's group-removal
  read re-run on BG-SPLIT(0.000375) (who
  pays B = 77.8 on sub-row 1 now?):
  ~0.7k refined at 1196's measured form.
- **BRED3-HDN-4's guard (recount +
  acceptance) remains UNREAD** — carried
  open item since 1186, stated again
  here. Any redesigned builder owes it
  before candidacy.

Wild:
- **Angular D support** (registered
  unrun since entry 2323): a carrier
  whose D support lives in the angular
  directions; scoping ~0.5k refined.
- **Council G3 via the realisation
  route** (smooth auxiliary scalar as
  global D support, posed through
  994/1040 sourceability): ~2-5k screens
  + reads (entry 2334 scoping). Pairs
  naturally with the 994-form
  realisation above.
- **Split pairs at the resident anchors
  generally** (the lattice anchors beyond
  V2): the kill-test's bracket is the
  scoping AGAINST it at V2's pair — the
  sub-row-2 cap (1.48x) and the band
  disease would need a reason to differ
  at other anchors before this is priced.

BREP stands; BRED3-HDN-4 stands as the
record object it was; the SPLIT-375
builder remains a scoping-strength
positive (the best centre/bound profile
on this line), NOT a successor candidate
(its guard is unread and its sub-row
diseases stand at -77.7 / -65.4, now
kill-tested from three sides).

## 8. Records

`p1205_registration.md`,
`p1205_entry_controls.json`,
`p1205_bracket.json` (variant
constructions, full-cell reads, K1p
adjudication, P3 disposition),
`p1205_mscan.json` (scan table,
localisation adjudication),
`p1205_stage0.json` (gate dispositions,
filed before stage-1 spend),
`p1205_solve.json` (decoupling checks,
seed controls, soft trajectories, hard-
gate record, stage-1b disposition),
`p1205_writes_SOLVE.json` (best feasible
groups = the zero groups of the seed,
flagged unimproved), `p1205_verdict.json`,
`p1205_memo.md`, `p1205_spend.jsonl` —
all in `phase1205/results/`; drivers in
`phase1205/work/`. Final spend
{0 / 0 / 2,448} of caps {20 / 40,000 /
12,000}. The coordinator does not append
to the ledger; the verdict enters through
the parent.
