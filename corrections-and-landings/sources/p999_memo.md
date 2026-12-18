# Phase 999 — The Jet-Carrying Build Form

**Verdict: D2 — the form is bounded at the doorway, in a
precisely scoped sense. The form itself VALIDATES in full
(it is not the failure); what is bounded is the realization
path from pointwise searches to a consistent jet field at
the registered mesh — the threading obstruction of
991/997, measured at the doorway floor. No member banks;
no Gate-69 re-entry. Pointwise feasibility at the floor
stands and is not re-litigated.**

Charge: entry 2058 (successor to 985's D2). Host: 982's
member (943's member + 376 HD writes). Floor F = 1e-08,
design target F_t = 5e-08. Deciding routes: sound routes
only — the true adapted frame (p998_lib / 985's
that_mp985 lineage) for wrapped-point Type-I/D3 reads;
that_mp987 for margin/SET reads; that_mp962/that_mp980
retired throughout.

Spend (one append-only file, `p999_spend.jsonl`,
mirrored after every stage; in-run cap guard implemented
first): **0 / 200 audits, 75,270 / 200,000 screens,
12 / 20,000 refined; certificate governor 0 / 15,500**
(the certificate never ran — no zone reached it).

DESK: NO DATA CONTACT.

---

## 1. The construction (registered before designing)

**Jet-native quintic Hermite carriers** (registration:
`p999_registration.md` + `p999_registration.json`, written
before any design). Per profile (da, dm, dS, sigma) the
perturbation is a C² piecewise-quintic Hermite function on
a node mesh; the stored design data are the perturbation
jets (v, d1, d2) at every node. State = 980's validated
analytic background builder + Hermite fields, read through
carriers with the standard eval interface, so every
inherited deciding route works unchanged. Exactness
claim: the representation's derivatives ARE the design's
derivatives everywhere — each piece is a polynomial whose
jets are its derivatives in closed form; at a node the
jets equal the stored nodal jets exactly; outside the
mesh the perturbation is identically zero with zero-jet
boundary nodes (C² join). Design space: the 11-key pert
space per free node (dS value pert ≡ 0), inside
FULL_BOUNDS.

## 2. Validation — ALL PASS (`p999_validation.json`)

- **EC-999-0 identity:** Builder999 with no fields
  reproduces the background's 12 jets at diff 0.0, at
  σ = 0 and at wrapped points.
- **EC-999-A1 node exactness: 0.0** (after an exact-node
  fast path removed a 7.1e-15 h-factor roundtrip — the
  same mathematics with the rounding removed).
- **EC-999-A2 self-consistency: 3.14e-11** against a
  1e-8 bar, vs an independent power-basis mp route
  (per-interval 6×6 systems at dps 50).
- **EC-999-A3 convergence** (subject: 982's doorway
  sigma write, width 0.0008, max |d2| = 267,122): max
  d2 error strictly decreasing over mesh halvings
  w/4 → w/64 (81,053 → 20,675 → 3,521 → 1,314 → 69.4;
  total reduction 1,168×; final halving ratio 18.94);
  pointwise errors at six fixed radii each fall ≥ 100×
  to h = w/128 (e.g. offset 0.955: 9.12e4 → 1.66).
  **Incident I-999-1:** A3's first-posed form (ratio ≥ 8
  on each named halving) FAILED on the raw ratios
  (3.92 / 5.87 / 2.68 / 18.94) because the max error
  chases this subject's edge boundary layer (argmax at
  t-offset ≈ +0.955 of the half-support at every mesh);
  the criterion was amended (registration amendment
  A-999-1, recorded before any design was posed) to
  test the same property — convergent approximation
  error, not structural non-carrying — in a
  layer-insensitive form. All raw ratios are retained
  above and in the validation record.
- **EC-999-B march reproduction: EXACT.** Single-node
  Hermite states reproduce 985's banked march margins
  at relative diff **0.0** at all three test radii
  (C1-worst r = 4.272: 1.426658098881224e-07; C1-core
  r = 4.282: 135.63635847879596; C2-worst r = 4.6645:
  4.1575835767999353e-07); the deciding route is clean
  at each; the true-frame point read at θ = π is
  Type-I with min margin ≥ F_t at all three.

**The representation disease that killed 980's port
(spline interpolant jets erring by up to 5.45e04 in d2)
and 985's bump fits does not exist in this form. This
is a permanent instrument result of the phase.**

