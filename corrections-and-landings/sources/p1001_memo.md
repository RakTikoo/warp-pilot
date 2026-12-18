# PHASE 1001 — THE ANCHOR THREADING, NATIVE
# CONTINUATION: MEMO

**Verdict: D2 — THE THREADING IS BOUNDED AT NATIVE
RESOLUTION.** The native K=91 continuation march
attempted all 91 knots in place (no transfer): 38
feasible, 53 thread breaks. The consistency stage
(integrated fit + theta-space polish) stalls at the
same wall, and the beta-homotopy arm is discharged
as measured-empty on the banked per-rung record.
The anchor does not carry; no member banks; Gate-70
does not arise; charge step 2 (remaining zones,
assembly) does not arise. Spend: **89,125 screens /
52 refined / 0 audits** against caps 120,000 /
20,000 / 200; the certificate governor (9,000) was
never drawn. Registration:
`phase1001/work/p1001_registration.md` (E-1001-1…7).
Records: `p1001_path_anchor.json` (the native
thread), `p1001_cons_record.json` (consistency
stage), `p1001_anatomy.json`, `p1001_entry.json`,
`p1001_verdict.json`.

## 1. Entry controls (E-1001-1) — all pass

Run unchanged through 997's own code paths; spend
374 screens / 52 refined, identical to 997's stage 0.

- **EC-1** 991's stage-1 anchor feasibility at
  R_NUC (24.2156185899) and 24.500973929 reproduced
  through the lineage route exactly (diff 0.0).
- **EC-2** The governing true-frame re-read of the
  same perts: both feasible at target — worst
  margins **0.5494 / 0.9333**, exactly 997's banked
  values. The island points are real in the true
  frame at native resolution too.
- **EC-3** 991's v6 baseline reproduced exactly:
  comb **10,670** bad points, sample needy **58/78**.
- **EC-4** Frame cross-check at 984's island pert:
  f64 true D3 = mp true D3 to all printed digits
  (**642.5735** at β=1.0; **559.6130** at β=1.25);
  hybrid companion 1209.2074 / 1163.6365. Each frame
  self-consistent; the two materially different, as
  the amendment warns.

## 2. Arm 1 — the native K=91 march (E-1001-2)

997's E-997-2a predictor–corrector form unchanged
except K: 91 knots, h = 0.0185444, over the extended
span [23.5936, 25.2626]; every knot solved **in
place** at native resolution — no Hermite/lstsq
transfer anywhere in the arm (the ill-posedness
that invalidated 997's three h→h/2 attempts is
absent by construction). Seed: 991's front_jets
address closest to the span centre
(r = 24.3656185899, the same seed pert as 997),
corrected at knot 42 (r = 24.37247; verify worst
margin 0.5518, d3n 1.127). March spend 48,203
screens — 997's ~50k price, met.

**Result: 38/91 knots feasible, 53 thread breaks.**
The feasible set is a **sublattice**: on the left
span, feasible pairs (3,4), (7,8), (11,12), (15,16),
(19,20), (23,24), (27,28), (33,34), (38,39) — period
~4 knots (0.0742 in r) — with the pattern loosening
on the right (45,46,47), (50), (53), (56), (59),
(63), (65), (68), (70), (74), (77), (81), (84),
(87), (89). The contiguous feasible run containing
the seed is **[42..43] (length 2)**; the longest
run anywhere is **[45..47] (length 3)**.

Break anatomy (per-knot deciding verify, full
ladder, 26 dirs, true frame): 30 breaks are
margin-only (d3n > 0), 23 fail both legs, 0 are
d3n-only. The left-span breaks are near-misses —
at the taper end, worst margins −0.006…−0.02 with
d3n +1e-6…+2e-5 (the thread rides the Type-I
boundary within ~1e-5); mid-left breaks reach
−0.13…−0.37; the deep pockets sit at the right
tail (knots 51, 60–62, 85–86 at the −1 fold),
reproducing 997's right-tail anatomy at native
resolution.

**Comparison with 997 (K=46).** Feasible fraction
19/46 = 0.413 then, 38/91 = 0.418 now. Feasible
pairs on a sublattice at both resolutions (period
3 knots = 0.111 at K=46; period 4 knots = 0.0742
at K=91). Longest contiguous run: 2 off-seed / 1
at the seed (K=46) vs 3 / 2 (K=91). **Native
refinement changed no structure** — the march-form
counterpart of 997's spectral-enrichment result
(M 7→14: cost fell, verification worsened).

## 3. The consistency stage (E-1001-3)

(i) **Thread residuals.** The native thread's
scaled pair-consistency residuals: max **4.192**
(the da1 V′-row), RMS 0.5586 over 630 rows —
the corrector's soft pair rows (weight ≤ 3 against
the feasibility hinges) leave the thread far from
a function's jet field, as in 997.

