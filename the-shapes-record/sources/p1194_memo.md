# Phase 1194 memo — THE COUNTER-JET m-CARRIER +
# THE CENTRE-EXACT PLATEAU READ

Charge: ledger entry 2325. Registration:
`p1194_registration.md` (no amendments).
Object throughout: valley V[2] =
24.2178685899, pair centres L[15] =
24.2171185899 / L[16] = 24.2186185899, betas
{1.0, 0.1363}, floor F = 1e-08, design target
5e-08. All deciding reads exact replays or mp
(that_mp987, dps 50); entry controls all
reproduced at diff 0.0.

## Verdict: K2 FAIL

Both arms fail on their registered terms, and
both failures are exact, not marginal:

- **Arm C fails — the cancellation is exact
  and still loses.** The counter-jet cancels
  the M2 pair's total centre jet to 1.4e-14
  (identity check vs RSPLIT-M: ≤ 5.9e-16), and
  the pair centres' m damage is cancelled
  with it (−2.3563 → +0.6e-05…+3.6e-05, both
  betas). But the M2 centre jet was carrying
  the centres' entire D lift: D3n there falls
  0.082 → 2.2e-09/3.5e-10, the resident
  inter-anchor dust. And inside the deciding
  cells, where the two profiles do not cancel
  (counter width 0.0002 vs M2 width 0.0015),
  the residual field's sampled m is −36.31 /
  −15.67 — worse than the uncorrected pair's
  +0.379 / +2.77. D-interference fires at
  both pair centres, both betas.
- **Arm P fails on the reads — the gate
  passes and nothing moves.** The
  centre-exact re-solve cures 1193's gate
  failure completely: centre-value error
  0.000000 in every channel, gate passed in
  full. The deciding reads then show the
  cells do not notice the swap: max B at both
  sub-rows is bit-identical to the spike's
  (fall 1.000× on both legs), sampled_D is
  bit-identical, and the composite's own
  interior sampled m is −25.79 where the
  spike's was +1.83/+4.98. B at these cells
  is priced by spikes other than the swapped
  valley group.

K1 fails (no floor-certified inside-support
cell; no both-legs-clean cell with B below
the floor). K1p fails both limbs. The
registered between-bars case does not apply:
Arm C's centres fail a leg outright (D) and
its cells refuse sampled-m rather than in
the registered weaker forms; Arm P's B fall
is 1.0× on every leg and sub-row — no
partial fall — and its gate pass is an
adjudication record, not a signal (the K1p
plateau limb is decided by the reads, 1193
precedent). Stage 1 was not opened. Spend
{0 audits / 9,098 screens / 543 refined}
against caps {20 / 40,000 / 8,000}; stage-0
{0 / 9,098 / 543} against sub-cap
{6 / 20,000 / 5,000} — inside every axis; no
guard softened; no amendment filed; no
uncharged evaluations of any charged kind
were run (the entry-2322 rule was kept:
every f64 write-evaluation of this phase is
in the spend file — Arm C construction
1,360, Arm P solve + gate 7,738; all other
interactive work was JSON/file bookkeeping,
which evaluates nothing). One incident
(I-1194-1, inherited warning only).

## Entry controls (all PASS, diff 0.0, 169 refined)

EC-1: 1189's six registered tier-2 deciding
cells re-run on BRED3-HDN-4 — the sub-row-1
max-B_D cell (B_D 4103.321078486705 at
β=1.0), the sub-row-3 min-slack cell
(slack_min −89.72481700603416), the
sub-row-4 min-sampled_D cell
(9.638790987445573e-15 at β=1.0) and their
β=0.1363 counterparts; every leg field and
the certified flag identical. EC-2: the
tier-1 cells attaining HDN-4's row minima
re-run — sampled_m minima
+1.4006411733609107e-06 (β=1.0) /
+4.222652757885819e-06 (β=0.1363) reproduced
at their attaining cells, every field
identical. EC-3: RSPLIT-PAIR's pair-centre
point reads re-read from the banked write
list — min_margin −2.3562906989750485 /
−2.3562789031668876 (β=1.0),
−2.3562906968258033 / −2.35627890371495
(β=0.1363), D3n 0.08200162097554176 /
0.0819809272715787 / 0.08200161952441139 /
0.08198092658912007, all diff 0.0.

