# Phase 1232 — BOUNDING THE ISLAND — memo

**Verdict: K1p POSITIVE** (verdict record: `p1232_verdict.json`, computed
mechanically from the banked records against the registered bars).

Basis against the bars, exactly as registered:

- **K1 PASS — not met.** K1 requires all four slices complete AND the island
  question answered on the record. Two of four slices are complete; the two
  L13 slices could not be constructed (incident I-1232-2 below), so K1 fails
  on its first clause.
- **K1p POSITIVE — met on both of its clauses.** (a) ≥2 of 4 slices complete
  with the rest carried exactly: the two L18 slices are complete; the two L13
  slices are carried exactly under the named incident I-1232-2 on the
  construction record. (b) The island question is answered on at least one
  side (both betas at one new centre): answered on the L18 side at both
  betas (see "The island answer").
- **K2 FAIL — does not fire.** The machinery transferred: every entry control
  passed, and the full construction → stage 0 → stage 1 → carve pipeline ran
  end-to-end at L18. At L13 the machinery *refused by its own registered
  rule* at a domain boundary (B = +inf under p986's cell certificate when a
  stencil read is non-Type-I); that is a named non-transfer of that centre,
  not a machinery failure.

## Centres

Named on the construction record before any read, from the banked ladder
(p1191_lib LATTICE = 24.2141185899 + 0.0015k):

- **L13 = 24.2141185899** (LATTICE[0]); pair partner L14 around
  VALLEYS[0] = 24.2148685899; sub-row (24.2135, 24.215).
- **L18 = 24.2216185899** (LATTICE[5]); pair partner L17 around
  VALLEYS[4] = 24.2213685899; sub-row (24.221, 24.2225).

Slices: β ∈ {1.0, 0.1363}, angle π/2, four slices as registered.

## Entry controls — ALL PASS

Record: `p1232_entry_controls.json` (spend 13 refined).

- **EC-STACK**: cvxpy 1.10.0 / SCS 3.4.0 / Clarabel 0.11.1; native solver
  interfaces import-tested; SDPB absent (as banked).
- **EC-JOINT**: the banked joint condition reproduces all 44 banked states
  (10 pass / 34 fail, separating; P_sec violated at 34/34 fails; max rel
  diff 4.58e-8).
- **EC-CARVE**: 1224's L15 box-5 β=1.0 Gram-28 exclusion reproduced; fresh
  centre read-back at diff 0.0 (min margin −3.607697039802651,
  D3n 0.441993085648).
- **NATIVE-CONTROL** (I-1224-2): both native solvers verified at Gram 28
  before any Gram-45 escalation could be contemplated (none was needed).
- **EC-CENTRE**: 1229's L17 β=1.0 pool census reproduced exactly
  (7 PASS / 4 FAIL, all 11 labels exact, max |Δ| = 0.0 on min margin and
  D3n), and box 13's banked exclusion re-verified at its banked numbers
  (Gram-28 Clarabel; τ_D normalised 2.146081704900761; Gram min eigenvalue
  −5.28e-10; identity rel residual 1.28e-9), with the fresh centre read at
  θ = (0.75, 0.875) reproducing the banked FAIL at diff 0.0
  (min margin −0.6156525788970004, D3n 0.0988710554411).

## Construction

Record: `p1232_construction.json`. By 1229's methods, p1196's Arm J / Arm J2
scripts verbatim (I-1229-2/3). Counterjet residuals: 1.42e-14 (L13),
5.68e-14 (L18) — at 1229's level. Arm J ray verified slacks: +0.3285369802
(L13), −13.5054492553 (L18; the L18 centre seeds are themselves infeasible —
S1 slack −6.7531195831, S2 −6.7523843573 — a difference in kind from
L13/L14/L17, noted on the record; it does not block construction, since the
pool is a set of states to be labelled, not a feasibility claim).

- **L18 endpoint constructed**: Arm J2 verified best t = −1208.4159728539355
  (seeds −2459.0678362906824); E ≠ S2; decoupling check True.
