# Phase 1196 memo — THE B-ATTRIBUTION READ +
# THE BOTH-LEGS CENTRE-CONSTRAINED SOLVE

Charge: ledger entry 2329. Registration:
`p1196_registration.md` (no amendments).
Object throughout: valley V[2] =
24.2178685899, pair centres L15 =
24.2171185899 / L16 = 24.2186185899, betas
{1.0, 0.1363}, floor F = 1e-08, design target
5e-08. All deciding reads exact replays or mp
(that_mp987, dps 50); entry controls all
reproduced at diff 0.0.

## Verdict: K1p POSITIVE (Arm J limb)

- **Arm J signals — the pair-centre address
  is NOT closed.** Solved against the centre
  conditions instead of against cancellation,
  the centre jet has a non-empty, OPEN
  feasible set: at the verified ray point
  (2.0 × (1194's counter jet + the HDN-4
  centre jets)) both pair centres read
  min_margin +1.3193 and D3n 0.0822 at both
  betas — slack s* = 0.0822, D-bound, ~8,200×
  the floor — and the registered probes hold
  feasibility under ±10% ray scalings and 7
  of 8 single-channel j2 perturbations. 1194's
  exact-cancelling jet is the λ = 1 point of
  this family on its m-feasible side; the
  feasible set was there to be found once the
  solve stopped asking for cancellation.
- **Arm B does not signal at its registered
  bar — and the attribution is a sole-mover
  anatomy, not a smear.** Each deciding
  sub-row's B is moved by exactly ONE group:
  the BREP RESIDENT group at the pair centre
  inside it (B-G2 @ L15: falls 2.65× on B_m,
  9.97× on B_D at sub-row [24.2165, 24.218];
  B-G4 @ L16: 7.20× on B_m, 1.53× on B_D at
  sub-row [24.218, 24.2195]). Every HDN-4
  placement group's removal moves B by
  exactly 1.000× — the placement prices
  nothing at these cells, extending 1194
  Arm P's flattening result to removal. But
  the largest fall is 9.969×, below the
  registered ≥ 10× bar, and after B-G2's
  removal the next spike still binds at
  B_D 15.47. No removal floor-certifies any
  cell. The bar was not amended after the
  number was seen.
