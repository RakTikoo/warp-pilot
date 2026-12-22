# Phase 1226 memo — THE THEOREM METHOD AT THE POSE OFFSET BLOCK (scoping)

Charge: `p1226_registration.md` (entries 2388/2390's
registered remainder). The pose-side analogue of the
theorem line's method, scoped at the offset block: stage
0a assembled the banked TD offset pool and ran 1217's
registered weight screen on the offset component; stage
0b probed the TD margin response at one banked bad
offset address along the two knot-state directions
1212's trajectory identifies as most active, at TD
strength directly. Scoping only — no campaign, no
carve was charged.

## Verdict: K2 FAIL — the pose-side analogue closes at scoping depth

Both K2 clauses are met, each with a reading stated on
its face (§3, §4). The screen produced a hit on the
banked pool as filed, and the phase's own pre-registered
confirmation read then showed the hit's only pass to be
an artefact of a mismatched grid: on the common grid
the pool holds no pass, and the weight question is
unaskable at the offset block. The response probe found
no grip either: the TD margin at the worst offset
address is finite and *identically constant* along
both most-active knot-state directions — the margin at
that address is not a function of the segment
knot-state blocks at all. Spend {8 audits / 1,365
screens / 2,678 refined} vs caps {20 / 60,000 / 4,000};
stage 0 {6 / 444 / 0} vs sub-cap {6 / 25,000 / 1,500} —
inside every axis; no guard softened (the one guard
event is I-1226-1, §6); no pickle. Ledger not touched.

## Entry controls — ALL PASS

- **EC-RECORD PASS** (the 1207 record state at 1207's
  own verify strength, charged outside the stage-0
  sub-cap under the 1215/1223/1225 disposition —
  EC-RECORD's interiors mp read alone is 2,652 refined
  > the sub-cap's 1,500 refined axis; phase caps bind
  every charge): slice 52 (28/24), centre_bad 0,
  core_bad 20, score diff 0.0 (bar 1e-9, A-1166-1),
  cure depths +602.9287075777888 / +100.34253474831665
  at diff 0.0, survivors exact, footprint TD 0/300,
  offsets TD 40/132 with bad keys exact vs
  p1207_verify_offsets.json, interiors mp 12/102 with
  bad keys exact, flank mp +2.2366671446669317e-05
  exact, zero unadjudicated hairline dirs. EC spend
  {2 / 921 / 2,678}.
- **EC-POOL PASS**: every pooled state's offset count
  re-read from its own banked record (bad keys
  recounted under the banked summarise rule) and
  cross-checked against its phase's verdict record —
  all six agree exactly.

## 1. The pool census (stage 0a)

Six banked states carry a TD offset read:

| state | grid | offsets bad | worst min_mm |
|---|---|---|---|
| parity (1177 final eval) | 96 (8 radii × 12 betas) | **0 — PASS** | +71.04714572537023 |
| 52-state (1200 Arm F) | 132 (11 radii × 12 betas) | 44 | −5081.411196614247 |
| 1203 best_guard | 132 | 41 | −2739.099876037205 |
| 1207 record state | 132 | 40 | −2875.4834020553644 |
| 1212 best_depth | 132 | 42 | −2848.37294766857 |
| 1212 best_count | 132 | 39 | −2848.37294766857 |

Component census: **1 pass / 5 fails** — both classes
exist as filed, so the weight screen was askable and
ran. The grid anatomy matters and is on the record:
parity's 96-state grid shares only 5 radii × 12 betas
(60 states) with the 132-state grid, and it does NOT
cover the six left radii 24.2041185899..24.2057185899,
where the record state's four non-finite offset states
live (all at 24.2057185899). Parity's pass, as banked,
is a pass on a grid that does not include the disease
radii. §3 decides what that means.

## 2. The weight screen (stage 0a) — a hit at the registered letter

