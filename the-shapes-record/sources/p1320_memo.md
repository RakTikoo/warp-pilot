# Phase 1320 — Memo: the target homotopy (stage-0 kill-test, disc realisation)

**Verdict: BETWEEN BARS — the μ = 0 control failed; the ladder never
started.** Spend {0 audits / 0 screens / 235 refined} vs caps
{40 / 120,000 / 4,000}.

## What was posed

1318 fixed the disc's obstruction as a basin fact: the sector span is
complete at all six points (unreachable component exactly 0.0), the
linearised correction exists, and every restart chain stalls. This
phase kill-tested the classical remedy — a homotopy in the target —
at the disc's closest point, side_k16 (1298's side-band +peak aim at
k = 16; floor dev_rel 0.0652 under both protocols, its chain
reproducing the floor exactly; DEV least-reachable direction pure
T_11). The demanded tensor was interpolated,
T(μ) = T_host + μ·(T_written − T_host), through `rows_mu` —
`rows_host` with only the DEV target and its normaliser homotoped,
every sector term on the written context verbatim. The pose, the
ladder {0.05, 0.1, 0.2, 0.35, 0.5, 0.7, 0.85, 1.0}, the bisection
discipline, the budget rule and the classification rules were all
stated in `p1320_plan.json` before solving.

## Entry controls (all pass, 32 refined)

EC-STACK exact. EC-1231: 1231's system reproduced on its banked
control points at diff 0.0 (EC-MP-3 with the identified phase1011
z source, near-miss and negative controls failing as required;
EC-MP-2 at diff 0.0; the general-point generalisation at diff 0.0).
EC-1318: 1318's banked best at side_k16 reproduced through 1318's
own code path — context validation, λ, rows_full extra and the FD
Jacobian all at diff 0.0, and the deciding summary reproduced
**exactly** (worst relative diff 0.0; the I-1312-1 amended form was
held in reserve and not needed). The endpoint limb was exact:
`rows_mu` at μ = 1 is `rows_host` at diff 0.0, so the homotopy's
μ = 1 end is 1318's system identically.

## The control, and why the phase ends there

The plan stated, before solving, how the registration's μ = 0
control would be met — and named the gap on its face: no banked z
solves the μ = 0 system in this pose (at z = 0 every sector
vanishes identically, so the host's tensor is not "already solved"
by any trivial data here; the demanded tensor is interpolated
while the sector machinery stays on the written geometry). The
control was therefore a control *solve* at μ = 0, from two stated
starts, gated before the ladder.

The baseline read at the seeded zero start shows why the trivial
end is not trivial: dev_rel is already small (0.0233 — the host
tensor's DEV components are small against its own scale
λ(0) = 2.796, whose maximum sits in a non-DEV component), but the
EOM rows are O(1) (E_φ/sc = 1.0, E_ψ/sc = 0.694, E_σ/sc = 0.694),
because their scales are built from the near-zero jets themselves
(E_abs ~ 1e-10 against scales ~ 1e-10).

- Start (a), seeded zero: 94 evals, max_iter 60 (not
  budget-reduced). The fit traded DEV against the EOM rows and
  ended worse on DEV than the baseline (dev_rel 0.0593), with the
  max row pinned at the E_ψ row ≈ 0.6937 from the seed onward,
  creeping down ~1e-7 per iteration at the cap — an
  iteration-floor, honestly noted, under the plan's stated
  protocol. Over the bars by 1,976× (DEV) and 694× (EOM).
- Start (b), 1318's banked best z: 68 evals, stalled flat from
  iteration 13 (solver stall exit). dev_rel 2.93, E_σ row 0.988
  binding. Over the bars by 97,686× and 988×.

Neither start reached the deciding bars, so per the plan the
control FAILED, the ladder never started, and there is no branch
to classify as REACHES, FOLDS or ENDS.

## What this decides

In this pose there is no trivial end to continue from. Along the
demand path the target's scale collapses (λ = 187.14 at μ = 1 →
2.80 at μ = 0), and at the small end the written geometry's sector
machinery — whose terms live at the written scale (the χ sector
alone reaches iu_max 135 at 1318's best) — must cancel to a target
~66× smaller while satisfying EOM rows whose scales shrink with
the data. The measured obstruction at μ = 0 is the E_ψ row jointly
with DEV. This does not show that no solution branch exists, and
it does not classify a branch: it shows the homotopy's premise is
false for the target homotopy posed on the written geometry's
sectors under the verbatim relative bars. The homotopy form, as
posed, does not reopen the disc's realisation line; the basin wall
stands on 1318's record, and this route joins the priced routes
to it with its failure mode named — *no trivial end*. A differently
posed homotopy (interpolating the geometry with the demand, or an
absolute-scale bar at the small end) would be a different phase;
it is not charged here.

## Incident

I-1320-1: the row normalisation is singular wherever a sector's
EOM scale vanishes identically (E_ψ scale at ψ1 = ψ2 = 0; E_σ
scale at s1 = s2 = 0 with zero box) — in `rows_host` as in
`rows_mu`. The first launch died inside the baseline call at
exactly z = 0; the second at an incompletely seeded start. The
machinery's seeded-zero convention (1e-9 on φ0, φ1, ψ1, s1, from
1312/1318 start construction) was adopted, and the baseline was
banked on the third launch. Both crashed evaluations (counted in
N_EVAL, never drained) were charged on resume (2 refined,
disclosed), as were two context rebuilds (12 each). No deciding
read was affected.

## Scope

A stage-0 kill-test at one point on a test host, gated at its
control. Nothing here uses or seeks negative energy or any sector
outside the live list. BREP and 982's member remain NOT FTL-legal
at every outcome. The ledger was not touched by this phase.
