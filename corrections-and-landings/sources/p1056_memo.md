# Phase 1056 memo — the certificate in a nonlinear solve

Charge: ledger entry 2125. Stage-0 kill-test under the
Intake-62 discipline. Registration:
`p1056_registration.md` (S1–S7, Amendments A1, A2).
Spend: **18,063 / 25,000** screens+refined, hard cap
respected (stage 0: 470; verification: 7,414; stage A:
6,489; stage B: 3,507; diagnostic: 183).

## What was posed

Per zone, the covering set's 12 jets (σ, da, dm, dS ×
j0, j1, j2; cap-normalised by 982's production maxima,
|·| ≤ 1) as unknowns in a nonlinear least-squares system
(scipy TRF) whose residuals are the zone's certificate
legs in hinge form (sampled − B − F ≥ 0, F = 1e-08),
plus point-margin decidability rows (Amendment A1's R2′)
and 1053's no-trade guards. The Jacobian is analytic
throughout: covering jets → carrier jets exactly linear
(write basis), carrier jets → point values by a
forward-mode dual transcription of the lineage chain
(980 derivs → 944 Einstein → 962 adapted frame → D3
discriminant; the m head by cluster-Rellich on the
Hawking–Ellis spectrum). FD appears nowhere in the
solve; it was used only in pre-solve verification,
disclosed. True certificate reads (that_mp987) disposed
of every claimed state.

## Entry controls (stage 0) — all pass

EC-A production maxima at diff 0.0. EC-B the probe pair
exact through the probe's own read path (baseline 4
Type-I dirs / −1.1675464307112841e-11; first step 26 dirs
/ −1349.543066870509). EC-C ZONE-G true floor_proper
−inf, 10 undefined m-legs, D floor
−1.139584316949514e-21; ZONE-D true floor_proper
−1.4559023672740583, 0 undefined. Banked:
`p1056_stage0.json`.

## Verification of the AD instrument

V-AD-1 passes at full strength: AD values vs the lineage
surrogate agree exactly on m floors and to ≤ 9e-13
relative on D floors, at jets-0 and at random in-box
states, both zones. V-AD-2 passes at generic states
(live-entry max relative diff 5.6e-6 ZONE-G / 6.9e-6
ZONE-D against Richardson FD; 100% within 1e-3). At the
banked state the FD comparison is anatomy, not a check —
Amendment A2: the member sits at eigenvalue-branch
VEERINGS at its near-vacuum points (worked example
banked: at (2.66, 0.3142) along da-j2 the timelike
branch's exact analytic derivative is +11554.73 by both
Rellich and the adjugate formula, while the function's
own secant slope is −8.4e-05; the branches exchange
within Δx ~ 1e-17). 105 of 183 ZONE-G points are veering
at jets-0 by the registered criterion. The analytic
gradients were kept (exact; TRF's exact residual
evaluations arbitrate every step); veering points are
counted per evaluation in the records.

## ZONE-G (the gap genus) — the solve MOVES the true floor

Baseline (true): floor_proper −inf; 10 undefined m-legs;
D floor −1.139584316949514e-21.

S1 (jets-0 start, 60 evals): TRF thrashed in a stiff
landscape (trial costs to 1e19; the R2′ rows at
near-vacuum points carry 1e-8 scalings) and TERMINATED
AT JETS-0 to |x| = 2.9e-15 — its terminal true read is
the baseline's. But among its evaluated trial states,
eval 8 — at |x|max = 5.26e-05 of production maxima
(σ-j2 = 0.555 physical; every other jet ≤ 3.1e-05) —
carries a TRUE read of:

- **4 undefined legs** (was 10),
- **floor_D_finite = −4.854131058357666e-10** (was
  −1.14e-21: the D floor moved ~2×10⁹-fold toward zero
  and now sits 4.85e-10 below the axis),
- floor_m_finite = −0.7271690664541441 over the six
  newly defined m-legs.