## Arm C — the counter-jet cancels the jet;
## the jet was the lift (1,360 screens,
## 192 refined)

**Construction.** The M2 pair's total jet at
each pair centre, measured in f64 per
channel, is a PURE CURVATURE JET: (v, d1) ≈ 0
in every channel (the writes' j0/j1 are
1e-05-scale), d2 = −83.8885 (da), −51.1159
(dm), −0.0008 (dS), +50.6608 (sigma),
identical at both centres. The counter-jet
groups (width 0.0002, one write per channel
per centre) solve against it exactly:
counter j2 = +169.299 (da), +103.160 (dm),
+0.001 (dS), −102.242 (sigma). Verification:
the (M2 pair + counter groups) residual jet
at both centres is ≤ 1.42e-14 per component.
Profile suprema on the counter supports:
counter sup|d2| 2117.1 (da) vs the M2's
717.2 — the counter spike is ~3× sharper in
curvature supremum, the price of matching an
0.0015-wide jet at 0.0002 width.

**The identity check (the construction is
exact).** CJET-FULL (= RSPLIT-PAIR + counter
groups) at the pair centres reproduces
1193's banked RSPLIT-M centre reads to
≤ 5.9e-16 in min_margin and ≤ 4.9e-20 in
D3n, all four reads: where the counter
groups are added on top of the HDN coverage,
the M2 pair's contribution vanishes from the
centre reads exactly, as the solve imposed.

**The pair centres: m cancelled, D dead.**
CJET-PAIR at ±0.00075: min_margin
+1.4966533858081808e-05 / +5.895276975173552e-06
(β=1.0), +1.828057472075704e-05 /
+3.562901799191187e-05 (β=0.1363) — the
−2.3563 damage is gone, at both centres,
both betas. But D3n reads 2.245258933984401e-09
/ 3.5438368733607613e-10 (β=1.0),
3.5945261013208453e-09 / 6.736949728919589e-10
(β=0.1363) — all below F. With the added jet
at the centre exactly zero, both legs read
the BREP RESIDENT field at the anchor radii:
its margin there is barely positive
(+1e-05-scale) and its D is the inter-anchor
dust of 1179/1187. **There is nothing
underneath the M2 jet at its own centres:
the jet was simultaneously the m damage and
the entire D lift, and an exact cancellation
restores dust on both legs.** (CJET-M, the
counter alone, reads +1.3191 / D 0.0821 at
its centres — the negated jet by itself is a
healthy carrier there; it is the SUM that
has nothing to stand on.) D-interference
fires at both centres at both betas by
1191's rule (pair_D < 0.1 × m2_D).

**The deciding cells: the profiles do not
cancel off-centre.** All 8 cells refuse
sampled-m: sampled_m −36.30985840553408
(sub-row [24.2165, 24.218]) and
−15.668717916871783 (sub-row [24.218,
24.2195]) at β=1.0, materially identical at
β=0.1363 — against RSPLIT-PAIR's +0.379 /
+2.77 and even 1191's uncorrected −17.91.
Sampled_D is unchanged (0.0072 / 0.357, as
RSPLIT-PAIR). B_m 731.9 / 281.4, B_D 607.6 /
135.3 (RSPLIT-PAIR: 409.6/663.0, 62.4/448.3 —
no uniform direction). The cancellation is
a centre-point identity; at every other
radius in the cells the narrow counter
profile and the broad M2 profile sum to a
residual whose m signature is worse than
either carrier's own. A jet-matched
counter-write at a different width is a
different point on the same trade (at
w_c → 0.0015 it tends to negating the M2
write everywhere — lift and all; at 0.0002
the interior residual dominates); the width
dial does not separate the centre identity
from the interior residual, because both are
the same profile mismatch.

Anatomy in one line: **at the pair centres
the M2 jet is both the disease and the
cure — cancel it exactly and the centres
revert to resident dust on both legs, while
off-centre the mismatched profiles leave a
residual worse than the disease.**

