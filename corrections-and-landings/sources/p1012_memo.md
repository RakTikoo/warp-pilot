# Phase 1012 — The Proximity-Threaded Guide: memo

Charge: ledger entry 2071, phase 999's priced reopening (1).
Form: 999's validated jet-native quintic Hermite form on 982's
host, 57-node doorway mesh (53 free), clusters C1 [4.2695,
4.3105] and C2 [4.6695, 4.698], floor F = 1e-08, design target
F_t = 5e-08, guard 2e-08. Registration:
`work/p1012_registration.md` (registered before designing),
with amendments A-1012-1 and A-1012-2 recorded on its face.

## Verdict: D2 — THE THREADING IS BOUNDED AT THE DOORWAY

Both D2 components are present and measured: the threaded
branches die at four named transition addresses (below), and
the v2.4 repair from the threaded guide plateaus at dense
worst **−4.5591e4**, against 999's plateau band
[−1.6e5, −6.9e4] from its raw guide — the same regime, ~9.1e11
short of the +5e-8 target in margin value. The sampled
acceptance fails (473 decided-bad of 66,465 samples, all
non-Type-I flags, 0 below-floor margins, 0 unadjudicated);
carries_sampled = False; the certificate was not run (its
governor is untouched: 0 of 15,500 refined).

What threading bought, measured: the guide's dense worst
improved 6.8× over 999's raw guide (−7.85e5 vs −5.3074e6),
the march held single branches across both cluster cores
with fat margins (below), and every node-level failure of
the march is a Φ-band graze, never a margin failure. What it
did not buy: the transitions. A carried branch's jets are
bound-saturated while the boundary condition is the zero
jet, and at this mesh spacing (h = 0.0025) no feasible nodal
data grades the step — the Hermite second derivative across
the switch interval inherits Δjet/h² terms of order
1e5–1e6, and neither the two-anchor smoothing (0 accepted
updates in both C2 chains) nor the LP repair found a way
through.

## Stage 0 — entry controls (all pass)

- Node exactness of the Hermite form: 0.0. No-field
  identity: 0.0.
- EC-999-B at r = 4.272: reproduced 1.426658098881224e-07,
  diff 0.0; feasible; true-frame pass.
- 985 feasibility at r = 4.282: margin reproduced
  135.63635847879596, diff 0.0 — but see I-1012-1.
- 985 feasibility at r = 4.6645: reproduced
  4.1575835767999353e-07, diff 0.0; feasible; true-frame
  pass.
- Spend: 16 screens, 12 refined.

**Incident I-1012-1.** 985's banked pert at r = 4.282 (and
the same wall pattern at 4.297, 4.682, 4.6845) violates the
registered Φ side condition: dsg0 = −1.5 gives
Φ = e^{2σ} = 0.0498, outside [0.30, 3.90]; its margins
reproduce exactly, so 985's record stands as a margin
record, but its perts are not feasible points of the
registered predicate. Disposition (registered): 985's
perts enter 1012 as solver seeds only; the 1012 predicate
(margins at F_t at β ∈ {0, 0.1363, 1}, no non-Type-I,
target_ok, u < 0.98, plus true-frame confirmation) decides.

## Stage 1 — the proximity-threaded march

Method (registered): per chain (C1, C2) and direction
(forward, backward), each node's pert minimises the
COMP_SCALE-scaled squared distance to its predecessor's
pert among full-verified feasible perts (solver tiers:
anchor verify → proximity NM from the anchor → proximity
NM from 985's banked seed → 985's Phase-A search +
proximity NM). Cluster entries seed from 985's banked
pert. Then two-anchor Gauss–Seidel smoothing (accept only
if full-verified feasible AND chain cost strictly
decreases, ≤ 4 sweeps), dense reads of all four candidate
guides (raw and smoothed, both directions), winner by
dense worst, true-frame confirmation of the winner's
nodes.

### Where the branches hold

- **C1 forward core**: one jet family
  [da0 2.09, da1 2.99, da2 90, dm2 −56.5, ds1 −3,
  ds2 190, dsg0 0.68, dsg2 −82.4] is feasible at every
  node 4.2845–4.297 at step cost ≤ 2.6e-04, margins
  0.62–1.06 (4.297: 1.6e-03 after a 2.6e-04 nudge).
