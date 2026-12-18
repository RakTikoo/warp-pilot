# Phase 1053 — THE COVERING WRITE, PRICED: MEMO

Charged at ledger entry 2122. Registration:
`p1053_registration.md` (Amendment A1 on its face).
Verdict: `p1053_verdict.md` (**W3 — covering
fails**). Pricing record: `p1053_pricing.json`.
Stage records: `p1053_stage0.json`,
`p1053_stageA.json` (+ `p1053_stageA_partial.json`,
`p1053_stageA_preA1.json`), `p1053_stageB.json`.
Banked constructed specs: `p1053_spec_ZONE-G.json`,
`p1053_spec_ZONE-D.json` (both carry the covering
writes at zero jets — stage A banked no jet motion).

## Entry controls (stage 0; all PASS)

- **EC-A** — production jet maxima recomputed from
  982's carried member spec equal the 1049 probe's
  `unit_production_max` fields at diff 0.0. The
  table (the stage-A caps): σ (j0 1.3536e-3,
  j1 10.7733, j2 10557.96); da (3.44261, 0.478916,
  191339.43); dm (0.665340, 0.492027, 36937.14);
  dS (3.5457e-4, 5.52677, 4182.40).
- **EC-B** — the probe through its own path: the
  baseline reads (4 Type-I dirs, min finite margin
  −1.1675464307112841e-11) and the banked first
  step reads (26 Type-I dirs, −1349.543066870509),
  both digit-exact. (The charge's compressed
  phrase spans this pair, as noted in the
  registration.)
- **EC-C** — SEG-A baseline through `that_mp987`:
  floor_finite −2.0550425800493626, floor_m
  −0.6061690387668983, 38 undefined cell-legs;
  SEG-B: −1.4559023672740583, 0 undefined. Both
  exact against 1049's records.

Zone baselines (this phase's reads): ZONE-G
(thin_sec row [2.65, 2.66], 10 cells): floor_finite
−1.139584316949514e-21 (D leg), floor_proper −inf,
10 undefined m-legs, 0 certified. ZONE-D (SEG-B's
16 cells): floor −1.4559023672740583 (D leg;
m −0.37299550473583537), 0 undefined. The jets-0
covering states read identically to the member-only
states (zero jets are inert — a consistency check),
and the f64 surrogate at jets-0 agrees with the
true floors to 5e-17 (ZONE-G) / 3.5e-13 (ZONE-D)
absolute.

## Stage A — method and trajectory

Per zone: 12 covering jets (4 profiles × j0/j1/j2),
caps at the EC-A maxima (rung mult = 1); the f64
surrogate certificate proposes LP steps (successive
linearisation; phase 1 = decidability rows while
any cell-leg is undefined, phase 2 = cell-leg floor
rows; sentinel rows excluded and counted); the true
certificate disposes every acceptance
lexicographically (undefined legs, then floor).
Trust radii {0.25, 0.0625, 0.015625}, ×0.25 on
rejection; ρ collapse closes the rung; the ladder
climbs only if the cap binds at closure.

**ZONE-G** ran phase 1 throughout. Pre-A1 run
(incident I-1053-1, below): true D floors
−5964.24 / −334.43 / −20.30 at the three radii,
nothing accepted. A1 run (no-trade guards on the
defined D rows): LP t* identical to all digits
(3.5552117940436507 / 0.8888029485073277 /
0.22220073712324667 — the guards were not binding
in the linearisation), true floors **−13575.29 /
−634.47 / −36.71**, nothing accepted, 10 undefined
legs at every trial, surrogate finite-sample count
at the trial states 12 / 10 / 10 of 63. Rung
closed: ρ collapsed; jets at cap: none; cap binds:
false; ladder moot.

**ZONE-D** ran phase 2 throughout (its rows are
all defined; A1 does not touch phase 2, so its
first run stands): LP t* −0.34723 / −0.36563 /
−0.37115; true floors **−23805019.81 /
−73678.97 / −419.28**, nothing accepted; undefined
legs 0 / 6 / 14 along the trials (the steps damage
even the m leg's decidability at the larger
radii). Rung closed identically: ρ collapsed, no
jet at cap, cap does not bind, ladder moot.

**Spillover:** SEG-A's remaining 40 cells read at
ZONE-G's final state reproduce the baseline
(−2.0550425800493626; 28 undefined legs — with the
zone's 10, EC-C's 38), as they must at jets-0.

Anatomy, at the strength the reads support. The
certificate's floor is sampled − B; at both zones
B is the binding term, and B is a *variation* bound
over the cell — it answers the jets' effect on the
margin functions' DERIVATIVES across the whole
cell, not at a point. A covering write at
production jet scale changes those derivatives at
O(1) across its support; the FD linearisation
(h = 1e-6 × unit) sees the local slope faithfully
and the LP spends it, but the true B at step sizes
ρ ≥ 0.015625 of cap answers 1–7 orders of magnitude
beyond the linear prediction, at both addresses,
in both phases, with and without the no-trade
guards. This is 1049 Part A's SEG-B measurement
(a ρ = 0.0625 step costing 157 of floor) extended
to the covering construction and to the gap
address, where it takes the specific form: the D
floor is a near-vacuum quantity (B_D ~ 1e-21) that
any margin-chasing motion destroys, while the m
legs' decidability — the thing phase 1 exists to
buy — never improves on a true read. The covering
idea's point-level evidence (1049's probe) is not
contradicted; what fails is steering the
*neighbourhood variation* with this solve genus.

