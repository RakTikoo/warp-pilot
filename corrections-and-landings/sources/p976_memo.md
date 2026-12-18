# Phase 976 — The MC Continuum Fit: Memo

## Verdict: D3 INCOMPLETE

No dense-clean candidate was produced. The FD battery
(FD-1..FD-7) never ran, and band_right was not attempted
(it stands behind a landed doorway, E-976-9 / E-964-8 —
stated exactly: not attempted). The phase incumbent
remains the SEED itself, tuple (6 pairs, 152 points,
441 dense, min_A 1.0). What the phase delivers is the
stall's anatomy, complete and priced: the doorway debt
is exactly three sample radii and two dense clusters,
feasible jets exist at every one of them, and every
realization mechanism tried in the wide basis
(w >= 0.04) failed with a distinct measured signature.
The obstruction is in the realization machinery, not
in the jet feasibility — so this is D3, not D2.

## Entry controls (all pass)

- EC-A: delegation read reproduced at diff 0.0
  (-3.0900938568023586e-05).
- EC-B: 961's banked doorway targets reproduced at
  max diff 0.0; all feasible.
- EC-C: seed window totals {beta0: 0, gate: 74,
  beta1: 78} match 964 exactly.
- EC-976-1: 964's banked spec, loaded AS A SPEC,
  reproduces the sample tuple (0, 0) through the spec
  route and the dense counts 6,656 (beta=0) / 6,734
  (beta=1) on the 0.0025 grid. 964 stage 1f's (3, 78)
  read was an artefact of its dict-keyed amplitude
  reconstruction, not of the spec.
- EC-976-2: the seed is dense-clean at beta=0 over
  [4.0, 5.1]; at beta=1 its dense debt is 441 points
  in two clusters inside the write's support.
- EC-976-3: the wide basis has 308 amplitudes
  (chi 99, da 99, dm 110, dS 0), min width exactly
  0.04; the marginal radii 4.0156185899 /
  5.0509739290 carry exactly zero jet-design rows
  (the freeze holds by construction).

## The incumbent's anatomy (stage 2b, on the seed)

Sample debt — exactly three zone radii, all clean at
beta=0:
- 4.2906185899: 26 bad at gate, 26 at beta=1
- 4.3009739290: 26 bad at gate, 26 at beta=1
- 4.6906185899: 22 bad at gate, 26 at beta=1

Dense debt (0.0025 grid, beta=1; beta=0 is 0):
441 bad points over 17 radii in two clusters:
- [4.2775, 4.3025]: 286 points (the doorway centre's
  skirt; worst min_q -13.58 at r = 4.3000)
- [4.6775, 4.6900]: 155 points (worst min_q
  -1204.39 at r = 4.6875 — between samples the seed's
  own D3 quotient plunges: at the sample radius
  4.6906185899 q is -2.3e-12 at stress scale 9.1e-06,
  a near-vacuum knife edge; 0.003 away the quotient
  is -1.2e3)

Cone: min_A 1.0, min (1+chi) 1.0, max 2m/r 1.47e-04
(the seed carries no write). At 4.2906185899 the
seed's q_min is -5.63e-04 (hinge 56.6, dq/djet
<= 4.5e-3): the debt is shallow in q but the point is
non-Type-I in all 26 directions at both moving
speeds.

## The fit campaign: five mechanisms, five signatures

1. Hinge fit from the registered warm start (the LS
   projection of 964's banked field; projection wrms
   0.70, its own tuple (133, 3408, 15341, min_A
   0.307)), capped hinges + jac scaling: chunk 1
   banked (133, 3313, 14808, -0.432); chunks 2-3
   returned endpoints WORSE in the leading component
   (135 pairs). The projection is a smear of a jagged
   field, violated at moderate depth nearly
   everywhere; the solver trades violations.
2. Hinge fit from the seed, same hygiene: returned
   the start point unchanged — step norm 0.00e+00 at
   iteration 1 with first-order optimality 4.97e+08
   (verbose read on record).
3. Hinge fit from the seed in 964 stage 1d's exact
   configuration (uncapped hinges, unit scaling,
   ridge 0.02): endpoints (163, 4133, 19689,
   min_A -6.4) and (167, 4210, 19831, -6.8) at solver
   cost ~4e12 — the raw deep gradients make the
   linearized model worthless at trust-region step
   lengths.
4. The same plus a per-chunk amplitude trust box
   (half-widths at half the banked spec's per-profile
   maxima): chunk 1 endpoint (148, 3823, 17349,
   min_A -0.81) at solver cost 2.4e17 — even
   box-sized steps swing residuals by ~1e8; the
   landscape mixes stress scales 9e-6..0.62 and jet
   leverages 1e-2..1e3.
