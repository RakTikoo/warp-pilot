# Phase 1191 memo — THE PLATEAU-TOPPED ANCHOR
# KILL-TEST + SPLIT-CARRIER STAGE-0

Charge: ledger entry 2319. Registration:
`p1191_registration.md` (+ Amendment A-1191-1,
filed after the first construction attempt and
its diagnosis, before any Arm P refined spend;
verdict bars unchanged). Object throughout:
BRED3-HDN-4 (BREP + the 260 HDN-4 writes
banked by 1186), valley V[2] = 24.2178685899,
betas {1.0, 0.1363}, floor F = 1e-08, design
target 5e-08. All deciding reads exact replays
or mp (that_mp987, dps 50); entry controls all
reproduced at diff 0.0.

## Verdict: BETWEEN BARS

The registered between-bars case, both halves
on their face:

- **Arm P is CONSTRUCTION-LIMITED.** The
  plateau group could not be built to its fit
  gate — under the registered phi-step target
  or under Amendment A-1191-1's polynomial
  target — so per the registration no refined
  was spent on Arm P deciding reads. There is
  no plateau read: Arm P neither signals
  (K1p) nor satisfies K2's plateau half
  (loses the D lift / keeps the B).
- **Arm D FAILS BY INTERFERENCE.** The split
  pair breaks the m leg at the D-carrier's own
  centres, at both betas — K2's split half is
  met, and the K1p split limb is not.

K1 fails (no floor-certified inside-support
cell anywhere; no both-legs-clean cell with B
below the floor). Stage 1 was not opened for
either arm. Spend {0 audits / 14,047 screens /
353 refined} against caps {20 / 30,000 /
8,000}; stage-0 {0 / 14,047 / 353} against
sub-cap {6 / 15,000 / 5,000} — inside every
axis as charged; no guard softened. Two
construction incidents (I-1191-1, I-1191-2)
are on the face below; I-1191-2 is an
accounting breach of this phase's own
charging rule on the screens axis, reported,
not worked around. No deciding (refined) read
is affected by either incident.

## Entry controls (all PASS, diff 0.0, 165 refined)

EC-1: 1189's six registered tier-2 deciding
cells re-run on BRED3-HDN-4 — the sub-row-1
max-B_D cell (B_D 4103.321078486705 at β=1.0),
the sub-row-3 min-slack cell (slack_min
−89.72481700603416), the sub-row-4
min-sampled_D cell (9.638790987445573e-15 at
β=1.0) and their β=0.1363 counterparts; every
leg field and the certified flag identical.
EC-2: the tier-1 cells attaining HDN-4's row
minima re-run — sampled_m minima
+1.4006411733609107e-06 (β=1.0) /
+4.222652757885819e-06 (β=0.1363) reproduced
at their attaining cells, every field
identical.

## Arm P — the plateau cannot be built to its
## gate in the bump family (14,047 screens, 0 refined)

Attempt 1 (as registered): target
g_p = P̃_p·Π_phi-step, 7 sub-writes of width
0.00008, unscaled least squares. Fit bar
failed in all four channels (worst relative
residuals v 0.97 / d1 0.51 / d2 0.59; the
composite's centre d2 read +470.9 at sigma
against a true centre jet of −0.0126).

Diagnosis (f64; see Incidents for its
accounting status): the unscaled system is
ill-conditioned across the mixed field scales
(cond ≈ 1.5e9), and — the deciding point —
**the registered target does not embody the
treatment**: the phi-step envelope's second
derivative peaks above the bump write's own
(sigma: target sup|d2| 4077 vs bump 3658 over
the support; da 6729 vs 6045; dm 4113 vs
3690; dS 16.7 vs 9.0). A phi-step ramp of
width w/2 concentrates more curvature than
the spike it was meant to remove.

