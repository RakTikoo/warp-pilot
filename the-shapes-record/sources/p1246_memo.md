# Phase 1246 — the divergence-constrained fit (a stage-0 scoping of 1231's CONS closure)

**Verdict: K2 FAIL.** Charged by ledger entry 2431; registration
`p1246_registration.md`; verdict record `p1246_verdict.json`. CONS is immovable
under the divergence-constrained construction as well, at the window tested:
the joint fit — with the interpolant's divergence inside the least-squares
system as registered cons rows — moved cons at **0 of 5** interior knots
(relative movement ≤ 1.3×10⁻¹⁰, i.e. solver noise), while DEV/EOM held at
their deciding bars at every window knot. Per the registered K2 clause, CONS
rests as instrument-disposed with the constrained attempt banked; the
realisation record stands as 1242 left it. Fits were read, not substituted —
no banked record changed. 982's member and BREP remain NOT FTL-legal at every
outcome; the continuum refusal and Gate-69 clause (3) are untouched.

## The window (named on the record before any fit read)

Seven consecutive knots from 1231's stage-3 diagnostic, banked in
`p1246_window.json` before any fit: **9.4406185899, 9.4509739290,
9.4656185899, 9.4906185899, 9.5009739290, 9.5156185899, 9.5406185899**;
interior (cons-row) knots = the middle five. Selection basis: every window
knot at the DEV/EOM deciding bars (dev_rel ≤ 2.87×10⁻⁶, EOM ≤ 4.34×10⁻⁹ on
the banked updated record) with the cons instrument saturated in **stratum
B** (0.999 < cons < 1.0; reads 0.99936–0.99975) — the polish-inert class, but
not the rounding-pinned stratum A (cons == 1.0 exactly), whose invariance
1231's probe already anatomised. Scope honesty: this phase tests the
construction where the read is arithmetically movable; the K2 closes the
construction on that subclass. Stratum A needed no retest — its anatomy is
banked.

## Entry controls

**EC-DIAG PASS at diff 0.0**: the window reads were reproduced through
1231's route (record assembly + clause reads) against all three banked
sources — 1242's updated-record reads, 1231's stage-3 diagnostic, and 1231's
stage-4 clauses — at all 9 keys read (7 window + 2 flank knots). EC-STACK
recorded (python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 / mpmath 1.3.0). The
fit machinery was additionally validated before any solve: this phase's
DEV/EOM row replication vs 1231's `knot_rows`, and the cons-row replication
vs the clause read at the banked z's, both at diff 0.0.

## The joint fit

System: per window knot the DEV row (÷3.0×10⁻⁵) and three EOM rows
(÷1.0×10⁻³) replicated from 1231's `knot_rows`; per interior knot one cons
row — 1231's `cons_signed_at` verbatim (signed worse-side ratio at h0/2 on
the local 3-knot profile, equal to the global read at interior knots by
Hermite locality). All 77 window z's free together; grouped FD Jacobian
(disjoint row supports, 3 FD evaluations per Jacobian); stage-3-form
reweighting ladder, ≤3 attempts.

**Jacobian diagnostic at the start point (banked in the fit record):** the
cons rows are NOT gradient-blind at stratum B — cons-row norms 2.42–6.83,
cons block norm 10.67 at rel_step 10⁻⁶ (4.28 at 10⁻³) — in contrast to
stratum A's exact jet-invariance. The scaled DEV/EOM block norm is ~1.04×10⁹.