(ii) **Integrated fit.** The exact-consistency
parameterisation at K=91 (371 unknowns; consistency
5.6e-16 by construction): the comp-scaled lstsq fit
to the thread deviates by max **1.621** scaled
(RMS 0.4569) — the nearest consistent path is far
from the thread — and verifies at worst margin
**−48.57**, d3n −6.668, 1,508/1,810 (radius, rung)
pairs failing.

(iii) **Polish** (theta space; beta-continuation
A→D; depth targets 0.25/0.25; raw-margin residual;
W'''/taper/box rows in 997's forms). Stage A moves
(cost 1,843→755; endpoint verify 1,460/1,810 fail,
d3n −0.0046); **stages B–D then stall**: B 1,466/
1,810 (d3n −5.0e-4), C cost flat (1,419.9→1,419.7;
1,461/1,810), D **cost identical to its start**
(3,949.6→3,949.6 over 17 nfev; 1,461/1,810;
consistency 5.6e-16). Endpoint anatomy (one
deciding-form read, `p1001_anatomy.json`): 21/91
knots feasible at all rungs; 80/90 midpoints fail
at some rung; per-rung failures 141–150 of 181
radii at **every** rung including β=0. The
endpoint's feasible radii cluster at the left edge
and scattered right-tail points; **the island core
around the seed (r ≈ 24.1–24.5) — feasible
knotwise in the raw thread — is infeasible at
every consistent endpoint**: the projection/polish
destroys the core, 997's E-997-2b measurement
(−328.1) repeated at native resolution.

## 4. Arm 2 — beta-homotopy (E-1001-5): discharged
## as measured-empty

From the march's banked per-rung verify table (no
new evals): at **every** rung, the contiguous
feasible run containing the seed is ≤ 3 knots
(3 at rungs 0–1.125; 2 at β=1.25), and the longest
contiguous feasible run **anywhere** is also 3
knots (knots 32–34 at rungs ≤ 1.125; 45–47 at
1.25), against per-rung feasible counts of 38–44
of 91. There is no single-rung thread segment from
which a beta-homotopy could start — the premise is
empty in the strong sense, not only at the seed.
Under the registration's stated test, Arm 2 is
discharged without a march, on the record.

## 5. The D2 protocol (E-1001-6) — arm by arm

- (a) The Arm-1 march attempted all 91 knots
  natively. **DONE.**
- (b) The consistency stage was attempted from the
  native thread (integrated fit + polish stages
  A–D), with deciding verifications banked.
  **DONE.**
- (c) Arm 2 attempted, or discharged as
  measured-empty under E-1001-5's stated test.
  **DISCHARGED, on the banked per-rung record.**

The threading is therefore **bounded at native
resolution**, with the anatomy: the binding family
is the Type-I/D3 leg and the EC-margin leg jointly
on the consistency manifold — 997's mechanism,
confirmed in the march form: island depth lives on
ODE-inconsistent spike jets (sustained da2 ≈ +45,
dm2 ≈ +63, ds2 ≈ +125, first derivatives ≈ 0);
the trapezoid identity forbids sustaining them, so
the corrector can only land on the island where
the accumulated drift cycles back — the
period-~4-knot sublattice the march exhibits — and
on the consistency manifold the island's
cross-section is the near-degenerate ridge the
polish endpoints ride (d3n ≈ −5e-4, margins at
the −1 fold over most of the span). The failure is
present at β=0: not a speed effect.

## 6. Incidents (on the face)

- **I-1001-1** A runtime restart killed the march
  process after knot 82 was banked (the in-flight
  knot 83 was lost). The per-knot checkpoints were
  intact; the march resumed from the record and
  completed all 91 knots. No deciding read was
  affected — each knot's verification is banked
  with its checkpoint before the next knot starts.
- **I-1001-2** A runtime restart killed the
  consistency-stage process during stage D (stages
  A–C banked; stage D unbanked). On resume, stages
  A–C were skipped as banked and stage D restarted
  from stage C's theta, reproducing its interrupted
  starting cost exactly (3.9496e+03). No deciding
  read was affected.

## 7. Scope, receipts, and what remains

- **Scope of the bound**: the ANCHOR zone's
  Level-1 jet-path problem, extended span, full
  ladder, registered floors, in the HD build family
  on 982's host — now at K=46 (997) and K=91 native
  (1001), by collocation and by march. band_left,
  cf_17p4, doorway, band_right and deep were NOT
  threaded — their 991 stage-1 jet feasibility
  stands untouched, and no threading bound is
  claimed for them. β_op remains 1.0 (984's bound).
- **Consequence**: the fixed-shape past-c attack at
  the anchor is closed at native resolution; per
  the charge, the pose (992) carries the past-c
  question alone, and a build form that changes the
  island's parameterisation itself (999's line) is
  the other live route.
- **Reopening condition**: a global assembly of a
  different genus than march/collocation at these
  resolutions that produces a consistent anchor path
  the registered verifiers accept. Until one lands,
  the anchor threading stands bounded at this scope.
- **No member record** is banked; there is nothing
  for Gate-70. NO ledger append by this phase
  (verdict delivered to the parent only).
