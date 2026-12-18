# Phase 964 — THE MC REALIZATION, BOUNDED-COST FORM

**Verdict: D3 INCOMPLETE.** No member banks. The realization is
**not** bounded (D2 is not available: feasible jets exist at every
doorway radius and a sample-exact realization was produced), but no
profile passed the registered floors FD-1..FD-7, so D1 is not
available either. Band_right was not attempted (E-964-8 places it
behind a landed doorway).

## What was inherited, and the entry controls

961 banked a pointwise feasible jet at all 42 doorway sample radii
(zone (4.2, 4.9); min score 1.0070616118471705 at r = 4.5406185899),
then failed on one realization pipeline and left the profile folding
the areal radius (min A = −4.98). 964's charge was the bounded-cost
realization: per-radius local fits + continuation, the areal cone
A ≥ 0.15 imposed at profile level throughout, hard total-evaluation
caps and incumbent checkpointing on every iterative stage.

Entry controls (stage 0, `p964_stage0_entry.json`) — **all pass**,
every banked value replayed through the same code path that produced
it: EC-A empty-spec doorway D3 at r = 4.2906185899, β = 1 reproduced
at diff 0.0 (−3.0900938568023586e-05); EC-B all 42 banked targets
reproduce their banked scores at max diff 0.0; EC-C the seed's window
f64 scan (60 radii in (4.05, 5.05)) reads 0 / 74 / 78 bad at
β = 0 / gate / β = 1, matching 961's banked EC-D recount exactly at
both scopes; EC-D the decided spot check at β = 1 matches the banked
decided counts exactly (26 at each of 4.2906185899, 4.3009739290,
4.6906185899; 0 at 4.2009739290 and 4.8906185899).

## The realization campaign (six mechanisms)

1. **Stage 1 — continuation** (13 attempts, each banked): per-radius
   penalty-LS steps seeded from the neighbour, cone as linear rows.
   The attempts successively exposed and fixed: SLSQP wrecking closed
   shoulders (→ penalty-LS primary, A-964-1), marginal seed shoulders
   flipping under ~1e-4 jet offsets (→ pin weight 1e4, A-964-2),
   unscaled penalty blow-ups (→ column scaling, A-964-4), correction
   rungs disturbing pinned shoulders (→ segmented correction,
   A-964-7), and a closing-pair weight that wrecked its own step in
   replay (→ reverted, A-964-12). Attempt 13 ended one radius short:
   4.2156185899 open at score −5306.9 with its neighbour closed on the
   boundary (+0.0147).
2. **Stage 1b — global polish**: acceptance only on global tuple
   improvement. (47, 1218) → (30, 731), then a full sweep with no
   accepted action. Two solver defects were found by offline
   replication and fixed on the record: the cone RHS was passed
   unadjusted for inactive bumps (A-964-17), and stage 1's
   closed-radius guard weight poisoned polish solves (wrms 0.40 →
   6.3, cone +0.39 → −53.8 in replication; A-964-18). A retarget pass
   (A-964-21) replaced all 12 bad radii's jagged banked targets with
   feasible jets found near the realized ones (scores 1.174–2.0);
   the polish still stalled — simultaneous LS compromises cannot
   reach feasible sets this thin once most radii are fitted.
3. **Stage 1c — sequential replay**: closed radii re-targeted to
   their realized jets, sequential acceptance (protected set must
   stay clean). (30, 731) → (23, 567) over three sweeps, then the
   protected-reject wall: every candidate closing an open radius
   broke a thin-margined closed neighbour through the shared wide
   bumps (4.3510, 4.4156, 4.5406 recur in the reject log).
4. **Stage 1d — jet-space violation minimization**: the deciding
   quantities are smooth in the per-radius jets and the jets are
   exactly linear in the amplitudes, so the hinge violations were
   minimized directly (least_squares, Jacobian assembled through the
   linear jet map). Three chunks: (23, 567) → (5, 63) → (2, 6) →
   (1, 1); the last point (r = 4.5656185899, β = 1, one direction,
   margins all ≥ +2.5e-4, D3 at q = −6.5e-10) closed after the
   residual targets were lowered to just inside feasibility
   (A-964-24). **Sample-exact realization landed: tuple
   (0 pairs, 0 points), cone min_A = +0.2858**, spec banked as
   `p964_spec_doorway.json`.
5. **Stage 1e — continuum fit, frozen basis** (after stage 2, below):
   residuals on samples + a 0.005 dense grid, narrow (w < 0.03) and
   edge bumps frozen at zero. The freeze discarded the sample fit —
   start (118, 3047, 7151) — and the fit ground to (58, 1390, 4628),
   cone +0.2407, then stalled (three consecutive failed chunks after
   the stabilization amendments A-964-26..28).