5. Continuation by least squares, three forms:
   (a) global target fit to 961's banked targets
       (stage 1b): the wide basis cannot represent
       the jagged per-radius targets (scaled zone
       residual mean 1.05, max 16.4) and the cone
       rows lost the penalty fight (min_A -10.97).
   (b) retarget + hold-row LS (stage 1c): score-2.0
       retargets landed at all three bad radii every
       round; eight rounds of hold-weight escalation
       improved the LS result monotonically
       (147 -> 12 pairs) to (12, 284, 2280,
       min_A -1.9e-06) — still rejected: the
       alternating-amp cancellation that localizes a
       jet change with wide bumps is exact only at
       sample radii and oscillates between them
       (dense 2280 vs the seed's 441).
   (c) dense-hold LS (stage 1d): worse
       ((134, 3410, 15668)) — holding the dense grid
       to the seed's jets holds it infeasible at the
       clusters, and the 3,969 dense rows dominate
       the solve toward doing nothing.
   (d) prescribed-field fit (stage 1e): a feasible
       jet field was prescribed by radial
       continuation (seed jet where it scores
       >= 1.0, else warm-started scans: 2.0 at
       4.2775 / 4.2906185899 / 4.3009739290, 1.23 at
       4.2900, 1.17 at 4.3025, 2.0 at 4.6906185899;
       one prescription failure at 4.6875, scan best
       -2.79e7, the inter-sample pit anatomized
       above), but the bump fit of the prescription
       broke the cone: penalty saturation
       (cone_viol_norm 0.180, success False),
       min_A -31.27. The prescribed jets and the
       cone rows are jointly infeasible for this
       basis at the fit's weights.

## Why D3 and not D2

Feasible jets exist at every bad radius (this
phase's scans reach score 2.0 at 4.2906185899,
4.3009739290 and 4.6906185899; 961's banked targets
stand). A sample-exact simultaneous realization
exists in the narrow basis (964, banked spec). No
structural obstruction to a wide-basis feasible
field was decided: each failure above is a failure
of a realization mechanism, with its mechanism
named. A D2 would need a deciding read that the
wide-basis field cannot exist; the record shows
only that it cannot be reached by these solvers.

## The next mechanism, priced

The field must be BUILT, not solved for. Two
priced routes:
(i) 964's sequential per-radius build re-run in the
    wide basis — local variable blocks per radius,
    the profile grown step by step — with dense-grid
    rows inside each local step (the ingredient
    whose absence sank 1c/1d in opposite directions).
    Estimated 60,000-90,000 screens from the scan and
    step costs measured here.
(ii) A spline-native jet-field parameterization:
    the jet field itself is the variable (no bump
    fit), feasibility imposed on the prescription
    grid by construction, the cone carried by the
    spline's own chi — a new build form, one phase.
Reopening condition for the MC doorway realization:
a mechanism that constructs the field locally
(per-radius steps with dense-row control) or
parameterizes the jet field directly. The debt it
must clear is exactly the anatomized one: sample
radii 4.2906185899 / 4.3009739290 / 4.6906185899
and dense clusters [4.2775, 4.3025] and
[4.6775, 4.6900] at beta=1 (gate mirrors the sample
debt; beta=0 is clean throughout).

## Spend

257,044 screens / 0 audits / 0 refined against caps
400,000 / 120 / 8,000 (the append-only ledger's
cumulative maxima; the cap guard read the ledger
only). Fit-stage spend 257,044 of the 320,000 fit
budget. The FD battery and band_right were not run
(no dense-clean candidate; band_right behind the
doorway), so their reserves are unspent.

## Disclosures

- An early entry-control probe imported p964_lib
  directly and charged ~276 screens to 964's spend
  counter (its file reads 160,612 against its
  verdict's recorded 160,336; p964_verdict.json is
  untouched). All later work imports p976_lib first,
  which redirects the charge path.
- The first smoke invocation of stage 2 (per-radius
  FD Jacobian) was killed mid-chunk under contention
  with phase 973 after ~4,149 screens and no banked
  improvement; it had banked the start checkpoint,
  from which the relaunched run resumed correctly.
- A verbose solver probe overwrote
  p976_stage2_report.json with the seed run's stall
  report; the warm run's trajectory survives intact
  in its log, the ledger, and its checkpoint
  (best (133, 3313, 14808, -0.432)). No deciding
  read was affected.
- Stage 1e's first launch was killed by a service
  restart after 776 screens and was relaunched
  cleanly; stages 1d/1e repeated deterministic
  solves after their first rejections (no state
  change between rounds) — a few thousand screens
  of redundant verification, on the record.
- NO ledger append was made by this phase.
