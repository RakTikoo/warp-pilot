# Phase 1193 memo — THE REACH-CHECKED SPLIT +
# THE PLATEAU FLATNESS READ

Charge: ledger entry 2323. Registration:
`p1193_registration.md` (no amendments).
Object throughout: valley V[2] =
24.2178685899, pair centres L[15] =
24.2171185899 / L[16] = 24.2186185899, betas
{1.0, 0.1363}, floor F = 1e-08, design target
5e-08. All deciding reads exact replays or mp
(that_mp987, dps 50); entry controls all
reproduced at diff 0.0.

## Verdict: K2 FAIL

Both arms fail on their registered terms:

- **Arm S fails — the failure moved from
  reach to strength.** The m-coverage now
  reaches the pair centres (RSPLIT-M alone
  holds m there, +1.3e-04…+2.5e-04), and the
  deciding cells' sampled m leg is repaired
  (sub-row 1: −17.91 → +0.379 vs 1191). But
  at the exact pair-centre points the pair
  still reads −2.3563: the M2 write's own
  centre damage (−2.357) is four orders of
  magnitude beyond the co-located HDN
  group's hold. m-interference fires at both
  pair centres, both betas. The deciding
  cells are both-legs clean sampled-side
  but B-bound, with B_m worsened to
  409.6/663.0 by the anchor spikes.
- **Arm P is NOT-FLAT by its registered
  gate.** The composite passes the flatness
  limbs proper in every channel (sup|d2|
  ratios 0.192–0.238 vs the 0.50 bar;
  sup|d1| ratios 0.525–0.669 vs 1.00) and
  centre d1 fidelity everywhere (≤ 0.0043
  vs 0.10), but its centre VALUE fidelity
  reads 0.0550 against the registered 5%
  bar in da/dm/sigma. Per the registration
  no refined was spent on Arm P deciding
  reads, and the gate was not amended after
  the fact.

K1 fails (no floor-certified inside-support
cell; no both-legs-clean cell with B below
the floor). K1p fails both limbs. The
registered between-bars case does not
apply: neither arm produced a weaker-form
signal — Arm S's pair centres are dirty at
both betas, and Arm P's gate sub-limb
passes are an adjudication record, not a
signal (the K1p plateau limb requires the
deciding reads the gate forbids). Stage 1
was not opened. Spend {0 audits / 4,536
screens / 353 refined} against caps
{20 / 40,000 / 8,000}; stage-0
{0 / 4,536 / 353} against sub-cap
{6 / 20,000 / 5,000} — inside every axis;
no guard softened; no amendment filed; no
uncharged evaluations of any charged kind
were run (the entry-2322 rule was kept:
the only f64 evaluations are the Arm P
adjudication's, charged at 4,536 screens;
the HDN form-constructor check was a JSON
comparison of banked write lists and
evaluated nothing). One incident
(I-1193-1, inherited warning only).

## Entry controls (all PASS, diff 0.0, 165 refined)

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
identical.

## Arm S — reach repaired; strength fails
## (188 refined)

Builders on BREP at V[2]: RSPLIT-M (HDN-4
groups at V[2], L[15], L[16]), RSPLIT-D
(M2-1 pair, as 1191), RSPLIT-PAIR (both).
Point reads at θ = π/2, 7 radii, both
betas; the 8 deciding cells on RSPLIT-PAIR.
The registration's reach table was executed
as written: the pair centres are covered at
centre by both carriers; the ±0.000375
midpoints are D-covered / m-inherited, as
classified in advance, and carry no bar.

- **The coverage works where it was
  placed.** RSPLIT-M alone at the pair
  centres: min_margin +2.292681854831295e-04
  / +1.2733478255300205e-04 (β = 1.0),
  +2.4926621377488847e-04 /
  +1.580811096050227e-04 (β = 0.1363) — the
  anchor-placed HDN groups hold m at their
  own centres (1191's SPLIT-M read
  +1.50e-05/+5.90e-06 at those radii from
  the BREP field alone). At the overlap
  radii (±0.00015, 0) the constructive
  composition of 1191 is unchanged in kind.