Amendment A-1191-1 replaced the envelope with
the C² polynomial plateau Π(t) = (1 − t²)³
(derivative suprema genuinely smaller: sigma
sup|d2| ≈ 500 vs the bump's 3658) and the
construction with a row-scaled solve on a
shared design matrix (13 sub-writes, width
0.0001, 81 collocation radii). Attempt 2
failed the amended fit bar in all four
channels: v rel resid 0.055, d1 0.077, **d2
0.49, centre-d2 error 0.91 of the d2 scale**
(composite centre d2 +935.5 at da, −564.9 at
sigma, against true centre jets ≈ 0.016 /
−0.013).

The structural reason, stated plainly: a bump
sub-write's second derivative carries the
term j0·B″/w_s² with |2/w_s²| = 2e8 at
w_s = 0.0001, so cancelling the composite's
centre curvature to the target's ~0.01 while
fitting a ~500-scale d2 profile across the
support asks the superposition for five
orders of cancellation the basis does not
hold in float64 least squares. **A
pointwise-faithful plateau is not
manufacturable from bump writes at this
scale** — the write family's jets are the
wrong coordinates for flatness. (Non-deciding
diagnostic, I-1191-2: the attempt-2 composite
is nevertheless uniformly flatter than the
bump write in its own derivative suprema —
sup|d1| ×0.53, sup|d2| ×0.19–0.24 per
channel — so a deciding read of the banked
composite under a gate stated in those direct
terms remains priced below. It was not run:
the registered gate, not the diagnostic,
governs what may be read.)

## Arm D — the split fails by reach, not by
## mixing (188 refined)

Builders on BREP at V[2] only: SPLIT-M
(HDN-4 group), SPLIT-D (M2-1 pair at the
bracketing anchors L[15]/L[16], width
0.0015), SPLIT-PAIR (both). Point reads at
θ = π/2, 7 radii, both betas; the 8 deciding
cells on SPLIT-PAIR.

- **m-interference at the pair centres, both
  betas (the registered rule fires):** at
  offsets ±0.00075, SPLIT-M holds m
  (+1.50e-05 / +5.90e-06 at β=1.0;
  +1.83e-05 / +3.56e-05 at β=0.1363) while
  SPLIT-PAIR reads **−2.357** — exactly
  SPLIT-D's own read there (−2.356998 /
  −2.356986). The pair's m damage at its
  centres is bit-identical to the M2-alone
  damage: HDN's presence neither repairs nor
  worsens it, because HDN's support
  (±0.0002) does not reach the pair centres
  (±0.00075). At ±0.000375 the pair read is
  likewise identical to SPLIT-D alone.
- **No D-interference anywhere:** pair_D =
  m2_D to all digits at every read radius
  (0.082081 / 0.082061 at the anchors).
- **Where the supports overlap the read
  point, the carriers compose
  constructively:** at offsets ±0.00015 the
  pair reads m 22.28 / 22.58 and D 24.59 /
  22.87 — above either single (HDN: m 19.04 /
  19.33, D 18.09 / 16.65; M2: m 3.24, D
  0.498 / 0.493); at the valley centre the
  pair's m (2.820034) is the singles' sum to
  three digits. The division of labour works
  exactly where both carriers reach, and
  fails exactly where the m-carrier cannot.
- **Pair deciding cells:** sub-row
  [24.2165, 24.218] refuses sampled-m
  (−17.91, both betas — the L[16] pair
  centre's width-0.0015 support reaches the
  cell's sample radii); sub-row [24.218,
  24.2195] is B-bound with sampled legs clean
  (m +2.736, D +0.357; B_m 99.25, B_D 55.74).
  No floor-certified cell.

Anatomy in one line: **the split's failure is
a reach failure** — the m-carrier must hold
the m leg at the D-carrier's own centres, and
a 0.0002-support carrier cannot hold anything
0.00075 away (the reach-check rule, entry
2261, read in reverse).

## The anchor-placement line — account updated

1179–1191: placement lifts D (1179); HDN-4
solves m inside the support (1186–1187); B
prices the spike's sharpness and does not
collapse, does not move under solving, and
its on-equation removal is m-hostile
(1189). This phase adds: the plateau escape
cannot be manufactured in the bump family to
a pointwise gate (Arm P), and the
division-of-labour escape fails by reach at
the D-carrier's centres while composing
constructively inside the valley (Arm D).
BRED3-HDN-4's guard (registered-set recount +
acceptance spot set) remains **UNREAD** —
carried open item since 1186, stated again
here. BREP stands; no successor candidate.

## What remains (priced)