6. **Stage 1f — continuum fit, warm start** from the banked
   sample-exact spec (reconstruction read (3, 78, 6734), not (0, 0) —
   a few amplitudes did not survive the spec round-trip; disclosed
   here): the first chunk's endpoint was destructive
   (87, 2183, 6890, cone +0.012) and was not banked; the run was
   stopped on cost discipline with the incumbent unreplaced.

## Stage 2 — the decided span read on the sample-exact spec

`p964_stage2_reads.json`, all reads in the registered forms:

- **FD-1 PASS** — doorway zone decided debt **0 at both scopes**
  (gate 0.1363 and β = 1). Zone worst margins: +7.66e-05 (DEC at
  r = 4.6009739290) at gate; +4.22e-05 (NEC at r = 4.6156185899) at
  β = 1.
- **FD-2 FAIL** — two displacement violations, at both scopes:
  r = 4.0156185899 and r = 5.0509739290 read decided 26 against the
  seed's banked 0. Both are marginal window radii outside the zone;
  ~4e-6 stray amplitudes on edge bumps flipped their mp-adjudicated
  counts while the f64 scan read them clean. (Window decided total
  52 at both scopes is the seed's own shoulder debt elsewhere.)
- **FD-3 FAIL** — the β = 1 legality block's FD second path reads
  Type-I fraction 0.3689 (h = 0.01875) and 0.8333 (h = 0.009375)
  over significant lattice points, not the required exactly 1.0.
  The shell clause itself is clean (r = 4.0: NEC eigenvalue minimum
  +8.52e-08, Type-I in all directions).
- **FD-4 FAIL** — Tier M (analytic form) is **−6.04e-04 at gate and
  −4.17e-04 at β = 1**, against the seed's +2.16e-07 / +8.32e-08.
  The minima sit on the dense families inside the doorway window:
  the write is worse than the seed between the sample radii.
- **FD-5 PASS** — areal read clean: min A on support +0.2858
  (floor 0.15), min 1 + χ = 0.99407, max 2 m_eff/r = 0.5480.
- **FD-6 PASS** — join clean: max jet diff outside the supports is
  exactly 0.0.
- **Dense-grid evidence (β = 1, 0.0025 grid over [4.0, 5.1])**:
  **6,734 bad direction-points over 267 radii, worst min_q
  −1.204e+03.** The sample-exact profile oscillates far outside the
  feasible set between sample radii; the narrow bumps (w = 0.015–0.02,
  below the ~0.0104–0.025 sample spacing) carry the oscillation.

FD-7 (the sweep) was not run: it is registered behind FD-1..FD-6.

## Why this is D3 and not D2

D2 requires a structural closure of the realization. There is none:
961's feasible jets exist at all 42 radii, and 964 produced a
profile realizing feasible jets at every sample radius
simultaneously with the cone clean at profile level. What failed is
narrower and empirical: within the registered caps, no fit kept the
profile feasible on the continuum between samples while holding the
two marginal window radii at their seed decided counts. That is an
incompleteness, with the obstruction localized and measured, not a
bound on the MC class.

## Reopening condition

A continuum-capable realization pass: jet-space violation
minimization with residuals on the 0.0025 grid directly, a
smoothness-controlled basis (widths ≥ 0.04 — no sub-sample
oscillators), warm-started from the banked sample-exact spec
(`p964_spec_doorway.json`), with r = 4.0156185899 and
r = 5.0509739290 held at exactly the seed jets by construction (no
active bump support reaching them). Success is decided by the same
floors FD-1..FD-7. Stage 3 (band_right, E-964-8) runs behind a
landed doorway under the same condition.

## Cost and incidents

Spend: **160,336 screens / 518 refined / 2 audits** against caps of
250,000 / 8,000 / 60. Cost discipline held throughout: every
iterative stage carried a hard evaluation cap and incumbent
checkpointing (contrast 961's anti-patterns). Incidents, all
recovered from checkpoints: service restarts killed stage 0's first
run, stage 1d mid-run (resumed from its banked (1, 1) state), and
stage 1f before its first bank; the retarget pass crashed on a
spend-read call after its checkpoint write had landed (its report
was reconstructed from the log, on the record in
`p964_retarget.json`); one relaunch raced a file edit into a
transient syntax error. Amendments A-964-1..29 are on the face of
`p964_registration.md`. No ledger append was made; banked records of
other phases were read-only throughout.