- **L13 endpoint NOT constructed — incident I-1232-2.** Arm J2's objective
  at L13 is −inf for every candidate: the margin-leg stencil bound of the
  sub-row cell [24.2135, 24.215] at β=1.0 is undefined, so B_m = +inf under
  p986_lib.cell_certificate (B = inf iff stencil_bounds returns None for
  the leg, i.e. iff any of its 13 stencil reads is non-Type-I). A charged
  diagnostic (4 refined, on the spend file) confirmed the mechanism at the
  S2 builder: the stencil point r = 24.213875 reads **non-Type-I**
  (min margin None), while the control at r = 24.2140625 (margin +5.167)
  and the cell centre r = 24.21425 (margin +25.228) read Type-I. The
  failing stencil point lies below the support inner edge
  SUPPORT_LO = 24.2139185899: **L13's sub-row cell straddles the support
  edge**; the L14/L17 cells (1229) and the L18 cell lie fully inside. The
  Powell solve therefore cannot select an endpoint; the recorded
  E_jets = S2_jets exactly is a tie-break artifact, not a constructed
  endpoint, and building slices on it would have made the μ-direction
  degenerate. The L13 slices were not built. Decoupling check at L13 also
  False (L18 True; both 1229 centres True) — consistent with the cell
  straddling the boundary. This is the machinery refusing by its own rule
  at the edge of its domain, reported, not smoothed over.

## Per-slice outcomes

### L18 β=1.0 (L18_b1.0_a90) — COMPLETE

- Structure: all That components exactly quadratic (worst rel resid
  8.64e-11 ≤ 1e-9 bar). Pool priced before any carve (11 refined, stage-0
  sub-cap).
- Basis-order gate (I-1228-1): PASS, worst rel diff 8.64e-11 (bar 1e-6).
- Census: **0 PASS / 11 FAIL**. True min margins −3.38 … −23.92 on ten
  points; the eleventh is the hairline below.
- Separation, stated exactly: the stage-1 classification is
  **pool-one-sided-all-fail**. In the registration's named forms the joint
  condition **does-not-separate, with the (0,0) dust hairline named**: ten
  of eleven fails violate the margin-side conditions (P_sec violated at
  10), and the sole fail the conditions do not catch is the (0,0) point,
  whose true min margin is **+4.1949558e-5** (it passes every margin
  condition) and which fails only on **D3n = 2.93e-9 < F = 1e-8** — the
  same (0,0) dust hairline inside the D-sandwich gap as 1229's L14 slices,
  reported here, not smoothed over. P_D alone does not separate (P_D ≥ 0
  holds at the fails; the fails are margin-side).
- Carve: **16/16 boxes EXCLUDED**, each by a single Gram-28 SCS certificate
  attempt, each independently verified (Gram min eigenvalues ≥ −4.61e-10
  vs the −1e-5 bar; identity rel residuals ≤ 5.49e-8 vs the 1e-4 bar;
  τ_D normalised 1.02e-9 … 2.08e-6 at P_D scale 94866.095) and each with a
  fresh centre read-back that truly fails. No Gram-45 escalation needed;
  no box rests on a solver outcome alone.

### L18 β=0.1363 (L18_b0.1363_a90) — COMPLETE

Same shape at every step. Structure quadratic (worst rel resid 8.64e-11);
basis-order gate PASS (8.64e-11); census **0 PASS / 11 FAIL**; separation
**pool-one-sided-all-fail**, i.e. **does-not-separate with the (0,0) dust
hairline named** (margin **+4.3869994e-5**, D3n = **2.98e-9** < F; the other
ten fails violate the margin side, P_sec at 10). Carve: **16/16 boxes
EXCLUDED**, Gram-28 SCS, verified (worst Gram eig −4.61e-10; worst identity
rel resid 5.49e-8; τ_D 1.02e-9 … 2.08e-6 at P_D scale 94866.106), centre
read-backs all true-fails.

### L13 β=1.0 and L13 β=0.1363 — NOT CONSTRUCTED

Carried exactly under I-1232-2 (above). No stage-0/1/2 work was run on a
degenerate segment; nothing about L13's ground is claimed either way.

## The island answer