- **C2 backward core**: one jet family
  [da0 6.0, da1 −3.0, da2 90, dm0 −1.0, dm2 −82.9,
  ds1 3.0, ds2 −44.7, dsg0 −0.602, dsg2 −90] is feasible
  at every node 4.6545–4.6845 at step cost ≤ 1.95e-08,
  margins 22.0–22.7 — a single branch across the whole
  cluster, entered from the right.
- **C1 entry (forward)**: 4.277 at cost 3.3e-04
  (margin 1.33e-04), 4.2795 at cost 0.217 (margin
  6.16e-05) — the mild branch threads in cleanly.
- **C2 right side (forward)**: the saturated branch is
  feasible at every node 4.682–4.712 (margins
  0.17–6.70).

### Where the branches die (the D2 addresses)

1. **r = 4.2995 (C1, internal switch).** The C1 core
   family dies here. Forward replaces it at step cost
   **167.76** with a second branch [2.608, 1.2, 90,
   −2.361 dm1, −43.4 dm2, ds1 +3, ds2 200,
   dsg0 −0.427] (margin 1.73e-02), which then carries
   to the boundary at margins ~7.0. Backward cannot
   replace it at all: INFEASIBLE (below).
   Forward-guide dense cost: C1 span worst −2.906e5 at
   r = 4.298875 (β = 1).
2. **r = 4.682 (C2, internal switch).** The mild branch
   (4.6795's small pert, cost 0.205, margin 1.70e-03)
   dies here. Forward replaces it at step cost
   **9135.18** with the saturated branch [4.746, 2.84,
   90, dm1 −3, dm2 −15.2, ds1 3, ds2 −200,
   dsg0 −0.601] (margin 0.172, Φ = 0.3006).
   Forward-guide dense cost: C2 span worst −7.161e5 at
   r = 4.68075 (β = 1).
3. **The carried-side boundary links.** Forward C2 exit
   [4.712, 4.7145]: dense worst **−7.850e5** at
   r = 4.71325 (β = 1) — the guide's global worst.
   Forward C1 exit [4.3245, 4.327]: −2.231e5 at
   r = 4.325125 (β = 0). Backward mirrors: C2 entry
   [4.652, 4.6545]: −1.495e6; C1 entry [4.252, 4.2545]:
   −3.834e5. The clean sides read at background level
   (+1.4e-07 to +5.0e-07).
4. **r = 4.687–4.6895 (C2, backward entry).** The zero
   branch is feasible down to 4.692 (margins ~4.8e-07);
   the carried branch is feasible from 4.6845 leftward;
   between them the two nodes 4.687/4.6895 have no
   full-verified feasible pert in either march
   direction's search (below). Backward-guide dense
   worst −4.088e6 at r = 4.690125 (β = 0).

Mechanism: at a switch, the two adjacent nodal jets are
each node-feasible, but the interpolant is not, and the
march's own evidence says the gap is not a solver miss:
the two-anchor smoothing sweeps — whose only job is to
grade exactly these steps — accepted **0 updates in both
C2 chains** (start costs 18,832 forward / 33,936 backward,
unchanged) and 1 in backward C1; forward C1 improved
4751.28 → 3829.11 (6 updates) without moving its dense
worst. The smoothed guides' dense worsts are identical to
the raw guides' at the global worst for both directions.

### The four infeasible node records — all Φ grazes

At every node where the march failed its registered
predicate, the margin deficit is exactly 0.0; the sole
failing clause is Φ against the strict search band
[0.30, 3.90]:

| node | pass | margins (C / β0) | Φ | miss |
|---|---|---|---|---|
| 4.282 | fwd C1 | 6.45e-03 / 1.048 | 3.93012 | +0.77% over cap |
| 4.2995 | bwd C1 | 2.70e-02 / 9.699 | 0.299579 | −0.14% under floor |
| 4.687 | bwd C2 | 21.56 / 22.69 | 0.299975 | −0.008% under floor |
| 4.6895 | bwd C2 | 136.7 / 136.7 | 0.049787 | seed artefact (note) |

Note on 4.6895: its recorded least-infeasible candidate
is 985's extreme seed family; the carried branch's pert
was never seeded there because the backward march reaches
4.6895 before 4.687 — a search-order artefact, recorded
as such. Its neighbours (4.687's record, deficit
6.7e-04) show the branch itself grazes Φ there too.

All four graze values lie inside the **acceptance** band
[0.25, 4.0], and the winning guide's field Φ span over
[4.2, 4.9] is **[0.30050, 3.93401]** (min at
r = 4.683875, max at r = 4.28225): the threaded guide
satisfies the Φ acceptance clause outright. The strict
[0.30, 3.90] band is this phase's registered search
discipline; under it those four nodes are infeasible and
the guide carries their least-infeasible perts. Whether
the node predicate should be re-registered at the
acceptance band is a registration decision for the
parent, priced at zero compute in the successor list —
it is NOT applied retroactively here.

### Candidate guides (dense reads, 621 radii, β ∈ {0, 0.1363, 1})

- forward (winner): **−7.850346e5** at (β=1, r=4.71325,
  dir 31); forward_raw identical at the worst.
- backward: **−4.087685e6** at (β=0, r=4.690125,
  dir 39); backward_raw identical at the worst.
- True-frame confirmation: all 53 winning-guide node
  perts pass (point_mp985tf at θ=π, β ∈ {0.1363, 1}
  ≥ F_t; decided point clean at β=1). The tf
  confirmation reads margins only; Φ is not part of it.

## Stage 2 — the v2.4 repair from the threaded guide

999's best variant (row-normalised + minimax reweighting
+ guide anchor ν = 0.05), ≤ 16 rounds, stop at dense
worst ≥ F_t or 2 consecutive stalls. Trajectory (dense
worst at round open; α = accepted line-search step):