## 3. The doorway design — the stall and its anatomy

Mesh: 57 nodes (supports C1 [4.252, 4.327], C2 [4.652,
4.7145] at 0.0025, from the reproduced background scan:
clusters [4.2695, 4.3105] and [4.6695, 4.698], exactly
985's), 53 free. Guide field: 985's banked march perts
at march nodes, searched perts at extension nodes.

**Incident I-999-2 (banked-data loss):** 985's C2 march
sidecar on disk holds only 8 of its 16 radii — the
complete v4 march's bank was overwritten by the later
v4.1-shrink run, itself interrupted at 4.682.
Feasibility at the missing radii is attested by 985's
run logs and memo. In 999: r = 4.6845 was re-searched
(pin, margin_C 1.322e+02, banked in
`p999_march_doorway_completion.json`); the remaining
radii were initialised by constant continuation of the
nearest banked pert (a guide initialisation only — the
acceptance read is the arbiter). A per-radius searched
completion was attempted first and abandoned when its
second radius ground in a DE search (the warm start did
not thread that branch).

**The guide field's dense worst is −5.3074e6** at
(β = 0, r = 4.7025, dir 21) — the Hermite blend between
node 4.702 (extreme march pert: da = (6.0, 2.93, 90.0),
sigma = (−1.5, 3.14, −90.0), pointwise margin +132) and
node 4.7045 (zero pert, background-feasible) explodes
mid-interval: total a2 = −5.53e6 at r = 4.7025, driven
by the (value jump)/h² blend terms. **The march perts
branch-hop (991's anatomy): consecutive nodes carry
jets of different feasible branches, and no interpolant
through jagged nodal data stays feasible between
nodes.** At the nodes themselves every margin is
≥ 1.43e-07 (C1) / ≥ 4.16e-07 (C2) — the failure is
entirely between nodes, the exact mirror of 985's
finding in a form whose jets are exact by construction.

**The repair campaign (all banked in
`p999_design_doorway.json`):** the sequential
constraint-repair loop (dense sampling at 0.00125 in
supports + quarter points × DIRS_C × {0, 0.1363, 1.0};
active-set linearised margin constraints through the
exact Hermite basis Jacobian) was run in four solver
variants, each change diagnosed and recorded as
incident I-999-3:

- v1 (per-comp trust caps): the worst never moved —
  the caps (0.35 × scale) needed ~340 rounds to drag
  da0 = 6.0 home; and its rhs cap (1e-05) truncated
  the ask at deep violations to nothing (measured:
  the worst sample needs +5.3e6 of margin).
- v2.1 (uncapped rhs, global line search on true
  reads): −5.31e6 → −7.18e5 in one round (α = 2.0).
- v2.3 (+ minimax inner reweighting): → −9.45e4 →
  −6.25e4, then flattening (~1.5×/round); nodal jets
  driven into the FULL_BOUNDS walls (da2 +90,
  dsg2 ±90 node-to-node, ds2 −200).
- v2.4 (row normalisation + guide anchor): from the
  guide, round 0 α = 4.0 → −9.73e4.
- Guide smoothing (I-999-4: per-node blends toward
  same-support neighbour averages, largest blend
  keeping the node's own margin ≥ F_t; 31 node-blends
  accepted): the smoothed guide starts at −9.67e4
  (55× better than the raw guide) — and v2.4 stalls
  there too: round 1 α = 1.0 → −6.94e4 (active-set
  read), full dense worst unmoved at −9.6689e4
  (β = 1.0, r = 4.29575, dir 31).

**Plateau: every variant stalls with dense worst in
[−1.6e5, −6.9e4] — nine orders of magnitude short of
the +5e-8 design target.** Binding samples sit at
interval midpoints/quarter points in both clusters
(4.7025, 4.70325, 4.68075, 4.29575). An
isolated-interval diagnostic (I-999-5: free one
interval's two end nodes, 60 linearised iterations)
was attempted and timed out at 40 min without
completing its first interval — itself a cost datum:
the FD-gradient machinery runs ~5 s per gradient in
this harness, so block-coordinate solves at this
mesh are expensive (priced below).

The other four zones were not designed: their
registered backgrounds build on the doorway's writes,
and the doorway did not carry. The certificate,
assembly, and E2 tracking did not run (no state to
certify; E2 on a non-carrying design is not
information for the record).

## 4. What is bounded, and what is not

**Bounded:** the realization path *pointwise search →
nodal guide → sequential repair* in the jet-carrying
form at the registered 0.0025 doorway mesh. The
obstruction is named and measured: the feasible jet
field at the doorway floor is not reachable from
branch-hopping pointwise searches by local repair —
the nodal data must be threaded (mutually consistent
as one function's jets) at construction, and neither
the march (985), nor constant continuation, nor
neighbour-averaging under a pointwise floor, nor four
linearised-repair variants produce or recover a
threaded field at this mesh.

**Not bounded:** (a) the floor F = 1e-08 itself —
pointwise feasibility is established (985; re-verified
here at diff 0.0) and is NOT re-litigated; (b) the
Hermite form as a representation — it validates in
full (§2) and stands as the programme's jet-exact
build form; (c) the doorway zone under a threaded
construction (a proximity-objective march, or a
collocation solve of 997's genus posed on the zone);
(d) any other zone.

This is 985's D2 one level deeper: there the bump
map's near-null space was the wall; here the form is
exact and the wall is the guide's inconsistency —
the same threading obstruction 991 measured at the
past-c front and 997 is charged with at the anchor.
The doorway and the front are the same problem.

## 5. Priced reopenings

1. **Proximity-threaded guide march** (the direct
   attack): march the doorway radii in order with an
   objective that is margin-feasibility first and
   ||pert − pert_prev||² second (lexicographic via a
   bounded feasibility term), DIRS_SUB screening with
   full verifies per radius. Est. ~7k screens for the
   guide + the v2.4 repair (~15k screens). If the
   threaded guide's dense worst starts ≳ −1e2, the
   repair's local linearisation is trustworthy and
   the zone is expected to carry.
2. **Analytic-gradient block-coordinate sweeps:**
   replace FD jet gradients (~5 s each) with the
   analytic Jacobian through derivs_from_jets985's
   chain (~25× cheaper), then sweep intervals
   Gauss–Seidel-style. Est. ~20k screens + the
   Jacobian build (a work item, ~1 session).
3. **Mesh study:** guides at h = 0.005 / 0.01 (blend
   terms fall as 1/h²; the margin-variation scale in
   the clusters is ~0.01 per 987's certificate
   tightness) — a scoping read on whether the floor
   is a fine-mesh phenomenon. Est. ~10k screens.

## 6. Incidents

- I-999-1: EC-999-A3 criterion amended after its
  first form failed on the subject's boundary layer
  (amendment A-999-1; §2).
- I-999-2: 985's C2 march sidecar incomplete on disk
  (8/16 radii); completion handled in-phase (§3).
- I-999-3: the repair loop's four solver variants,
  each change diagnosed from measured reads (rhs
  cap; trust caps; bound saturation; row scaling).
- I-999-4: guide smoothing (31 blends accepted;
  insufficient — the branch structure is stiffer
  than neighbour-averaging under a pointwise floor).
- I-999-5: isolated-interval diagnostic timed out
  (FD-gradient cost ~5 s/gradient in this harness).
- Two VM restarts killed the zone driver mid-round;
  both resumes were clean from banked records (no
  deciding read lost; rounds re-sampled identically).

## 7. Files

- `work/p999_lib.py` — the form (HermiteField,
  Carrier999, Builder999, spend guard first).
- `work/p999_registration.md`,
  `results/p999_registration.json` — the
  registration + amendment A-999-1.
- `work/p999_stage0.py`, `results/p999_stage0.json`;
  `work/p999_validate.py`,
  `results/p999_validation.json` — validation.
- `work/p999_zone.py` (the design loop, all
  variants), `results/p999_design_doorway.json`
  (clusters, guide provenance, smoothing history,
  all repair trajectories: rounds_v1 / rounds_v23 /
  rounds_v24 / rounds), `results/p999_guide_doorway.json`,
  `results/p999_march_doorway_completion.json`,
  `results/p999_zone_doorway.log`.
- `work/p999_cert.py`, `work/p999_e2.py` — written,
  not run (no carrying state).
- `work/p999_interval_test.py` — the I-999-5
  diagnostic (timed out; retained).
- `results/p999_spend.jsonl` — the append-only
  spend mirror. NO ledger append (absolute).