## Stage B — the source-image solve

990's stage-R pipeline verbatim in form, with the
constructed builder substituted (B = build980 of
the banked spec; BNS = the same minus σ-profile
writes; p990_lib's cached member globals set to
these builders so every internal route uses them —
the substitution is the stage's only deviation
from 990's wiring, and it is the charge's own
instruction: the read is at the new addresses).
p990 CTR deltas bridged into this phase's spend
file as screens_direct after every radius (3,955
screens total).

- **2.655765: IN-M (joint solve).** T_req at
  β = 0: T_scale 3.3246e-11, Type-I (mp margins
  nec/wec −2.30e-11, sec −5.63e-11 — dust-scale,
  as at the gap). Combined span: rank 10, dist
  0.0, not out. ξ floors 3.52e-11 (ξ = 1/6) and
  2.06e-11 (ξ = 1) vs bar_in 1e-15 — ξ alone does
  not close at the absolute bar; the joint solve
  closes at 7.6255e-16 (ξ = 1, Proca m = 0.5).
  Decomposition: χ iu maxabs 2.886e-9, σ 2.883e-9,
  ξ 2.405e-12, minimal scalar 5.1e-14, Proca and
  Dirac exactly zero.
- **4.69: IN-M (ξ-scalar alone).** T_scale
  4.7235; combined span rank 10, dist 0.0;
  ξ = 1 closes at 3.3654e-16 vs bar_in 4.7235e-10
  (ξ = 1/6: 6.6613e-16, also under bar).

Scope of the stage-B claim, exactly: pointwise
1-jet image membership at β = 0 at the two
centres, for the BANKED states — whose covering
jets are zero. An active covering write at
production jets would move T_req at its centre by
production-scale amounts; its sourceability is
not measured here (priced in the verdict as a
~4,000-screen un-run read, per the registration's
binding of stage B to the banked state).

## Incidents

- **I-1053-1 / Amendment A1** — the first stage-A
  run's phase-1 LP posed only the finite
  sample-margin rows and dropped the defined
  cell-leg rows (ZONE-G's D rows), contrary to
  the registration's per-leg no-trade rule; its
  trials priced an unregistered objective.
  Repaired by A1 (registered before the amended
  run): phase 1 carries every defined cell-leg
  row as a hard no-trade guard. ZONE-G re-run
  from jets-0; the pre-A1 record is archived
  (`p1053_stageA_preA1.json`, and as
  `pre_A1_ZONE-G` in the partial). The repair did
  not change the outcome: the guards were not
  binding in the linearisation (LP t* identical),
  and the true reads rejected every step again —
  the incident is therefore evidence about the
  linearisation's validity radius, not a
  confound of the verdict. ZONE-D (phase 2
  throughout) was not re-run.

## Spend

Append-only file `p1053_spend.jsonl`, mirrored
after every stage and every true read; the guard
read the cumulative file inside every iteration
loop and before every sweep. Final cumulative:
screens 4,941, refined 4,872 — **9,813 / 30,000**,
within cap at every mirror. By stage: stage 0
930; stage A pre-A1 run 3,220; stage A A1 re-run +
spillover 1,708; stage B 3,955 (bridged).