## Arm P — centre-exact, gate-clean, and the
## cells do not notice (7,738 screens,
## 182 refined)

**The re-solve.** Equality-constrained least
squares (KKT), same basis, envelope target
and row scaling as 1191 attempt 2, with each
channel's centre value imposed as a hard
constraint. Constraint residuals ≤ 4.2e-21
(the constraint is met to f64 exactness).
Fit residuals against the envelope target:
rel resid v 0.010–0.026, d1 0.037–0.038, d2
0.38–0.53 (attempt 2's unconstrained fit is
not banked in comparable form; the gate
below is the adjudication, not the fit).

**The gate (1193 §5 verbatim) PASSES IN
FULL.** Per channel (da/dm/dS/sigma):
sup|d2| ratios 0.2010 / 0.2006 / 0.2381 /
0.2007 (bar ≤ 0.50); sup|d1| ratios 0.5502 /
0.5486 / 0.6694 / 0.5499 (bar ≤ 1.00);
centre-value errors 0.000000 in all four
channels (bar ≤ 0.05 — the limb 1193 failed
at 0.0550); centre d1 errors 0.0033 / 0.0032
/ 0.0043 / 0.0033 (bar ≤ 0.10). The
centre-exact construction is a complete
repair of the 1193 gate failure: a plateau
composite that is flatter than the spike by
every registered measure AND centre-exact
exists and is banked (`p1194_writes_PLT2.json`).

**The deciding reads: B does not fall.**
All 8 cells refuse sampled-m. Max B over
cols and betas, per sub-row, against the
banked HDN-4 values: sub-row [24.2165,
24.218]: B_m 34.93498584258513 (banked
34.93498584258513), B_D 154.23237759421812
(banked 154.23208363914196) — fall_m 1.000×,
fall_D 0.999998×; sub-row [24.218, 24.2195]:
B_m 94.7067272746515 (banked
94.7063539569871), B_D 23.65689923818521
(banked 23.65471386315007) — fall 1.000× /
0.9999×. Sampled_D is bit-identical to the
banked row (7.779542309510025 /
1.1894879506544487 at β=1.0). The V[2]
group's own curvature contributes NOTHING
measurable to these cells' B: the bound is
priced by the other spikes inside the cells
(the neighbouring groups the swap does not
touch), exactly the "sharpest feature in
the cell" anatomy of 1189 — now shown to
exclude the valley's own group entirely at
these cells.