**Attempts** (all feasible, all terminating at the start point's reads):

| attempt | cons weight | nfev | interior cons sum | knots halved |
|---|---|---|---|---|
| 0 | ×1 | 27 | 4.9979993635066 | 0 |
| 1 | ×4 | ~27 | 4.9979993634331 | 0 |
| 2 | ×16 | ~27 | 4.9979993633911 | 0 (chosen) |

Joined-profile re-read of the chosen attempt, cons before → after at the
interior knots: 0.99944276 → 0.99944276, 0.99953820 → 0.99953820,
0.99964814 → 0.99964814, 0.99967320 → 0.99967320, 0.99969707 → 0.99969707
(ratios 0.99999999987–1.00000000002). DEV/EOM held at every window knot
(dev_rel ≤ 2.88×10⁻⁶ vs bar 3.0×10⁻⁵; EOM ≤ 1.29×10⁻⁶ vs bar 1.0×10⁻³).

The null is not solver paralysis: attempt 2's point genuinely moved inside
the feasible set — at 9.5156185899 DEV improved 2.81×10⁻⁶ → 1.54×10⁻⁷ while
EOM rose 1.32×10⁻⁸ → 1.28×10⁻⁶, and at 9.5406185899 EOM rose 2.95×10⁻⁷ →
1.22×10⁻⁶ — yet cons did not move at the fourth significant figure, let
alone halve. The directions that keep DEV/EOM at their bars are
divergence-neutral at this window to solver precision: whatever cons
reduction the linear model prices is cancelled by the DEV/EOM rows'
stiffness (block norms ~10⁹ vs ~10). Even at cons weight ×16 the solver
found no feasible trade. That is the registered K2 anatomy — *movable only
by breaking DEV/EOM*, with no feasible trade found on the ladder.

## Controls

**Polish control P** (the registered control): 1231's banked Picard polish
form (`resolve_knot` verbatim), Gauss-Seidel over the 7 window knots. It
found **no feasible point at any window knot in 3 reweightings**
(applied = False at 7/7) — on this class the polish record now stands at
0 cures in 26 attempts programme-wide (1231's 19 + these 7). Its joined
re-read is the banked profile itself: cons ratio exactly 1.0 at every
interior knot. The control does not match any movement because there is no
movement to match; the attribution clause is moot.

*Registration discrepancy, on the record:* the registration describes the
polish control as "(no cons rows)", but the banked stage-3 polish form
carries a per-knot cons row as its 7th row. Both readings were run. Control
P above is the banked form verbatim and is the control the verdict is
judged against. **Control J0** (supplementary): the joint machinery with
the cons rows removed — cons ratios 1.0 ± 3.2×10⁻¹⁰, 0 of 5 halved, i.e.
the unconstrained joint refit also leaves cons exactly where it was, so
the fit's null is not an artefact of the cons rows' presence in the
system.

## Spend vs caps

**4 audits / 226,894 screens / 0 refined** against caps {40 / 400,000 /
6,000} — inside on every axis. One append-only spend file
(`p1246_spend.jsonl`), verified as this phase's own before first charge;
the cap guard read the cumulative file inside the loop on every charge
path, including the per-call library counter drained at every unit
boundary (charge table banked before any charged evaluation,
`p1246_charge_table.json`). Guards hard; no breach, no softening.
Per-attempt records banked as they completed.

## Incidents

- **I-1246-1 (restart):** the first controls launch was killed by a service
  restart before any polish knot completed — no charges had been drained
  and nothing was banked from it; the stage was relaunched clean and
  re-charged what it ran. No deciding read affected.
- The p752 RuntimeWarning in the driver logs is the lineage's known
  inherited incident; all deciding reads are finite clause reads
  reproduced at diff 0.0 at entry control.

## What this closes, and what it does not

It closes the named CONS closure's untested construction: putting the
divergence in the fit itself does not move the conservation clause at a
representative saturated window, under the registered solver family and
reweighting ladder, in float64. CONS rests as 1231 settled it — a
joining-form property of its instrument — now with the constrained attempt
banked alongside the per-radius fits and the inert polish. It does not
prove that no divergence-constrained construction anywhere (another
window, another step size, exact arithmetic) could move the read; it was
registered as a stage-0 scoping on one window and is reported as exactly
that. Any further CONS work would have to address the instrument itself
(1231 measured its slope term is not h-converged), not the fit — that is a
new registration's question, not this phase's remainder. Nothing else
remains in this phase.