| round | dense worst | α | worst at |
|---|---|---|---|
| 0 | −785,035 | 0.5 | (1.0, 4.71325) |
| 1 | −433,767 | 4.0 | (1.0, 4.68075) |
| 2 | −103,598 | 0.5 | (1.0, 4.713875) |
| 3 | −76,856 | 0.5 | (1.0, 4.713875) |
| 4 | −47,726 | 0.25 | (1.0, 4.713875) |
| 5 | −45,627 | 0.12 | (0.0, 4.321375) |
| 6 | −45,591 | — (step lost to a service restart; the field re-read identically at round 7) |
| 7 | −45,591 | STALL (λ → 0.3) | (0.0, 4.321375) |
| 8 | −45,591 | STALL (λ → 0.9) → stop | (0.0, 4.321375) |

Final dense worst **−45,591.4** at (β=0, r=4.321375,
dir 7). The plateau's binding sample alternates between
the C2 exit interval (4.713875) and C1's right end
(4.321375) — the LP step trades one cliff against the
other, the same anatomy as 999's plateau, whose binding
samples sat at interval midpoints in both clusters.
Comparison: 999's four variants plateaued in
[−1.6e5, −6.9e4]; 1012 ends at −4.56e4, 1.5× past 999's
best, from a 6.8× better start. The plateau is a property
of the path (local LP repair of cliff data), not of the
guide's provenance.

**The repair breaks Φ.** v2.4's rows are margin
gradients only; the box clip is its only side control.
The repaired field's Φ span is [1.0, **20.2599**] (max at
r = 4.300625), outside the acceptance band [0.25, 4.0] —
independently of its margin failure. The guide itself
satisfies the band (above). Any successor repair must
carry Φ rows or a σ trust region.

### Sampled acceptance of the repaired field

985's form over [4.2, 4.9]: 66,465 samples, 473
adjudicated, **473 decided-bad, 0 below-floor, 0
unadjudicated**, thinnest None. All 473 bad are
non-Type-I flags (margin None), spread over all β
(0: 77, 0.1363: 79, 0.25: 58, 0.5: 59, 0.75: 59,
0.9: 59, 1.0: 82) and both clusters (C1: 261, C2: 212).
carries_sampled = False. Certificate: not run (the
charge runs it only on carrying); governor spend 0.

## Incidents