**On the L18 side: excluded ground reappears beyond the L17 neighbour — in
fact it is total there.** At L17 (1229) one box of sixteen was excluded at
each beta and the rest were pass-obstructed; at L18, one step further out,
**all sixteen boxes are excluded at β=1.0 and all sixteen at β=0.1363**,
with an all-fail pool at both betas. The L15/L16 island is therefore **not**
the whole of the excluded ground at this genus on the high side: the
excluded ground extends at least to L18, and at this step it is the
pass-bearing ground that has disappeared, not the excluded ground.
**On the L13 side the question is undecided** — the centre could not be
constructed as registered (I-1232-2), so whether excluded ground reappears
below L14 remains open, with the obstruction named: the registered
construction's cell certificate is undefined on any sub-row cell that
straddles the support inner edge.

Scope note (carried from the theorem line): the margin side is the
adapted-frame component system; its largest disagreement with the spectral
margins on these pools is 1.95e-6 (β=1.0) and 3.5e-8 (β=0.1363) — inside
the ~1e-5 frame-convention band named in the earlier phases; no deciding
value in this phase rests inside that band except the (0,0) hairline,
which is a D-side (D3n vs F) statement, not a margin-side one.

## Spend vs caps

Final cumulative spend **{0 audits / 80 screens / 3,423 refined}** against
caps {20 / 60,000 / 8,000}; stage-0 sub-cap usage 22 refined of
{6 / 20,000 / 2,000}. Spend file: `p1232_spend.jsonl` (this phase's own
file; the cap guard read it on every charge path). Construction dominates
(3,365 refined incl. the aborted first launch's charges, which stand) —
compare 1229's total {0 / 240 / 4,429} for the same construction at two
centres. The I-1232-2 diagnostic cost 4 refined (3 reported reads + 1
identical read in a crashed first attempt, charged on the retry).

## Incidents

- **I-1232-1** (construction launch 1 crashed): an Arm J Powell eval at L18
  reached a point whose cubic discriminant is complex, and
  p1204_lib.point_mp_theta raised TypeError instead of returning a
  non-Type-I record. Repair: the driver's two point_mp_theta call sites
  route through a guard assigning the lineage's non-Type-I record form
  (slack −10.0 by the existing convention); no successful read is altered;
  the endpoint rules do not consume Arm J solve iterates. The guard fired
  24 times in the relaunched construction, all at L18 — logged on the
  construction record. Charges of the aborted launch stand; the driver was
  relaunched in full per 1229's precedent.
- **I-1232-2** (L13 construction non-transfer): as detailed above. The
  L13 slices are not constructed and no L13 ground is claimed.
- I-1232-2 is recorded twice on the construction record (a dict entry and
  a string entry, from the two banking passes); they state the same
  incident identically.

## What remains

- The L13 side of the island question, blocked on a construction whose
  cell certificate survives a sub-row cell straddling the support inner
  edge — a methods question (a shifted/narrowed cell, or a stencil bound
  that tolerates a non-Type-I stencil point), not decided here and not
  attempted: any variant would be a new registration, not this phase's
  verbatim method.
- The (0,0) dust hairline inside the D-sandwich gap, now seen at L14
  (1229) and at both L18 betas: the joint condition's D side still cannot
  catch a state that fails only on D3n ≈ 3e-9 < F. Carried as the same
  priced methods question as in 1229 — the carve does not depend on it
  (boxes here were excluded on the margin side), but pool-level separation
  statements must keep naming it.
- Further out on the high side (L19+) and further betas are untouched;
  the map now reads: L14 pass-rich / 0 of 16 excluded (1229), L15/L16 the
  island, L17 1 of 16 excluded (1229), L18 16 of 16 excluded at both betas
  (this phase), L13 undecided.
- Standing note, unchanged since 1186: BRED3-HDN-4's recount/acceptance
  guard remains UNREAD; it is not part of this phase.

## Deliverables (all in phase1232/results/)

`p1232_memo.md` (this memo), `p1232_verdict.json`,
`p1232_entry_controls.json`, `p1232_construction.json`,
`p1232_stage0_L18_b1.0_a90.json`, `p1232_stage0_L18_b0.1363_a90.json`,
`p1232_stage1_L18_b1.0_a90.json`, `p1232_stage1_L18_b0.1363_a90.json`,
`p1232_stage2_carve.json`, `p1232_spend.jsonl`. Drivers in
`phase1232/work/`. Nothing was appended to NEW_PHYSICS_LEDGER.md; the
verdict enters through the parent.