- **The pair still breaks m at the exact
  centres.** RSPLIT-PAIR at ±0.00075:
  min_margin −2.3562906989750485 /
  −2.3562789031668876 (β = 1.0),
  −2.3562906968258033 / −2.35627890371495
  (β = 0.1363); D3n healthy (0.0820 /
  0.0820). The M2-alone damage at its
  centres was −2.357 (1191): co-locating
  the HDN group improves it by ~7e-04 —
  its own hold is +2e-04-scale. **The
  m-carrier's centre hold is dust-scale
  against the D-carrier's centre jet; the
  division of labour fails at the pair
  centres by strength, not reach.** (And
  amplitude is not the lever: 1186 read
  HDN-16's sampled legs bit-identical to
  HDN-4's — scaling the group buys B, not
  sampled m.)
- **No D-interference anywhere** (pair_D
  0.082002/0.081981 vs m2_D 0.082081/0.082061
  at the centres; the rule's 0.1× limb never
  approached).
- **Deciding cells: sampled legs repaired,
  B worsened.** All 8 cells B-bound, all 8
  both-legs clean sampled-side. Sub-row
  [24.2165, 24.218]: sampled_m +0.37889190125796696
  (1191 SPLIT-PAIR: −17.91 — the anchor
  coverage repairs the cell's sampled m
  outright), B_m 409.561578995527,
  sampled_D 0.0071995625636091035, B_D
  62.3682637335035. Sub-row [24.218,
  24.2195]: sampled_m +2.7724849163957175,
  B_m 662.9871285030887, sampled_D
  +0.35717877100697953, B_D
  448.2993743070452 (β = 1.0; β = 0.1363
  materially identical). Against the
  banked HDN-4 cells (B_m 34.93/94.71), the
  three added anchor spikes price into B_m
  at 409.6/663.0 — the spike-B anatomy of
  1189, now on the m leg at the anchors.
  Note the split the reads expose: the
  cell grids (which do not sample the
  exact pair-centre radius) read the
  coverage as a repair; the point reads at
  the centres themselves read it as four
  orders too weak. Both are on the record;
  the pair-centre limb is decided by the
  point reads, as registered.

Anatomy in one line: **placing the
m-carrier at the D-carrier's centres
converts the split's failure from a reach
failure into a strength failure — the
hold an HDN group exerts at its own centre
(+2e-04) cannot cancel the M2 write's
centre jet (−2.36), and each added spike
raises the m-leg variation bound.**

## Arm P — flat where it matters, failed
## on the gate's centre-value limb
## (4,536 screens, 0 refined)

The adjudication (81-point grid over
V[2] ± 0.0002, per channel, composite vs
the HDN-4 group; charged as screens):

| channel | sup\|d2\| ratio (bar ≤ 0.50) | sup\|d1\| ratio (bar ≤ 1.00) | centre v err (bar ≤ 0.05) | centre d1 err (bar ≤ 0.10) |
|---|---|---|---|
| da | 0.1923 | 0.5260 | **0.0550 ✗** | 0.0032 |
| dm | 0.1919 | 0.5250 | **0.0550 ✗** | 0.0032 |
| dS | 0.2380 | 0.6694 | 0.0008 | 0.0043 |
| sigma | 0.1920 | 0.5250 | **0.0550 ✗** | 0.0032 |

The composite IS the flatter object the
treatment wanted — curvature suprema at
~1/5 of the spike's, slope suprema at
~1/2–2/3, centre slope faithful to
0.3–0.4% — and it misses the registered
centre-value bar by half a percentage
point in three channels (its centre value
sits 5.50% of the group's sup|v| away from
the bump's centre value; the attempt-2
least-squares fit spent its accuracy on
the profile, not the centre point). The
gate is the gate: Arm P reports NOT-FLAT,
no deciding reads were taken, and no
amendment was filed to widen the limb
after the number was seen. The deciding
question — whether this flatter composite
lifts D with B below the spike's at the
deciding cells — remains UNREAD, priced
below.

