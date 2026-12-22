# Phase 1213 — The corrected-read adoption +
# the strong continuation at 24.218 — K2 FAIL

Object: valley V2 centre knot 24.218 of
BRED3-HDN-4, supply genus (994 assemble-form)
at β = 0. Registration: p1213_registration.md
(filed before spend). Entry controls:
p1213_entry_controls.json. Adoption +
restated reads: p1213_adoption.json.
Stage-0 gate: p1213_stage0.json. Attempts:
p1213_attempts.json. Verdict:
p1213_verdict.json.

## Verdict in one paragraph

The adoption is complete and the
continuation is decided. The corrected
read (transplant-background assembly) is
adopted as the deciding read for the
realisation line under this registration,
with the additivity caveat on its face;
1210's five v5 z's are restated on it (no
knot at bars; the spike knots read DEV
~5e-03, the inter-anchor knots 0.51–0.78 —
the stall 1210 recorded, at its true
size). The strong continuation at 24.218
(500 nfev from A1's z, on the corrected
read) holds EOM at bars and improves it
(max 8.69e-05 → 5.38e-05) but closes DEV
only 1.162× (1.658e-03 → 1.427e-03, still
47.6× over bar): neither the K1p
continuation limb (≥10×) nor the restated
limb is met. K1 is not met. Verdict:
K2 FAIL — the continuation stalls; the
wall is characterised below.

## Entry controls — ALL PASS, diff 0.0

- EC-CORR: at both diagnosis knots, on
  1210's banked v5 z, the corrected read
  reproduces the solver's live internal
  DEV and E_σ at diff exactly 0.0
  (24.218: DEV 0.004757339436861002;
  24.21725: DEV 0.7761684236959879). The
  live internal reads also match 1210's
  banked solver records and 1211's D3
  patched values at diff 0.0.
- EC-A1Z: A1's banked z re-reads on the
  corrected read at DEV
  0.0016583700550520102 and max EOM
  8.694128539947698e-05, diff 0.0.

## Stage A — adoption and restated reads

The adoption record (p1213_adoption.json)
states the corrected read exactly, the
caveat (1211's D3(iii) failed: the HD wrap
is not exactly affine; the mismatch is
accounted to ~3.5e-6 relative at 24.218,
5.7e-4 at 24.21725), and the evidence the
adoption rests on (D3 i/ii/iv at diff 0.0
at both knots, D5 exact, this phase's
EC-CORR). Restated reads of the five v5
z's on the corrected read — identical to
the solver's internal records, as they
must be:

  knot       DEV (corr)    max EOM   bars?
  24.218     4.7573e-03    0.24767   no
  24.21725   7.7617e-01    0.59285   no
  24.21875   5.1030e-01    0.32512   no
  24.2165    5.3933e-03    0.24863   no
  24.2195    5.0126e-03    0.30575   no

No knot at bars → the K1p restated limb
is not met. 1210's verdict stands as
entered; these reads are a new record.

## Stage B — the continuation (B1)

solve_strong verbatim, max_nfev = 500,
from A1's banked z. Cost 26,552 screens
(53.1 screens/nfev — the I-1211-1 basis
holds). n_iter = 500: the cap bit again.
Trajectory on the corrected read:

  1210 v5 z        DEV 4.757339e-03
  1211 A1 (250)    DEV 1.658370e-03   maxE 8.694e-05
  1213 B1 (500)    DEV 1.427169e-03   maxE 5.380e-05

Closure A1 → B1: 1.162×. DEV stands at
47.57× its bar; all three EOM ratios at
bars and improving. On the recorded lib
read the same z reads DEV 0.83135, E_σ
0.00564 (the σ mismatch persists there,
as expected). The corrected read and the
live internal eval agree on DEV and E_σ
at diff 0.0 on B1's z as well (E_φ/E_ψ
differ at ~1e-17 absolute — roundoff on
the EOM path, recorded on the face of
the attempts record, no bar rests on
them).

ADJUDICATION (SAMPLED, knot radius only,
β = 0 slice only, f64-assembled tensor
with mp adjudication; NOT a certificate):
the corrected tensor at B1's z is Type-I,
min-margin +26.40 (sec), D3n 31.49 — the
knot's assembled SET remains
pointwise-clean at sampled strength, as
at A1's z (+26.38). The lib tensor at the
same z reads min-margin −39.64.

