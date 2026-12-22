# Phase 1204 memo — THE HARD-CONSTRAINED J2
# FORM (ARM J3) + PAIRED-ANCHOR BROADENING
# SCOPING (ARM P)

Charge: ledger entry 2346. Registration:
`p1204_registration.md` (no amendments; one
certificate sentence corrected on this
memo's face, I-1204-3). Object throughout:
valley V2 = 24.2178685899, pair centres
L15 = 24.2171185899 / L16 = 24.2186185899,
betas {1.0, 0.1363}, floor F = 1e-08. All
deciding reads exact replays or mp
(that_mp987 lineage, dps 50) through
p1204_lib; entry controls all reproduced
at diff 0.0. Phase 1203's files were not
touched.

## Verdict: K1p POSITIVE (both limbs)

- **Arm J3 closes the constrained question
  1197 left open — against the K1 target.**
  Run in the hard form (s >= F imposed,
  q maximized, penalty-free rejection), the
  centre-held feasible set is a thin shell
  around the S2 seed in which the cell
  slack is effectively frozen: the explored
  feasible maximum is q = -159.713 (L15) /
  -454.352 (L16), against q(S2) = -159.855 /
  -454.758 and the K1 line q >= 0. The
  trade 1197 mapped exists only OUTSIDE
  the constraint: along the segment
  S2 -> (1197's Powell endpoint), s falls
  affinely (slopes -8.74 / -2.53 per unit
  lambda, the endpoints' own s values) and
  crosses F before lambda = 0.05 at both
  centres, so the centre-projected
  neighbour P_c IS S2 at scan resolution.
  The binding constraint is named, and it
  is the same at every feasible point
  examined — S2, all 24 feasible probes,
  all feasible Powell iterates, both
  centres: **the centre D leg, D3n at
  beta = 1.0** (s = 1.21e-08 / 1.89e-08,
  D-bound, while min_margin stands at
  2.3e-04 / 2.5e-04). Infeasibility of a
  centre-held jet with non-negative cell
  slack is certified at solver strength
  over the searched space named in
  registration §4.2 (as corrected,
  I-1204-3) — NOT a global proof over the
  jet space, and this memo does not call
  it one.
- **Arm P signals — the first construction
  on this line where the centres and the
  bound improve together.** Splitting each
  M2 anchor into two sub-anchors at
  +/- 0.000375 (jets x 0.5, width 0.0015)
  on the plain background (no variable
  group at all) reads, at both pair
  centres and both betas: min_margin
  +1.373 / +1.378 (the M2 pair's -2.357
  damage is gone) with D3n 0.0901 / 0.0884
  (the D lift retained, marginally above
  the pair's own 0.082) — centre reads
  BETTER than the 1196 solve's best point
  (+1.3193 / 0.0822) — while the reduced
  cells' binding B falls to 0.211x of the
  unsplit control (77.83 vs 368.30). The
  stage-1 full deciding-cell profile on
  the SPLIT-375 builder: sub-row
  [24.2165, 24.218] is B-bound only with
  both sampled legs positive (sampled_m
  +1.449, sampled_D +0.101; slack -77.73,
  a 5.0x improvement on the background's
  -386.20); sub-row [24.218, 24.2195]
  refuses sampled-m (sampled_m -1.677,
  slack -65.43). No cell floor-certifies,
  so the K1 P-limb is not met; the K1p
  P-limb (positive signal + priced
  kill-test, §5) is met outright.

K1 is not met on either limb. K1p is met
on both limbs independently. Spend
{0 audits / 0 screens / 1,898 refined}
against caps {20 / 40,000 / 12,000};
stage-0 {0 / 0 / 1,746} against sub-cap
{6 / 20,000 / 8,000} — inside every axis;
no guard softened; no pickle; no uncharged
evaluations (no f64 evaluations of a
charged kind were run at all). Incidents
I-1204-1..3 (§6).

## Entry controls (both PASS, diff 0.0, 150 refined)

EC-1: the 8 deciding cells on BRED3-HDN-4
reproduce DECIDING_BASE on every leg field
(binding maxima stand as charged: B_m
34.93498584258513 / B_D 154.23208363914196
at sub-row [24.2165, 24.218]; B_m
94.7063539569871 / B_D 23.65471386315007 at
sub-row [24.218, 24.2195]). EC-2: the
solved builder's centre reads reproduce
1196's verification values at both centres,
both betas (min_margin +1.3193348382437382
... +1.319313736790983; D3n 0.0822), and
s* = 0.08221487526426483 EXACTLY.

## Arm J3 — inside the constraint, the
## trade closes (1,260 refined)

Setup: cell decoupling re-verified at
diff 0.0; S2 seed controls reproduced at
diff 0.0 at both centres (s/q exactly the
banked values).

Segment scans (20 s-reads per centre +
bisection where applicable): at L15,
s(lambda) = -0.437, -0.874, -1.311, -1.748
at lambda = 0.05...0.20 — affine at the
endpoint's slope; at L16, -0.126, -0.253,
-0.379, -0.506. No feasible lambda >= 0.05
at either centre; lambda* = 0; P_c := S2_c;
the P-seeded Powell runs were skipped
under registration §4.1's registered
contingency (recorded, not an incident).

Coordinate probes (24 per centre, half-
steps of seed scale): 12 of 24 feasible at
each centre — the feasible directions are
the j0/j1 (value/slope) coordinates; every
j2 (curvature) half-step is infeasible.
Feasible probes' q spans only
[-159.997, -159.713] (L15) and
[-455.164, -454.352] (L16): inside the
constraint, q is pinned to the S2 level to
within 0.4 while s rides the D floor.

Powell (rejection form, from S2, maxfev
18 per centre): 3 feasible evals (L15) /
2 (L16), best q exactly the probe bests;
the remaining evals are rejections at
2 refined each — the form spends almost
nothing confirming that Powell's steps
out of the shell are infeasible.

Best feasible points (both verified on
re-read at diff 0.0): L15 probe coord 1
(da j1) sign -1: s = 1.2132903956132165e-08,
q = -159.7133771373268; L16 probe coord 1
sign +1: s = 1.8953244725393655e-08,
q = -454.35237041068086. Banked in
p1204_writes_J3.json with their status
flagged: improvements over S2 of +0.142 /
+0.406 — real, verified, and 0.09% of the
distance to q = 0.

Anatomy in one line: **the centre D floor
and the cell slack do not trade inside
the feasible set at all — the feasible set
is a shell of thickness < 0.05 of the
S2->endpoint segment in the trade
direction, foliated by j0/j1 directions
along which q is constant to three
decimals; the one-directional trade of
1197 is the view from outside the
constraint.** Combined with 1197: the
centre/cell opposition on BG-PAIR is now
decided in both objective forms. The
question re-opens only on a changed
background — which is what Arm P supplies.

## Arm P — broadening pays (336 refined
## stage 0; 152 stage 1)

P0 control (M2-1 on BG-PAIR) reproduces
the banked background centre reads:
min_margin -2.3569978245667524 /
-2.3569860654880435, D3n 0.0820813 /
0.0820606 (1196's S0 seed values).

| variant | centres mm | centres D3n | bind. B (red.) | worst red. slack |
|---|---|---|---|---|
| P0 M2-1 | -2.357 | 0.0821 | 368.30 | -386.20 |
| P1 SPLIT-375 | +1.373/+1.378 | 0.0901/0.0884 | 77.83 | -77.73 |
| P2 SPLIT-1875 | -8.643/-8.620 | 1.109/1.092 | inf (I-1204-2) | -272.55 |
| P3 SPLIT-5625 | +1.739/+1.745 | 0.1445/0.1419 | 175.94 | -176.97 |

The delta dependence is non-monotone and
is itself the anatomy: at delta = 0.0001875
the sub-anchors sit inside each other's
cores and the pair reads as one sharper
spike (damage -8.64, D3n 1.11, one cell's
B_m unbounded); at 0.000375 the two D
spikes merge into a broader feature whose
centre jet no longer carries the damage —
centres healthy, lift kept, B down 4.7x;
at 0.0005625 the centres improve further
(+1.74, D 0.145) but the sub-anchors reach
the valley centre (V2 point read
min_margin -15.136, D3n 3.384 — a new bad
point) and sub-row 2 worsens (-176.97).
The working window is around delta =
0.000375, and the kill-test (§5) brackets
it. Note what P1 does to the line's
standing oppositions: the centre/cell
trade of 1196/1197/J3 was mapped on the
UNsplit pair; on the split pair the
background itself is centre-healthy, so
the constrained question must be re-posed
there (§5, limb 2) — J3's certificate does
not transfer, and this memo does not
transfer it.

Stage 1 (gate filed in p1204_stage0.json
before spend): full 8 deciding cells on
the SPLIT-375 builder — 0 floor-certified;
sub-row 1 B-bound at slack -77.73 (both
cols, both betas, near-identical);
sub-row 2 sampled-m at -65.43. The
remaining diseases on the split builder
are (i) B on sub-row 1 (77.8, the resident
payers' price — Arm B's attribution
question re-opens on the new background)
and (ii) sampled_m -1.677 in sub-row 2.

## 5. The priced kill-test (Arm P deepening)

SPLIT-pair kill-test, on BG-NOPAIR +
split pair, deciding strength:
1. Delta bracket: full 8 deciding cells
   at delta in {0.0003, 0.00045} (0.000375
   banked here): 2 x ~150 = ~0.3k refined.
2. Constrained re-pose: the J2/J3
   centre-solve (soft form, then hard if
   the soft form signals) on the SPLIT-375
   background — does the centre/cell
   trade soften when the background pair
   is split? Seed evals + two Powell
   runs at 1197's measured form:
   ~2.5k refined.
3. Sub-row-2 sampled-m anatomy: located
   13-point scan of the sampled-m minimum
   in [24.218, 24.2195] on the split
   builder: ~0.1k refined.
Total ≈ 2.9k refined, inside a fresh
standard cap set. Success reads: a
delta whose full profile beats P1's on
both sub-rows; a centre-held point with
q >= 0 on the split background (K1-class);
failure closes the split direction at
kill-test depth with the bracket as the
anatomy. P3's full-cell completion
(~0.15k refined) rides along only if the
delta bracket moves toward 0.0005625.

## 6. Incidents

- **I-1204-1:** inherited p752
  RuntimeWarning (invalid value in log)
  in the driver logs; no deciding read
  affected (standing, as at 1196-1202).
- **I-1204-2:** Arm P variant P2 read one
  deciding cell (beta = 1.0, sub-row
  [24.218, 24.2195], col [pi/2, 3pi/5])
  with B_m = inf — the certificate's
  m-leg bound is unbounded on that
  builder at that cell; recorded as read
  (slack_min -inf). No adjudication
  rested on the value beyond P2's
  failure, which its centre reads
  (-8.64) establish independently.
- **I-1204-3:** registration §4.2's
  certificate sentence over-claimed: it
  named the certified statement as "no
  point with s >= F attains q > q(S2_c)",
  and the coordinate probes found points
  attaining q(S2) + 0.142 / + 0.406. The
  certified statement, corrected here on
  the record's face, is the infeasibility
  of the K1 target (q >= 0) and of any
  material improvement over the searched
  space: explored feasible maximum
  q = -159.713 / -454.352, i.e. the
  feasible set's q-range is within 0.41
  of S2 against gaps of 159.85 / 454.76.
  No deciding read affected; the entry
  2346 K1p bar ("infeasibility certified
  at solver strength with the binding
  constraint named") is met by the
  corrected statement.
- No other incidents. No amendments; no
  cap approached (max axis 16% of phase
  refined cap); no guard softened.

## 7. What remains (priced, not run)

Logical:
- **The SPLIT-pair kill-test** (§5):
  ≈ 2.9k refined. The line's next
  deciding read.
- **994-form valley realisation** (a
  smooth on-equation field realising the
  geometry, replacing placed carriers at
  the valley): ≈ 20k screens + row reads
  per valley (1197/1199 pricing, carried).
- **Attribution on the split background:**
  Arm B's group-removal read re-run on
  BG-NOPAIR + SPLIT-375 (who pays B =
  77.8 on sub-row 1 now?): ≈ 0.7k refined
  at 1196's measured form; rides with
  the kill-test or stands alone.
- **BRED3-HDN-4's guard (recount +
  acceptance) remains UNREAD** — carried
  open item since 1186, stated again
  here. Any redesigned builder (split
  pair included) owes it before
  candidacy.

Wild:
- **Angular D support** (registered
  unrun since entry 2323): a carrier
  whose D support lives in the angular
  directions; scoping ≈ 0.5k refined.
- **Council G3 via the realisation
  route** (smooth auxiliary scalar as
  global D support, posed through
  994/1040 sourceability): ≈ 2-5k
  screens + reads (entry 2334 scoping).
- **Split pairs at the resident anchors
  generally** (the lattice anchors beyond
  V2): unpriced; the kill-test's delta
  bracket is the scoping for it.

BREP stands; BRED3-HDN-4 stands as the
record object it was; the SPLIT-375
builder is a scoping-strength positive,
NOT a successor candidate (its guard is
unread and its sub-row diseases stand at
-77.7 / -65.4).

## 8. Records

`p1204_registration.md`,
`p1204_entry_controls.json`,
`p1204_armJ3.json` (decoupling check,
seed controls, segment scans, probe
tables, solve trajectories, verification,
best feasible jets), `p1204_writes_J3.json`
(best feasible groups — probe points,
flagged immaterial-improvement),
`p1204_armP.json` (variant constructions,
point + reduced-cell reads, signal
adjudication), `p1204_stage0.json` (gate
dispositions, filed before stage-1
spend), `p1204_stage1.json` (full
deciding-cell profile of the SPLIT-375
builder + its split writes),
`p1204_verdict.json`, `p1204_spend.jsonl`
— all in `phase1204/results/`; drivers in
`phase1204/work/`. Final spend
{0 / 0 / 1,898} of caps {20 / 40,000 /
12,000}. The coordinator does not append
to the ledger; the verdict enters through
the parent.
