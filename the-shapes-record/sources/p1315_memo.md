# Phase 1315 — Door 3's branch question: FOLD at λ ≈ 0.524

## Verdict: K2 FAIL — the branch FOLDS, characterised. Door 3's scoping arc is complete with its last question answered.

Charged at ledger entry 2563 (Rakshit, 2026-12-21: "Parallel checks
please"). Question queued at entry 2529: 1294's field-level solution
branch — does it FOLD between λ = 0.25 and 0.5, TERMINATE there, or
PASS through?

Answer, one level sharper than the question: the branch passes λ = 0.5
(an exact λ = 0.5 solution exists on it and was polished to
|F|_inf = 3.87e-25) and FOLDS at λ_turn = 0.5242068317563393, just
past 0.5. No point of this branch exists at λ > λ_turn: the full
priced source (λ = 1) is unreachable along 1294's host branch, and
PASSAGE does not occur. The fold also explains 1294's record: its
λ-fixed Newton stalled at λ = 0.5 because the fold sits at λ ≈ 0.524,
so the λ-fixed Jacobian is already near-singular at 0.5 (1294 measured
cond_inf 8.44e24) and the crawl direction is the fold's near-null
direction; the arclength corrector walks through the same region in
4 iterations per step.

## Entry controls

- EC-STACK: PASS (3.12.3 / 2.5.5 / 1.18.1 / 1.3.0 / 1.14.0).
- Spline self-check through 1294's own function: PASS.
- EC-1284: PASS at all 10 block points at diff 0.0 (all compared
  fields), exactly as 1294's EC-1284.
- EC-1294: FAIL on its letter at parts (b) and (c) iterations 8–10 —
  incident I-1315-1, diagnosed, bar NOT amended. The λ = 0.25 stage
  reproduced at diff 0.0 in full (history tail bit-exact, final
  |F|_inf = 1.7585262827598814e-28 = banked; solution banked at
  `p1315_lambda025.json`). The λ = 0.5 stage reproduced iterations
  0–7 bit-exactly and deviates from it8 at rel ~3.1e-13; the banked
  re-read deviates at rel 4.9e-14 (F_inf). Diagnosis: 1294's original
  λ = 0.5 run died at it8 and was completed by a resume driver from
  the it7 iterate banked as nstr-25 strings (1294's own incident
  I-1294-3); the banked it8–10 record therefore descends from a
  25-digit-truncated iterate, and bit-exact reproduction of it is
  impossible in principle. The deviation enters exactly at the resume
  boundary and nowhere else — the signature of the documented
  truncation amplified by the stage's conditioning, not of a
  code-path difference. The pose proceeded from the λ = 0.25
  solution, reproduced exactly — the continuation's actual
  foundation. Trivial-field λ = 0 control: |F|_inf = 3.14e-43.

## The pose (as stated in p1315_plan.json before solving)

Pseudo-arclength continuation of 1294's system verbatim (19
collocation points, 76 unknowns, C² not-a-knot splines, 1281's
constraints, source ρ_src = ρ_dem + λ·ρ_A, J_src = J_dem): extended
unknowns y = (u, λ); scaled variables with per-field scales (Ψ 1,
W1 3000, W2 1e-8, W3 1e-8; λ 1); secant predictor from the (0, trivial)
and (0.25, solution) points; damped-Newton corrector on
G = [F; t̂·(ŷ−ŷ0)−ds] with the EXACT affine λ-column
(∂H/∂λ = −16π·ρ_A, ∂M/∂λ = 0 — assembled by algebra, verified once
against central FD at the start: max abs diff 2.78e-45); tolerance
|F|_inf ≤ 1e-24 AND |N| ≤ 1e-24 (1294's solver strength); adaptation
ds ×1.5 on fast success (Δλ ≤ 0.20 cap), ds/2 on failure, floor
ds0/64; classification FOLD on a tangent λ-component sign change with
follow-through, TERMINATION on corrector failure at the ds floor,
PASSAGE on the λ = 1.0 crossing polish; dist read at
classification-relevant points.

## The continuation's course

Seven accepted steps from λ = 0.25 (plus the two banked anchors at
λ = 0 and 0.25); every corrector converged in exactly 4 iterations;
no step failed, no halving occurred, the ds floor was never
approached:

| point | λ | \|F\|_inf | tangent λ-comp |
|---|---|---|---|
| 2 | 0.292784 | 3.79e-27 | +0.1229 |
| 3 | 0.351424 | 1.87e-40 | +0.1124 |
| 4 | 0.425486 | 7.22e-39 | +0.0946 |
| 5 | 0.494316 | 3.82e-34 | +0.0659 |
| 6 | **0.524207** | 3.49e-32 | +0.0286 |
| 7 | 0.512320 | 9.48e-32 | **−0.0114** |
| 8 | 0.459415 | 3.97e-32 | −0.0506 |

The tangent's λ-component decreases monotonically along the whole
course and changes sign between points 6 and 7. Point 8 is the
follow-through step: λ = 0.459415 < λ_turn − 0.05 = 0.474207 with
t_λ = −0.0506 — the turned branch descends in λ while the field
continues in arclength. The fold is a genuine branch turn, not a
corrector artefact; TERMINATION is excluded by the record (the
branch continues past the fold).

At the upward crossing of λ = 0.5 (between points 5 and 6) the
λ-target polish through 1294's verbatim Newton CONVERGED from the
branch side: 2.393e-01 → 1.837e-02 → 4.362e-03 → 5.994e-04 →
2.159e-05 → 3.251e-08 → 7.421e-14 → 3.866e-25 (all damping 1.0,
quadratic tail). The exact λ = 0.5 field is banked in
`p1315_branch.json` (`crossed_05`).

Turning point, characterised: λ_turn = 0.5242068317563393 (the
max-λ accepted point), bracketed by accepted points λ = 0.494316
(t_λ = +0.0659) and λ = 0.512320 (t_λ = −0.0114); the branch's true
maximum λ is ≥ 0.5242068317563393, with the fold inside that bracket.

Neighbourhood (1294's dist, bound 0.25), read at the
classification-relevant points: at the λ = 0.5 polish point
dist_max = 1.655; at the turning point dist_max = 2.765. The branch
runs far outside the host neighbourhood well before the fold — the
same outward run 1294 saw in its crawl (dist to 0.755 at the stall).
The fold classification does not depend on the neighbourhood, but
every solution on this branch at λ ≥ 0.5 is a far-from-host object,
reported as measured.

## Verdict against the registered bars

K1p (PASSAGE to λ = 1.0 with a converged field passing at the block
points) does not fire: the branch folds at λ ≈ 0.524 and no λ = 1
field exists on it to read. K2 fires on its letter: FOLD,
characterised — turning point located and bracketed, follow-through
banked, the λ = 0.5 existence and the stall anatomy explained,
neighbourhood departure measured. Door 3's scoping arc is complete:
1284's pointwise map, 1291's joining anatomy, 1294's field-level
record, and now the branch classification — the constraint system's
host branch, in this spline family on this grid, tops out at
λ ≈ 0.524 of the priced source.

## Spend and guards

{0 audits / 25,688 screens / 97 refined} against caps
{40 / 120,000 / 6,000}. One append-only spend file
(`p1315_spend.jsonl`), this phase's own, verified before first
charge; the cap guard read the cumulative file inside the loop on
every charge path including per-call library charges; projection
guards before every assembly and stage; no breach, no exploratory
uncharged evaluation. Charge table stated in the plan before
running. JSON only, no pickle. The ledger was not touched.

## Incidents

I-1315-1 (entry control; diagnosed; bar NOT amended): as above —
EC-1294's letter fails only where 1294's own banked record passed
through its documented nstr-25 resume truncation (I-1294-3). No
other incidents; no process deaths; the continuation driver ran to
completion in one pass and banked every accepted point as it went.

## Scope and what remains

A continuation study of one branch of one pose on a test host: the
branch through the trivial field, in 1294's spline family on the
19-point grid. Not decided: whether a different branch reaches
λ = 1; a finer grid or different basis is a different pose. 1284's
inner band, ∇ᵃT_ab = 0, other angles and betas remain unposed on
this front, which now rests on its finished record. Nothing here is
a member or a continuum statement; nothing here uses or seeks
negative energy. BREP and 982's member remain NOT FTL-legal at
every outcome.

## Files

- `results/p1315_plan.json` — pose, charge table, bars reading (stated before running)
- `results/p1315_entry_controls.json` — EC record incl. the I-1315-1 diagnosis
- `results/p1315_lambda025.json` — the reproduced λ = 0.25 solution (the foundation)
- `results/p1315_branch.json` — the full branch record (points, polishes, fold)
- `results/p1315_characterisation.json` — dist reads at the turning and λ = 0.5 points
- `results/p1315_spend.jsonl` — the append-only spend record
- `results/p1315_verdict.json`, this memo
- `work/p1315_lib.py`, `work/p1315_ec.py`, `work/p1315_cont.py`, `work/p1315_char.py`