The state is banked (`p1056_spec_ZONE-G.json`). The
movement is a hair-trigger, not a climb: decidability at
the gap flips at ~1e-4 jet cost because the zone's
points sit within ~1e-12 of the Type-I boundary and any
metric motion at the 1e-5 level dwarfs that. The
surrogate read the same state as 0 undefined /
−1.126 — the surrogate and the certificate DISAGREE on
4 legs: the diagnostic read (`p1056_diag_ZONEG_best.json`)
locates them exactly — the m-legs of the four cells
nearest the equator (θ = 3π/10, 2π/5, π/2, 3π/5),
undefined at their SAMPLE points in the mp route where
f64 reads Type-I. The remaining obstruction at the gap
is classification-with-room at the equatorial sample
points: the f64 surrogate cannot see its own
decidability boundary there, so no solve posed on it can
certify the last four legs; and the six legs it did
define floor at −0.727, not near F.

S2 (the probe's first-step corner): sterile for the
certificate. TRF descended its cost 1.04e29 → 4.6e26
(floor −1.48e6 → −1.13e5) and never approached
decidability; best true read −105,333.83, 10 undefined.
The corner basin — where the probe bought point
positivity at width 0.0002 — is a different world at
covering width, and B explodes there.

## ZONE-D (the covered genus) — the solve cannot move B

Priced partial as registered (one start, jets-0,
max_nfev 40; ZONE-G did not pass, and the partial's
reason — the covered genus untested under the nonlinear
solve — is discharged by this run). Baseline (true)
−1.4559023672740583. Best true read after 40 evals:
**−1.4559019059757825** — a movement of +4.6e-7
(3×10⁻⁷ relative). The anatomy is the validity radius
again, sharper than 1053 measured: TRF's trial steps
exploded (cost 3.1e12 at |x| = 1.1e-3) and its trust
region collapsed to |x| ~ 8e-11, where it sat for the
remaining evals. B at the covered address answers jet
motion at ~1e12 per normalised unit; the effective
validity radius is ~1e-10, three-plus orders below the
depth 1053's LP probed (ρ = 0.015625). The m floor moved
3.8e-7 in step. No jet cap binds; there is no jet
multiple to price.

## Incidents

- **I-1056-1**: the first verification run crashed on a
  random in-box state whose metric goes singular inside
  ZONE-D (the lineage audit raises on a NaN spectrum).
  Repaired by Amendment A1(ii): singular/non-finite
  states are failed states with defined residual
  behaviour, never exceptions. No deciding read lost;
  the run's partial results stand where printed.
- **I-1056-2** (bookkeeping): stage-0 + verification
  spent 7,884 against their combined sub-budgets' 4,000
  after Amendment A1(iii) — the excess is the crashed
  run (1,205), the cluster-Rellich repair cycle, and the
  veering diagnostics. Absorbed by the reserve; the hard
  cap was never approached (final 18,063/25,000). Stage
  A's and B's sub-budgets both closed under.
- **I-1056-3** (disclosure): ZONE-G's improved state is
  a TRF TRIAL state (eval 8 of S1), not a converged
  iterate — the solver terminated at its start point.
  The state's true read is a full certificate read and
  stands as a fact about the state; nothing is claimed
  about solver convergence at ZONE-G. The claim is:
  a covering state at ≤ 5.3e-05 × production maxima
  exists whose certified floor complex is (4 undefined,
  D −4.85e-10, m −0.727) — found by the solve's trials,
  not reached by its path.

## What this does to commitment 8

The two genera of comb address fail differently, and
the design spec must now say so. At COVERED addresses,
B is unsteerable by covering writes under both solve
genera (LP stepwise, 1053; nonlinear TRF, here) — the
statement at full strength: no solve posed on the
covering jets moves the certified floor there by more
than 3×10⁻⁷ relative. At GAP addresses the obstruction
is not B's stiffness but decidability itself: the
certificate's Type-I boundary and the f64 surrogate's
disagree at the equatorial sample points at the
hairline level, and the m-legs, once defined, sit at
−0.727. A construction that wants the gap genus must
pose classification-with-room (point margins ≳ the
f64/mp classification gap at those points — unmeasured;
an mp point scan along the successful σ-j2 direction
prices it at a few hundred refined) as a construction
constraint, not discover it post-hoc.

Nothing here changes 982's member's standing or
Gate-69's refusal.