- **K1 fails at the stage-1 test.** On the
  solved builder the 8 deciding cells all
  refuse B-bound, far worse than the base
  placement (slack_min −498.3 / −751.3 vs the
  base's ≈ −152 / −89): the solved carrier's
  own spikes price into the cells' B
  (B_m 498.7 / 754.0, B_D 166.3 / 682.0). The
  centre cure and the cell bound are, at this
  placement, opposing reads of the same
  sharpness — the pair centres can be held
  both-legs clean by a jet whose cell
  variation the certificate refuses.

K1p is met on the Arm J limb only (feasible
set non-empty at weaker strength, deepening
priced below). The registered between-bars
case does not apply (K1p met outright).
Stage 1 ran as registered for Arm J (the K1
test). Spend {0 audits / 0 screens / 1,881
refined} against caps {20 / 40,000 / 10,000};
stage-0 {0 / 0 / 1,735} against sub-cap
{6 / 20,000 / 6,000} — inside every axis; no
guard softened; no amendment filed; no
uncharged evaluations (no f64 evaluations of
a charged kind were run at all — group
enumeration and write-list comparisons are
JSON bookkeeping; the entry-2322 rule was
kept). One incident (I-1196-1, inherited
warning only).

## Entry controls (all PASS, diff 0.0, 173 refined)

EC-1: 1189's six registered tier-2 deciding
cells re-run on BRED3-HDN-4 — every leg field
and the certified flag identical (sub-row-1
max B_D 4103.321078486705; sub-row-3 min
slack −89.72481700603416; spike-free dust
minimum 9.638790987445573e-15). EC-2: HDN-4's
tier-1 row minima reproduced at their
attaining cells (+1.4006411733609107e-06 at
β = 1.0 / +4.222652757885819e-06 at
β = 0.1363). EC-3: RSPLIT-PAIR's pair-centre
reads reproduced exactly (−2.3562906989750485
/ −2.3562789031668876 at β = 1.0, β = 0.1363
counterparts; D3n 0.0820). EC-4: CJET-PAIR's
pair-centre reads reproduced exactly
(min_margin +1.4966533858081808e-05 /
+5.895276975173552e-06 at β = 1.0;
+1.828057472075704e-05 /
+3.562901799191187e-05 at β = 0.1363; D3n
2.2e-09…6.7e-10).

## Arm B — the bound pays for the resident
## anchors, severally, just under the bar
## (730 refined)

The five groups whose supports intersect the
deciding span, removed in turn, 8 deciding
cells re-read per removal (146 refined per
builder). Binding B (max over cols × betas)
and falls:

| sub-row | leg | base B | B-G1 (HDN@V1) | B-G2 (BREP@L15) | B-G3 (HDN@V2) | B-G4 (BREP@L16) | B-G5 (HDN@V3) |
|---|---|---|---|---|---|---|---|
| [24.2165, 24.218] | m | 34.93 | 1.000× | **2.654×** | 1.000× | 1.000× | 1.000× |
| [24.2165, 24.218] | D | 154.23 | 1.000× | **9.969×** | 1.000× | 1.000× | 1.000× |
| [24.218, 24.2195] | m | 94.71 | 1.000× | 1.000× | 1.000× | **7.195×** | 1.000× |
| [24.218, 24.2195] | D | 23.66 | 1.000× | 1.000× | 1.000× | **1.529×** | 1.000× |

Anatomy in one line: **at each deciding
sub-row the bound pays for exactly one
spike — the resident anchor group at the
pair centre inside the sub-row — and for
nothing else; but it pays just under the
registered 10×, because the next spike in
the cell takes over at B_D 15.47 / B_m 13.16
once the resident group is gone.** The
attribution is therefore single-group in
structure and distributed in depth: removing
the payer does not certify, it promotes the
runner-up. (1194's Arm P is the complementary
read: flattening the VALLEY group also moved
nothing. The valley groups — placed or
resident-valley — price nothing at these
cells at all; the payers are the resident
lattice anchors L[2]/L[3].)

## Arm J — the feasible set is open, and the
## ray finds its depth (832 refined stage 0)

Background BG-PAIR verified by write-list
comparison (160 writes, multiset-equal to
CJET-PAIR minus its counter groups;
bookkeeping, no evaluations). The decoupling
check passes at diff 0.0 (the L15 read is
bit-identical with the L16 group at S1 or
S2), so the centres solved independently,
12 jets each.

Seed slacks s(x) = min over betas of
min(min_margin, D3n), per centre (L15 / L16):

| seed | L15 | L16 | reading |
|---|---|---|---|
| S0 (background alone) | −2.3570 | −2.3570 | the M2 damage, as banked |
| S1 (exact cancellation) | 2.245e-09 | 3.544e-10 | EC-4's reads reproduced; m held, D dust |
| S2 (S1 + HDN centre jets) | 1.214e-08 | 1.895e-08 | RSPLIT-M's reads reproduced exactly; both legs ≥ F, D hairline |
| S2 × 0.5 | −1.1781 | −1.1781 | half-way back toward cancellation re-opens the m damage |
| S2 × 2.0 | **0.08221** | **0.08225** | deep feasible point |

Powell (90 evals per seed per centre, 720
refined of the arm's 832) improved every
seed — S1 → 7.27e-09 / 4.38e-08, S2 →
3.81e-08 / 4.65e-08 — but its
coordinate-wise steps never made the
coordinated ray move; the ray evals, single
evaluations at the registered scalings,
found the depth. Verification on fresh
builders (unique tags) confirms both
families exactly: Powell-best verified
slack 3.805465402609387e-08 (L15) /
4.647145536974279e-08 (L16), D-bound with
min_margin +1.8e-04…+2.3e-04; ray-best
verified slack 0.08221487526426483 (L15) /
0.08225318740798508 (L16), with min_margin
+1.3193 and D3n 0.0822 at both centres, both
betas.

Depth probes on the ray point (per centre):
ray scalings λ = 0.9 / 1.1 → slack 0.0526 /
0.1184 (feasible, deepening outward);
per-channel j2 × 0.9 / × 1.1: dm and dS
probes leave the slack at 0.0822 (the centre
reads are insensitive to those channels'
j2 at this point, to the digits read); sigma
j2 probes deepen it (0.454–0.474); da j2
× 0.9 deepens (0.1556) and × 1.1 is the
single breaking probe (−0.0488). **The
feasible set is an open region around the
ray point, bounded on the da-curvature side
— not a hairline.** The solved groups are
banked in `p1196_writes_SOLVED.json`.

Anatomy in one line: **the centre conditions
have a deep open feasible set — what 1194
read as "nothing underneath the M2 jet" was
the cancellation point's neighbourhood, not
the jet space's; doubling the
counter-plus-coverage jet holds both legs
at O(1) margins at the anchors.**

## Stage 1 — the K1 test on the solved
## builder (146 refined)

The 8 deciding cells on BG-PAIR + the
verified ray-best groups: all refuse
B-bound. Sampled legs reproduce RSPLIT-PAIR's
banked cell values exactly (sampled_m
+0.3789 / +2.7725, sampled_D 0.0072 / 0.3572
at β = 1.0) — the cells' sampled minima are
not attained at the centres — while B rises
to B_m 498.67 / 754.03 and B_D 166.34 /
681.97 (base: 34.93 / 94.71 and 154.23 /
23.65). Slack_min −498.29 (sub-row 1) /
−751.25 (sub-row 2). No floor-certified
cell; K1 fails. The solved carrier cures
the centres at point strength and worsens
the cells' bound by an order of magnitude:
the jet that holds both legs at the anchor
is sharper than the M2 jet it replaces, and
the certificate prices the sharpness in the
surrounding cells.

## The anchor-placement line — account updated

1179–1196: placement lifts D (1179); HDN-4
solves m inside the support (1186–1187); B
prices spike sharpness and does not collapse
or move under solving (1189); the plateau
cannot pass its gate in the bump family
(1191); the split's failure moved from reach
to strength (1193); the strength deficit is
a jet identity — exact cancellation restores
resident dust (1194). This phase closes the
two questions 1194 priced: (i) B at the
deciding cells is attributed — it pays for
the RESIDENT anchor groups at the pair
centres, one per sub-row, at 9.97× / 7.20×
with a runner-up floor behind them, and for
no placed group at all; (ii) the pair-centre
jet space has a deep open both-legs feasible
set (slack 0.0822, verified) — the centre
address is feasible at point strength, and
its obstruction is entirely the cell bound
around it. BRED3-HDN-4's guard (recount +
acceptance) remains **UNREAD** — carried
open item since 1186, stated again here.
BREP stands; the solved groups are a
kill-test positive at point strength, not a
successor candidate.

## What remains (priced)

Logical:
- **Cell-constrained centre solve.** The
  solve machinery now exists with the cells
  priced in: maximize centre slack subject
  to the deciding cells' B (or slack_min)
  as constraints. A stage-0 probe at the
  measured rates: each candidate eval =
  2 centre reads + the binding cells'
  re-reads (≈ 18 refined per cell; a
  2-cell-per-sub-row reduced set ≈ 74
  refined per eval) — ≈ 30 evals ≈ 2.2k
  refined prices whether B responds to the
  centre jet at all, before any full solve
  is charged. This is the direct successor:
  it tests whether the centre/cell
  opposition is a trade curve or a wall.
- **Resident-anchor reshape at L[2]/L[3].**
  Arm B's payers are resident groups of the
  standing member. Their removal builders'
  tier-2 row re-reads (≈ 80 cells ≈ 1.3k
  refined each) price what a member-side
  redesign at the anchors would face
  (runner-up floors B_D 15.47 / B_m 13.16
  already measured at the deciding cells).
- **Solved-carrier placement + row + guard**
  is NOT priced as viable on the naive
  transplant: stage 1 shows its deciding
  cells at B ≈ 500–750. It becomes priceable
  only behind a positive cell-constrained
  probe.

Wild (registered at entry 2323's K2 terms,
carried unrun):
- **Paired-anchor broadening** — two anchors
  at sub-width separation whose D spikes
  merge into one broader feature (read set
  ≈ 0.19k refined per kill-test).
- **Angular D support** — a carrier whose D
  support lives in the angular directions
  (off-plane D3n already reads 0.2476 healthy
  at the pinned radii, 1175). Arm J
  strengthens its premise differently: the
  radial centre jet CAN hold both legs — the
  open question is a carrier whose cell
  variation is angularly spread.
- **994-form valley realisation** — ≈ 20k
  screens + row reads per valley, β-supply
  feasibility open.

## Incidents

- **I-1196-1:** inherited p752
  RuntimeWarning in the driver logs (987
  lineage); no deciding read affected.
- No other incidents. No amendments; no cap
  approached; no guard softened; no
  uncharged evaluations (see the verdict
  section's accounting note). One execution
  note, not an incident: Arm J's
  best-jet selection initially covered the
  seeds and Powell trajectories only; the
  registered ray evals' deeper point was
  verified and probed in the same stage-0
  budget before the gate was filed, and the
  record carries both families' verified
  reads.

## Records

`p1196_registration.md` (no amendments),
`p1196_entry_controls.json`,
`p1196_armB.json` (group enumeration,
per-builder cell tables, binding-B falls,
adjudication), `p1196_armJ.json`
(background verification, seed evals,
decoupling check, Powell trajectories,
verification reads for both families,
depth probes, stage-1 K1 test),
`p1196_stage0.json`,
`p1196_verdict.json`,
`p1196_writes_SOLVED.json` (the verified
ray-best groups), `p1196_spend.jsonl` —
all in `phase1196/results/`; drivers in
`phase1196/work/`. Final spend
{0 / 0 / 1,881} of phase caps
{20 / 40,000 / 10,000}; stage-0 sub-cap
{6 / 20,000 / 6,000} respected at 1,735.
The coordinator does not append to the
ledger; the verdict enters through the
parent.