- **I-1012-1** (stage 0): 985's banked perts at the
  bound-saturated radii violate the Φ side condition
  (Φ = 0.0498 at 4.282) while reproducing their margins
  exactly. Banked perts demoted to seeds; see stage 0.
- **I-1012-2 / Amendment A-1012-1**: the first-posed
  proximity objective folded the side conditions into an
  additive +5 penalty that a runaway margin (135)
  swamps — the NM tiers were blind to the Φ violation
  the predicate decides on, and 4.282 was recorded
  INFEASIBLE on a Φ-violating pert. The penalty was
  amended to an equal-rank three-component feasibility
  deficit (margin / Φ-band / trapping) before any
  further node was solved under it; the one infeasible
  record it produced was invalidated and re-solved
  (its re-solve is the 4.282 graze above — margins
  feasible, Φ the sole failing clause). Feasible
  records banked before the amendment stand (their
  perts are full-verified under the predicate; the
  objective is a search device only).
- **Amendment A-1012-2** (operational): smoothing state
  banked per sweep and resumed after restarts; nodes
  equal to both anchors skipped without a solve; the
  raw pass guides dense-read as winner candidates
  alongside the smoothed ones (all four reads banked).
- **Service restarts** killed the march process twice
  and the zone process once. All decided data was
  recovered from the per-node / per-round banks; the
  only loss was round 6's unbanked repair step, re-run
  as rounds 7–8 (the stall pair). No verdict-relevant
  number rests on a restarted segment: the guide's
  dense worst was reproduced independently by the zone
  driver's round-0 read (−7.8503e5, identical), and the
  final field's round-7/8 reads reproduce −45,591.4
  exactly across the restart.

## Spend (caps 200 audits / 120,000 screens / 20,000
refined + certificate governor 15,500)

| stage | screens | refined |
|---|---|---|
| stage 0 (entry controls) | 16 | 12 |
| march (passes, smoothing, dense reads, tf) | 20,048 | 106 |
| guide anatomy | (in march file) | — |
| zone (repair + acceptance) | 66,014 | 473 |
| certificate | 0 | 0 |
| **cumulative** | **86,078** | **591** |

Audits: 0. Within all caps. (Final mirrored totals in
`p1012_spend.jsonl`.)

## Successor pricing (not run)

- **S1 — transition-graded construction**: refine the
  mesh 4–8× across the four transition intervals
  (4.298–4.301, 4.6795–4.6845, and both carried-side
  boundary links) and re-run the threaded march on the
  refined windows, so a branch switch is spread over
  several intervals instead of one. At this phase's
  measured march rates (full 53-node march = 20k
  screens), price ≈ 25–40k screens.
- **S2 — Φ-guarded repair**: v2.4 plus Φ-band rows (or a
  σ-jet trust region around the guide) so the repair
  cannot buy margins with Φ. One repair run at this
  phase's rates ≈ 66k screens.
- **S3 — registration decision (parent's, zero
  compute)**: whether the node predicate's Φ band
  should be the acceptance band [0.25, 4.0] rather than
  the held-inside [0.30, 3.90]. On this phase's record
  the change decides exactly four nodes, all of whose
  margins are feasible; it does not touch the dense
  transition failures, which are the binding bound.
- S1 + S2 combined ≈ 90–110k screens, plus the
  certificate governor (15,500 refined) if a field
  carries sampled. The remaining zones and the assembly
  toward a Gate-69 re-entry stay behind a carrying
  doorway and are not priced further here.

## Records

- `p1012_registration.json` — the registration.
- `p1012_stage0.json` — entry controls, I-1012-1.
- `p1012_march_doorway.json` — all four passes (per-node
  perts, costs, tiers, deficits), smoothing states and
  history, dense reads, tf confirmations.
- `p1012_guide_doorway.json` — the winning threaded
  guide (field record, dense read, all candidates'
  reads).
- `p1012_guide_anatomy.json` — per-region dense anatomy
  of both raw guides.
- `p1012_design_doorway.json` — the repaired field, the
  round trajectory, the sampled acceptance, Φ spans.
- `p1012_spend.jsonl` — the append-only spend record.
- `p1012_verdict.json` — this phase's verdict record.
