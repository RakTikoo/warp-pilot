# Phase 1049 — THE CONTINUUM-FIRST DESIGN, STAGE 0: MEMO

Charged at ledger entry 2118. Registration:
`p1049_registration.md`. Verdict: `p1049_verdict.md`
(**C2 — the mechanism does not move**). Design spec:
`p1049_design_spec.md`. Trajectory record:
`p1049_partA.json`; probe record: `p1049_probe.json`;
stage-0 record: `p1049_stage0.json` (banked by the
original coordinator; not re-run).

## Recovery note (incident I-1049-1)

The original coordinator died reportless after completing
stage 0 only. This recovery ran Parts A and B from the
banked stage-0 state (`p1049_stage0.json`, all entry
controls PASS, spend 899) without re-running any stage-0
control, continuing the same append-only spend file and
cap guard. Total phase spend: **5,474 / 30,000**
(screens + refined; stage 0: 899; Part A baselines and
motions: 4,452; the A2(ii) probe including its crashed
attempts: 123).

## Entry controls (banked at stage 0; relied on, not re-run)

- EC-1 the recount: 0 decided-bad over all 1,627 radii at
  β = 0.1363 and β = 1.0.
- EC-2 the comb count: 3,122 banked − 20 acquitted =
  **3,102 standing**, matching exact.
- EC-3 the certificate at the named cell (thin_sec,
  r ∈ [2.63, 2.64], θ ∈ [4π/10, 5π/10]): digit-exact
  against 987's bank (all diffs 0.0; m floor
  −0.6061690388863819, D B 2.0550425891709394, both legs
  uncertified as banked).
- EC-4 builder equivalence: jets diff 0.0 at
  r ∈ {2.64, 2.655765, 4.69, 12.5}.
- A2(i) liveness probe (run at stage 0): centre points
  (r = 2.64, 4.69) move under perturbation of their own
  writes; the comb address 2.655765 and the off-centre
  point 4.655 are invariant at diff 0.0 (f64 and, for
  2.655765, mp) — the support rule is exact and the
  instrument discriminates.

## Part A baselines (this phase's reads, sound route)

- SEG-A (thin_sec, r ∈ [2.63, 2.68], 50 cells): 0
  certified, 38 undefined cell-legs, floor_finite
  **−2.0550425800493626** (D leg; m-leg finite floor
  −0.6061690387668983), floor_proper −inf.
- SEG-B (doorway, r ∈ [4.62, 4.76], 16 cells): 0
  certified, 0 undefined cell-legs, floor_finite
  **−1.4559023672740583** (D leg; m-leg finite floor
  −0.37299550473583537), floor_proper the same.
- Against 987's banked stage-1 records: SEG-B exact
  (max diffs 0.0 / 0.0). SEG-A: no pattern mismatches,
  max |Δsampled| 1.25e-35, max |ΔB| 9.12e-9 — incident
  I-1049-2 below. All Part A deciding comparisons use
  this phase's own baseline reads as the reference, so
  the trajectories are internally consistent regardless.

## Part A — SEG-A (the gapped lattice): the motion

Variables: 60 registered (5 centres × 4 profiles ×
(j0, j1, j2)); **57 pruned** under the registered
leverage rule. The only live coordinates over the whole
50-cell segment are the j0's of three profiles at centre
2.64 (writes 188, 248, 368): every other band write has
no segment sample point inside its support (the needles'
half-width is 2e-4; the offset centres 2.6156185899,
2.6656185899, 2.6906185899 sit ≥ 6.2e-4 from the nearest
sample radius), and at the one touched sample row
(r = 2.64, x = 0) the j1/j2 monomials vanish. LP: 558
rows, 0 blind; t0 = −2.0550425800493626,
t* = −2.0550425800492715 (Δ = +9.1e-14 — solver dust,
see the note below).

True certificate reads of the LP's steps (the deciding
reads):
- ρ = 0.25 (δj0 ≈ −3.3e-07, −3.0e-07, −2.1e-07):
  floor_finite **−3.4523338098148915** (D leg), m-leg
  floor −0.36782708704780426, n_undefined 38.
  REJECTED.
- ρ = 0.0625: floor_finite **−2.348847078157694** (D
  leg), m-leg floor −0.58779260388336, n_undefined 38.
  REJECTED.

Both trials rejected at iteration 0; the segment closed
(the deterministic LP from the unaccepted state
reproduces itself). **The certified floor did not move
in the improving direction; no step was accepted.**
Anatomy: the motion trades the legs against each other
at the one row it can touch — the m floor improves by
+0.238 (ρ = 0.25) while the binding D floor worsens by
−1.397. The D floor at these cells is a pure variation
bound over a vacuum gap (sampled ~ 1e-25, so floor =
−B), and B responds to the neighbouring needle's j0 at
sensitivity ~ 5e6 per unit (ΔB_D = +1.397 for
|δj0| ≈ 3e-07): needle motion beside the gap only
raises the measured variation inside it. The comb rows
proper (r ∈ [2.65, 2.66], containing 2.655765) are
touched by no live variable at all.

## Part A — SEG-B (the covered address): the motion

Variables: 24 registered, 8 pruned, 16 live (the
doorway writes sit on the sample row r = 4.69; their
j2 jets are ~1e4 and live). LP: 288 rows, 0 blind;
t0 = −1.4559023672740583, t* = −1.455902367274044
(Δ = +1.4e-14). The binding rows are B-dominated
(D sampled ~ 1e-15 against B = 1.456; m floor −0.3730
with B = 0.3730) and carry essentially no gradient
leverage in the model.