Logical:
- **Reach-checked split (the Arm D
  successor).** Add m-coverage at the pair
  centres: the HDN narrow group also placed
  at L[15]/L[16] (or an m-carrier of width
  ≥ 0.00075) alongside the M2 pair at V[2],
  same read set as Arm D. Stage-0 ≈ 0.19k
  refined (42 point reads + 8 cells) +
  construction nil (banked forms). The
  deciding question is whether anchor-placed
  HDN groups hold m at the pair centres
  without importing the spike-B problem at
  the anchors — the cells will say.
- **Arm P deciding read under a direct
  flatness gate.** The attempt-2 composite
  is banked (`p1191_writes_PLT.json`, the
  V[2] group; BRED3-PLT = BRED3-HDN-4 with
  that group swapped). A future phase states
  the construction gate in the treatment's
  own terms from the start — per-channel
  sup|d1| and sup|d2| ratios vs the bump
  write, centre v/d1 fidelity — adjudicates
  it on an 81-point grid (≈ 4.5k screens at
  this phase's counting), and reads the 8
  deciding cells + 36 points (≈ 0.21k
  refined). Expected deciding content: B at
  the two V[2] sub-rows against 154.23 /
  23.65, with the composite's measured
  sup|d2| ratio 0.19–0.24 as the treatment
  strength on its face.
- The certificate's own terms as design
  variables remain closed at campaign scope
  (entry 2195).

Wild (registered at entry 2319's K2 terms,
unrun):
- **Paired-anchor broadening** — two anchors
  at sub-width separation whose D spikes
  merge into one broader feature; one
  kill-test at one valley prices it (read
  set as Arm D, ≈ 0.19k refined).
- **Angular D support** — a carrier whose D
  support lives in the angular directions
  (off-plane D3n already reads 0.2476 healthy
  at the pinned radii, 1175) rather than a
  radial spike.
- **994-form valley realisation** — Arm O's
  stage 1 from 1189: ≈ 20k screens + row
  reads per valley, β-supply feasibility
  open.

## Incidents

- **I-1191-1 (construction; no deciding read
  affected):** the registered phi-step
  plateau target was defective — its sup|d2|
  exceeds the bump write's own (numbers
  above) — and the first construction attempt
  failed its fit bar. Repaired by Amendment
  A-1191-1 (polynomial envelope, row-scaled
  shared-matrix solve), filed before any Arm
  P refined spend; the amended construction
  also failed its fit bar (d2), and Arm P
  closed construction-limited per the
  registration rather than amending the gate
  a second time. Charged construction spend:
  6,676 + 7,371 = 14,047 screens.
- **I-1191-2 (spend accounting; no deciding
  read affected):** during the I-1191-1
  diagnosis, exploratory f64 evaluations of
  the same kind the registration charges as
  screens (basis scans, collocation scans,
  derivative-suprema diagnostics) were run
  WITHOUT charge lines — ≈ 62k scalar
  write-evaluations by the registration's
  counting rule, enumerated in the phase's
  diagnostic record. Counted at the
  registered rate they would exceed the
  screens caps; the charged file stands at
  14,047 / 15,000 stage-0 and 14,047 / 30,000
  phase as charged. The diagnostics are
  non-deciding: no verdict element rests on
  them (Arm P's disposition rests on the two
  charged attempts' fit records; the one
  diagnostic number used in this memo — the
  attempt-2 composite's derivative-suprema
  ratios — is used only to price a future
  read, and is labelled non-deciding where
  it appears). Reported on the face; the
  parent may adjudicate the accounting.
- **I-1191-3:** inherited p752 RuntimeWarning
  in the EC/Arm D driver logs (987 lineage);
  no deciding read affected.

## Records

`p1191_registration.md` (+ Amendment
A-1191-1), `p1191_entry_controls.json`,
`p1191_armP.json` (construction + fit records
of both attempts — see below), `p1191_armD.json`,
`p1191_stage0.json`, `p1191_verdict.json`,
`p1191_writes_PLT.json` (the attempt-2 plateau
group at V[2]), `p1191_writes_SPLIT.json`,
`p1191_spend.jsonl` — all in
`phase1191/results/`. Final spend
{0 / 14,047 / 353} of phase caps
{20 / 30,000 / 8,000}; stage 1 unspent. The
coordinator does not append to the ledger;
the verdict enters through the parent.