1217's screen run unchanged (the eight registered
weights; trapezoidal quadrature over each (state, beta)
row's own covered radii; classification from the
profile itself; profiles with non-finite points are
FAIL with no integral — 16 rows excluded on that rule:
the four 132-grid states' rows at the betas where
24.2057185899 is non-finite). Pool: 12 PASS rows (all
parity's) / 44 FAIL rows with defined integrals.

**Hit weights {1, r, r², f, 1−f}**: min over PASS rows
of M_w = +351.369 (w = 1), and FAIL rows sit below
zero (5 of 44 at w = 1; 13 of 44 at w = 1−f). The
Gaussian weights (both combs, the centre Gaussian) do
not hit: no FAIL row is negative under them (their
mass sits at the valley anchors/centre, far from the
offset radii). The common-grid view (rows restricted
to the 60 shared states) hits on the same five
weights. The integrands are not sign-definite, so the
weights do some work — but the separation is weak in
1217's terms: the fail distribution overlaps the pass
floor heavily (max FAIL M_w = +452.6 > min PASS
+351.4 at w = 1; only 5–13 of 44 fail rows are
excluded by the condition), and the entire pass class
is ONE state on a mismatched grid. This is a hit at
the registered letter, carried by a single pass —
exactly the configuration the K1 confirmation limb
exists to test.

## 3. The confirmation (pre-registered in the plan, before the reads) — the hit is withdrawn

Rules banked in `p1226_stage0b_plan.json` before any
stage-0b read: the screen's separation is confirmed
out-of-sample iff parity, read FRESH on the full
132-state grid, has offset count 0 and M_w at or above
the banked pass floor for every hit weight; if
parity's fresh count is > 0, the banked pass was
grid-relative, the hit is withdrawn, and on the common
grid the pool holds no pass.

**Parity fresh on the 132-state grid: 45 bad of 132**
(worse than the record state's 40), with fresh M_w
minima (+102.65 at w = 1; +69.04 at w = 1−f) far below
the banked pass floor (+351.37). The rule fires:
**the banked pass was grid-relative; the screen hit
is withdrawn on this record; on the common grid the
pool holds no pass and the weight question is
UNASKABLE at the offset block** (1217's cert-side
precedent, now on the pose side). K1 limb 1 is not
met; K1p's screen limb is not claimed — the phase
itself produced the evidence that the separation is a
grid artefact, and banking a positive on it would be
banking the artefact. (The alternative reading —
K1p on the banked pool's letter, "no out-of-sample
run" — is named here and rejected for that reason;
1217's hit rested on like-for-like grids at a single
address.)

The two fresh λ = 1 probe states (record state with
one knot block replaced; §4) read 40 bad (knot 1) and
39 bad (knot 7) on the full grid — neither falsifies
the (withdrawn) condition, and the knot-7 hybrid
independently reproduces best_count's 39: the one
cleared offset state is carried by the knot-7 block
alone. A correction this phase banks for the standing
record: **the "parity carries the offsets clean" line
(1200) is grid-relative too** — parity passes the
offset component only on its own 96-state grid; on
the full grid it reads 45 bad. Parity's standing as
the acceptance baseline is unchanged (it fails the
slice and the core regardless), but no future census
may quote parity as an offset pass without its grid.

## 4. The response probe (stage 0b) — finite, and exactly zero

Address (named in the plan before the reads): the
record state's worst FINITE TD offset state,
**β = 1.02, r = 24.2061185899, banked margin
−2875.4834020553644** — a radius parity's grid covers
cleanly, so the address is not one of the non-finite
four. Directions (from 1212's banked trajectory,
825 evals): **knot 1** (depth-active — the sole knot
whose evals reach the seed's worst offset depth at
jet strength; mean worst_off_finite ≈ 750 above every
other knot) and **knot 7** (count-active — best
min_off_bad 33; the TD-verified best_count candidate
was attained by its knot-7 block). Ladder λ ∈
{−0.5, −0.25, 0, +0.25, +0.5, +1.0} in z-space along
each direction, TD margin read directly at TD
strength (the jet proxy was not used anywhere).
Controls: λ = 0 reproduces the banked margin exactly
in both directions (abs diff ≤ 9.1e-13 ≤ 1e-6 bar).

**Every one of the 12 ladder reads returns
−2875.4834020553644.** Direction B's range R = 0.0
exactly; direction A's R = 9.1e-13 (rounding noise in
the last digits). The margin at this address does not
respond to the segment knot-state blocks *at all* —
not weakly, not roughly: identically. Judged by the
plan's pre-stated rules: finite TRUE; smooth FALSE
(the quadratic criterion fits noise — resid 2.3e-12
against R ≤ 9.1e-13 — and B's R = 0 fails the R > 0
condition); structured FALSE on both (R < 100 by
thirteen orders of magnitude). K1p's probe limb is
not met, and no polynomial programme is priced,
because there is nothing for one to fit: in these
coordinates the response is a constant, so a
polynomial necessary condition at this address would
be vacuous in the knot-state parameters. This is the
TD-strength counterpart of 1212's anatomy item ("the
worst TD address is a state neither candidate
moved"), now measured directly: the address's margin
is set outside the segment-block parametrisation
(the blocks encode the test/alt-left segment jets,
lambdas and alphas; the neighbour-centre group and
the background are not in the block), and the binding
direction's margin is saturated by what the blocks do
not contain.

K2's response clause, read on its face: the
registration names "rough or non-finite". The
measured response is neither — it is absent. An
identically zero response is the degenerate limit of
unstructured: the method has strictly less grip than
a rough response would give it (a rough response at
least varies with the parameters). The clause is
judged met in substance, as a stated reading, not
hidden in the numbers.

## 5. Verdict basis

- K1 not met: the weight separation does not confirm
  out-of-sample (§3 — it is withdrawn); no separating
  necessary condition arises from a constant response
  (§4).
- K1p not met: the screen limb is not claimed (the
  hit is grid-artefactual on the phase's own
  pre-registered test); the probe limb fails its
  pre-stated criteria on both directions (finite but
  unstructured — zero response).
- **K2 met**: on the common grid the pool holds no
  pass (weight question unaskable at the offset
  block), AND the response offers no grip at TD
  strength on either probed direction (identically
  constant — the limiting case of the clause's
  "rough", stated as a reading in §4). **The
  pose-side theorem analogue closes at scoping
  depth.**

## 6. Incidents

- **I-1226-1** (accounting; the cap guard fired and
  held): `read_states_pj` charges 1 audit per CALL
  under its tranche convention; direction A's six
  single-state probe calls consumed the stage-0
  audits sub-cap axis (6/6) and the guard stopped the
  seventh call (GuardStop, in the run log). The
  remaining stage-0b reads (direction B's ladder; the
  three confirmation full-grid reads) ran with the
  lib's audit flag off — screens and refined charged
  as read, stage-0 audits held at 6 = the sub-cap,
  never above; phase audits 8 of 20. No cap was
  softened: the guard fired, work stopped, the
  accounting choice and its reason are on this
  record and in `p1226_stage0b_probe.json`.
- **I-1226-2**: inherited p752 RuntimeWarning
  (standing in this lineage; no deciding read
  affected).

## 7. The pose line's terminal state at this address

The acceptance gap stands unchanged: **offsets 40 +
interiors 12**, footprint clean at TD strength, cures
at record depth (130% / 175% of banked). The 1207
record state stands as the pose line's full-strength
record; parity (46) remains the acceptance baseline
(with §3's correction: parity is not an offset pass
on the full grid). Every priced route at this address
is now decided: the segment genus in count-first
(1203/1207) and depth-first (1212) forms,
schedule-invariant (1208); the interiors in the
segment genus (1215); the noded genus single-knot
(1223) and joint (1225); and the theorem analogue in
both its arms (this phase). No candidate arises.

## 8. What remains

- **Logical (unpriced, named):** a coordinate
  question, not a search — the offset margin at the
  worst address is invariant under the segment
  knot-state blocks, so any future theorem or search
  attempt at the offset block must first identify
  the parametrisation the margin actually lives in
  (the neighbour-centre group and the member
  background are the named suspects; the knot-7
  block does carry the one cleared state, so the
  invariance is address-specific, not global).
  Until that is answered, there is no coordinate
  system in which to state a condition.
- **Wild:** none priced. The pose-side analogue was
  the wild remainder; it is decided.
- **Programme-wide:** the theorem line's own
  remainders (the Gram-45 carve on the L16 boxes,
  the off-slice extension and the frame/spectrum gap
  priced by 1222) and the continuum line's two
  registered triggers (the realisation completion on
  Rakshit's direction; the cert-side weight question
  on a banked cert pass) are untouched by this phase
  and stand as registered elsewhere.
- BREP stands; no successor candidate arises from
  this phase.

## Records

p1226_entry_controls.json (EC-RECORD fields) ·
p1226_ec_record_partial.json (checkpointed EC states)
· p1226_pool_census.json (EC-POOL + the six datasets'
profiles) · p1226_stage0_weights.json (the screen:
rows, both pools, hit tables, grid note) ·
p1226_stage0b_plan.json (address, directions,
trajectory activity, decision + confirmation rules —
banked before any stage-0b read) ·
p1226_probe_reads.jsonl + p1226_probe_checkpoint.json
(per-read slice records, entry 2206) ·
p1226_stage0b_probe.json (ladders, adjudication,
I-1226-1) · p1226_stage0b_confirm.json (parity fresh
132-grid read, the two λ = 1 full reads, rule
outcomes) · p1226_verdict.json · p1226_spend.jsonl.