**The composite's interior is m-dirty.**
Sampled_m at all 8 cells: −25.789338554957308
(β=1.0), against the spike's +1.83 / +4.98.
Point reads at V[2] (θ=π/2, β=1.0): the
composite reads +15.56 at its centre (the
spike read +1.2e-04 there) but −21.24 /
−19.64 at offsets ±0.00015 and −3.88 / −7.10
at ∓0.0001, where the spike read +19.04 /
+19.33 and +15.22 / +15.48. Flattening the
group's derivative suprema does not flatten
its m signature: the composite's interior
jet distribution (its centre d2 sits 0.97
of scale away from the bump's centre jet in
da/dm/sigma — the value constraint was met
by spending the solve's freedom elsewhere)
breaks m at radii the spike held.

Anatomy in one line: **the plateau question
is closed from both sides — the composite
can be built centre-exact and gate-flat
(this phase), and it changes nothing at the
deciding cells, because their B is priced by
spikes the swap does not touch and their
sampled m is broken by the composite
itself.**

## The anchor-placement line — account updated

1179–1194: placement lifts D (1179); HDN-4
solves m inside the support (1186–1187);
B prices the spike's sharpness and does not
collapse, does not move under solving, and
its on-equation removal is m-hostile (1189);
the plateau cannot be built to a
pointwise gate in the bump family (1191);
the split's failure moved from reach to
strength (1193). This phase adds the two
endpoints of that arc: (i) the strength
deficit is a JET identity — the M2 centre
jet can be cancelled exactly, and doing so
proves the jet was carrying the centre D
lift as well as the m damage, over a
resident field that is dust on both legs at
the anchors; (ii) the plateau CAN be built
centre-exact and gate-flat, and its
deciding cells are bit-identical in B to
the spike's — the valley group's curvature
is not what prices these cells at all.
What prices them is the population of
spikes inside them, severally. BRED3-HDN-4's
guard (registered-set recount + acceptance
spot set) remains **UNREAD** — carried open
item since 1186, stated again here. BREP
stands; no successor candidate.

## What remains (priced)

Logical:
- **B-attribution read at the deciding
  cells.** Arm P shows the V[2] group
  contributes nothing to the cells' B; the
  binding feature is unidentified. Recompute
  the 8 deciding cells' B with each
  neighbouring group inside the cells
  flattened in turn (centre-exact plateau
  swaps at the V[1]/V[3] groups and the
  anchor-side groups the cells contain):
  ≈ 3–4 solves × 7.7k screens (outside a
  standard charge — a screens-heavy phase)
  or, cheaper, B recomputed with each group
  REMOVED in turn (no solves; 8 cells ×
  ~4 builders ≈ 0.7k refined). The removal
  form prices which spike's presence the
  bound is paying for; the flattening form
  is then charged only at the identified
  group.
- **Both-legs centre-constrained
  counter-carrier.** Arm C cancels the jet
  and loses both legs' centre content; the
  centre reads are functions of the total
  centre jet, and the jet space at a centre
  is 12-dimensional (4 channels × 3). A
  counter-carrier solved against BOTH centre
  conditions (min_margin ≥ F and D3n ≥ F at
  the two centres, both betas) — rather than
  against jet cancellation — is a small
  mp-in-the-loop solve: Arm C's read set
  (≈ 0.19k refined) plus iteration reads
  (≈ 1–2k refined at dps 50 for a few dozen
  point reads), screens negligible. The
  deciding question is whether ANY centre
  jet at the anchors holds both legs over
  the resident field; if none does, the
  pair-centre address itself is closed and
  the D lift must be carried from off-centre
  (the angular route below).

Wild (registered at entry 2323's K2 terms,
unrun, carried):
- **Paired-anchor broadening** — two anchors
  at sub-width separation whose D spikes
  merge into one broader feature; one
  kill-test at one valley prices it (read
  set as Arm S, ≈ 0.19k refined).
- **Angular D support** — a carrier whose D
  support lives in the angular directions
  (off-plane D3n already reads 0.2476
  healthy at the pinned radii, 1175) rather
  than a radial spike. Arm C strengthens
  this route's premise: at the anchor radii
  the RADIAL jet has nothing underneath it.
- **994-form valley realisation** — Arm O's
  stage 1 from 1189: ≈ 20k screens + row
  reads per valley, β-supply feasibility
  open.

## Incidents

- **I-1194-1:** inherited p752
  RuntimeWarning in the EC/Arm C/Arm P
  driver logs (987 lineage); no deciding
  read affected.
- No other incidents. No amendments; no cap
  approached; no guard softened; no
  uncharged evaluations (see the verdict
  section's accounting note). One
  construction note, not an incident: the
  phase lib's centre-exact solve was patched
  before any Arm P spend to return its
  composite evaluations (the gate reuses
  them, registration §5); the patch
  evaluated nothing.

## Records

`p1194_registration.md` (no amendments),
`p1194_entry_controls.json`,
`p1194_armC.json` (construction record:
target jets, counter jets, verification
residuals, profile suprema; per-builder
point tables, identity check, pair deciding
cells, D-interference adjudication),
`p1194_armP.json` (re-solve fit record,
flatness adjudication, deciding cells and
point reads), `p1194_stage0.json`,
`p1194_verdict.json`,
`p1194_writes_CJET.json`,
`p1194_writes_PLT2.json`,
`p1194_spend.jsonl` — all in
`phase1194/results/`; drivers in
`phase1194/work/`. Final spend
{0 / 9,098 / 543} of phase caps
{20 / 40,000 / 8,000}; stage 1 unspent.
The coordinator does not append to the
ledger; the verdict enters through the
parent.