## Anatomy — budget wall or basin wall?

The stopping rule alone does not certify
a basin: B1 stopped at the nfev cap
(n_iter = 500), exactly as A1 did at 250.
But the measured trajectory decides the
characterisation. Segment 1 (v5 → A1,
250 nfev) closed DEV 2.87×; segment 2
(A1 → B1, 500 nfev — twice the budget)
closed 1.162×. The per-nfev closure rate
fell ~5× while the budget doubled.
Extrapolating segment 2's rate (a floor
estimate — the rate is still decaying):
the remaining 47.6× needs
ln(47.6)/ln(1.162) ≈ 26 segments of
500 nfev ≈ 12,900 nfev ≈ 685k screens.
That is outside every cap class this line
registers, and there is no measured
reason to expect the rate to recover.
The wall is therefore a BASIN WALL in
the measured trajectory: not a logical
exclusion of a larger budget, a pricing
exclusion. EOM is not the wall — it sits
at bars with room. DEV — matching the
target diagonal to 3.0e-05 relative — is
the sole remaining clause at this knot,
and the strong solver's basin around the
v5/A1 line flattens ~50× short of it.

A larger-budget continuation at 24.218
is explicitly NOT priced as viable
(~0.7M screens at a decaying rate).

## Spend

{0 audits / 26,742 screens / 2 refined}
vs caps {20 / 60,000 / 8,000}; stage-0
closed at 157 screens vs sub-cap
{6 / 15,000 / 4,000} — inside every axis,
no guard softened, no pickle, no
uncharged evaluation of any kind (entry
2322 kept). EC 57 screens; Stage A 100
screens; B1 26,552 screens + 33 build/
reads + 2 refined adjudication. The
per-attempt projection (27,560) was
checked against the phase caps before
the attempt ran.

## Incidents

- I-1213-1: inherited p752 RuntimeWarning
  (standing; no deciding read affected).

## The realisation line's state at V2,
## and what remains (priced, not run)

State: the deciding-read defect that
inflated 1210's DEV is corrected AND
adopted — the realisation line now reads
on the field's own eval. On that read:
placed carriers decided in every form
(1181–1205); the centre/cell opposition
certified on the unsplit background
(1204 J3) and re-formed on the split
background (1205); the profile genus
closed at its knots (1206); the supply
genus at V2 stands at: spike knots DEV
~5e-03 / E_σ ~0.25 at v5, and at the
centre knot one strong line (v5 → A1 →
B1, 750 nfev total) reaching EOM at bars
and DEV 47.6× out, basin-flattened, with
the knot's assembled SET pointwise-clean
at sampled strength. BREP stands;
BRED3-HDN-4's recount/acceptance guard
remains UNREAD (carried open item since
1186). The assembled profiles are
kill-test objects, not successor
candidates.

Priced, not run:
- LOGICAL — FULL-VALLEY STRONG TIER on
  the corrected read: the four remaining
  knots, one 250-nfev strong attempt
  each from their banked v5 z's at the
  measured ~13.8k screens per attempt
  ≈ 55k screens + ~0.2k refined, gated
  per knot. Its premise is weaker after
  B1: the spike knots (24.2165, 24.2195)
  start where 24.218 started and may
  reach the same DEV basin; the
  inter-anchor knots start at DEV
  0.51–0.78, ~100× further out. Priced
  as scoped, behind a fresh registration.
- LOGICAL (carried) — the DEV-constrained
  EOM trade curve at one profile-genus
  knot (~4k screens, 1206's pricing).
- LOGICAL (carried) — attribution on the
  split background (~0.7k refined, 1205
  memo).
- WILD (new, scoping only) — a
  DEV-prioritised strong reformulation:
  solve_strong balances DEV and EOM rows
  in one residual; a DEV-weighted variant
  (or a two-stage solve: EOM held as
  constraints, DEV minimised) attacks
  the basin B1 mapped. This is a
  different solver form, not a budget
  raise; it needs its own registration
  and kill-test.
- WILD (carried) — angular D support
  (~0.5k refined scoping).
- WILD (carried) — council G3 through
  the supply genus (~2–5k screens
  scoping, entry 2334); it inherits this
  phase's corrected assembly and should
  pose where the E_σ/DEV anatomy is
  weakest, not at V2-class spike
  addresses (1211's steer).