True certificate reads:
- ρ = 0.25 (j2 steps to +1771, +648, +101 within the
  doorway's own jet range): floor_finite
  **−1726.7954338113586**, all 16 m cell-legs undefined
  (floor_m None), n_undefined 0 → 16. REJECTED.
- ρ = 0.0625 (j2 steps ~1.6e2–4.4e2): floor_finite
  **−158.98059491087952** (m leg), D floor
  −4.6598728249690575, n_undefined 0. REJECTED.

Both trials rejected at iteration 0; the segment
closed. **The certified floor did not move in the
improving direction; no step was accepted.** Anatomy:
coverage is not the binding constraint here — the
floor is B, and B's response to jet motion at
production scales is violently nonlinear (a quarter-
scale step costs 1,725 of floor; a sixteenth-scale
step costs 157). The linearisation's validity radius
at the doorway sits far below the smallest registered
ρ; successive linearisation over the jets cannot steer
a variation bound. The floor must be imposed inside
the construction solve, not steered afterwards.

**Note on the confirmation-trial clause (both
segments).** The registration prescribes exactly one
confirmation trial when the LP predicts no improvement
(t* ≤ t0). Here t* exceeded t0 by 9.1e-14 (SEG-A) and
1.4e-14 (SEG-B) — at the LP solver's arithmetic noise
level, not a prediction of improvement in any usable
sense. The runs therefore took the trial branch and
read the LP's own steps at BOTH registered radii on
true certificates: strictly more deciding evidence
than the clause's single confirmation trial, and the
segments' verdicts rest on those true reads, not on
the linearisation. Recorded here so the reading is on
the face.

## A2(ii) — the coverage pricing probe (diagnostic, f64)

A 4-profile write set centred on the comb address
2.655765 (width 0.0002, jets from 0), maximising the
min f64 EC margin over the 26 audit directions at
β = 1 over the 12 new jets (FD/LP, ≤ 20 iterations;
jet steps normalised by the member's production maxima
per profile/component).

- **Incident I-1049-3 (repair, disclosed).** The
  registered objective is undefined at its own start
  point in f64: at the baseline address 22 of 26
  directions are non-Type-I (margins and ρ NaN); only
  dirs {8, 9, 13, 17} are decidable (min finite margin
  −1.1675464307112841e-11). The probe was repaired to
  the phase's lexicographic form — (n Type-I
  directions, then min finite margin) — with non-finite
  entries as sentinel rows (excluded from the LP) and
  classification-flipping FD responses as blind
  gradients. Two crashed attempts preceded the repaired
  run (the NaN objective; then NaN FD gradients);
  their charges stand in the cumulative spend file
  (the tracker is file-backed; the probe's total
  across all attempts is 123 screens, 0 refined).
- Result: iteration 1 already makes **all 26
  directions Type-I** (min margin then −1349.5 — the
  address becomes decidable before it becomes
  positive); the margin crosses zero between
  iterations 4 (−105.8) and 5 (**+47.39**), at
  accumulated jets of ~0.75–2.75× the member's
  production maxima in the j2 channels (σ j2 −2.90e4
  vs unit 1.06e4; dm j2 −1.02e5 vs 3.69e4; da j2
  −1.44e5 vs 1.91e5); the run ends at iteration 16
  accepted, min margin **+303.88893019545077**, 26/26
  Type-I, final jets 1.4–6.8× production maxima.
- Pricing statement (the probe's exact strength):
  support AT a comb address buys decidability
  immediately and a positive POINT margin at jet
  scales of order the production range (within ~3×
  at the zero crossing, in an unconstrained
  maximisation). The probe reads the exact address
  only: the neighbourhood variation (the certificate's
  B) and the source-image solve (990's screen /
  972's Tier B form) are NOT priced, and production
  jets must pass the latter. Per the registration,
  the probe prices support, not jets.

## Incidents

- **I-1049-1** — the original coordinator died
  reportless after stage 0; this recovery executed
  Parts A/B from the banked stage-0 state (see the
  recovery note). No stage-0 control was re-run; no
  banked read was repeated except the segments'
  baseline certificate reads, which Part A requires as
  its own reference.
- **I-1049-2** — the SEG-A baseline read differs from
  987's banked stage-1 record at max |ΔB| = 9.12e-9
  (rel ~ 4.4e-9 on the binding D cell; max
  |Δsampled| 1.25e-35; no pattern mismatches; SEG-B
  exact). EC-3 reproduced its named cell digit-exact
  through the same route at stage 0, so the route is
  sound; the cause of the residual 1e-8-level B
  difference in the thin_sec window is not determined
  (candidates: 987 stage-1's cache discipline across
  builder states — the hazard the registration's
  cache rule guards against — or an mp iterative-path
  dependence in the banked run). It touches no deciding
  comparison in this phase: every Part A verdict
  compares this phase's own baseline against its own
  trial reads through the identical route and cache
  discipline.
- **I-1049-3** — the A2(ii) probe's registered
  objective is NaN at its start point in f64; repaired
  as recorded above, with two crashed attempts whose
  charges stand in the cumulative file.

## Spend

Append-only file `p1049_spend.jsonl`, mirrored after
every stage and every Part A iteration; the guard read
the cumulative file inside every iteration loop and
before every sweep it guards. Final cumulative:
audits 0, screens 990, refined 4,484 — **5,474 /
30,000**, within cap at every mirror.