## The anchor-placement line — account updated

1179–1193: placement lifts D (1179); HDN-4
solves m inside the support (1186–1187);
B prices the spike's sharpness and does
not collapse, does not move under solving,
and its on-equation removal is m-hostile
(1189); the plateau cannot be built to a
pointwise gate in the bump family (1191).
This phase adds: the split's m-coverage
can be placed at the D-carrier's centres
and repairs the cells' sampled m, but the
hold is dust-scale against the D-carrier's
centre jet (Arm S); and a composite that
is genuinely flatter than the spike by
every derivative supremum exists and is
banked, unread at the deciding cells
behind a centre-value gate limb it misses
by 0.005 (Arm P). BRED3-HDN-4's guard
(registered-set recount + acceptance spot
set) remains **UNREAD** — carried open
item since 1186, stated again here. BREP
stands; no successor candidate.

## What remains (priced)

Logical:
- **Counter-jet m-carrier at the pair
  centres (the Arm S successor).** Arm S
  isolates the exact deficit: an
  m-carrier whose centre jet CANCELS the
  M2 write's centre jet at L[15]/L[16],
  rather than a generic HDN group whose
  hold is +2e-04 against −2.36. The M2
  centre jet is a banked, named quantity;
  the counter-write is an f64 jet solve at
  two centres (screens at the 1191
  counting rule, ≈ 1–2k) + Arm S's read
  set verbatim (42 points + 8 cells,
  ≈ 0.19k refined). The deciding question
  is whether a jet-matched counter-write
  holds the pair centres without
  importing a new spike-B at the anchors
  — the cells will say.
- **Arm P deciding read behind a
  centre-exact composite.** Re-solve the
  plateau composite with the centre value
  as a HARD constraint (equality-
  constrained least squares, same basis
  and envelope as attempt 2), re-adjudicate
  under this phase's gate verbatim
  (≈ 4.5k screens), then the deciding
  reads (8 cells + 36 points,
  ≈ 0.21k refined). Expected deciding
  content: B at the two V[2] sub-rows
  against 154.23 / 23.65, with the
  composite's measured sup|d2| ratio
  0.19–0.24 as the treatment strength on
  its face.
- The certificate's own terms as design
  variables remain closed at campaign
  scope (entry 2195).

Wild (registered at entry 2323's K2 terms,
unrun):
- **Paired-anchor broadening** — two
  anchors at sub-width separation whose D
  spikes merge into one broader feature;
  one kill-test at one valley prices it
  (read set as Arm S, ≈ 0.19k refined).
- **Angular D support** — a carrier whose
  D support lives in the angular
  directions (off-plane D3n already reads
  0.2476 healthy at the pinned radii,
  1175) rather than a radial spike.
- **994-form valley realisation** — Arm
  O's stage 1 from 1189: ≈ 20k screens +
  row reads per valley, β-supply
  feasibility open.

## Incidents

- **I-1193-1:** inherited p752
  RuntimeWarning in the EC/Arm S/Arm P
  driver logs (987 lineage); no deciding
  read affected.
- No other incidents. No amendments; no
  cap approached; no guard softened; no
  uncharged evaluations (see the verdict
  section's accounting note).

## Records

`p1193_registration.md` (no amendments),
`p1193_entry_controls.json`,
`p1193_armS.json` (per-builder point
tables, pair deciding cells, interference
adjudication, pair-centre reads),
`p1193_armP.json` (flatness adjudication
record; no deciding reads — gate failed),
`p1193_stage0.json`, `p1193_verdict.json`,
`p1193_writes_RSPLIT.json`,
`p1193_spend.jsonl` — all in
`phase1193/results/`; drivers in
`phase1193/work/`. Final spend
{0 / 4,536 / 353} of phase caps
{20 / 40,000 / 8,000}; stage 1 unspent.
The coordinator does not append to the
ledger; the verdict enters through the
parent.
