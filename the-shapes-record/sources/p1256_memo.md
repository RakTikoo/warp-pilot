# Phase 1256 — continuation attack on the two open radii: memo

Registration: `p1256_registration.md` (entry 2451). Verdict: **K1p** —
exactly one radius cured via a branch and confirmed. Spend
{2 audits / 103,944 screens / 2,659 refined} vs caps
{40 / 400,000 / 8,000}. Full numbers: `p1256_verdict.json`.

## What was run

Every prior fit in the realisation line was a point solve from local
starts. This phase used a mechanism new to the line: **continuation** —
walk a solution branch in r from a cured neighbour, warm-starting each
step from the previous step's solution, solved with 1241's mp GN/LM
route (`p1241_common.solve`, clause-weight continuation stages, dps 40
iterate / dps 50 deciding) at 1241's bars (deciding DEV ≤ 3.0e-05,
EOM ≤ 1.0e-03; acceptance DEV ≤ 3.0e-06, EOM ≤ 1.0e-04). Four branches,
both directions to each target: B26L 2.55 → 2.6, B26U 2.6509739290 →
2.6, B27L 2.6509739290 → 2.7156185899, B27U 2.8406185899 →
2.7156185899. Step schedule (banked before running, `p1256_plan.json`):
initial |Δr| = 0.01, halving on failure, floor 0.000625, grow-back
min(2×landed, initial, remaining), final step exact onto the target;
per-step solve budget 300 refined, per-branch budget 1,500 refined.
Charge table banked before running (`p1256_plan.json`); one
append-only spend file (`p1256_spend.jsonl`, verified this phase's
own); cap guard inside the loop on every charge path; per-step records
banked and fsynced as they completed (`p1256_branch_<id>.jsonl`).

## Entry controls

- **EC-STACK** — pass (python 3.14.4, numpy 2.4.0, scipy 1.16.3,
  mpmath 1.3.0).
- **EC-BANKED** — pass at diff 0.0 for all three starts, 177 refined:
  2.55 replayed from the pre-fit z 1241's EC-FIT fingerprint-identified;
  2.6509739290 — the stage-2 file holds 17 candidates, the field
  record's z matches none, and exactly one (candidate 0) reproduces the
  banked endpoint summaries and z at diff 0.0; 2.8406185899 on both
  legs (the banked-z campaign summary replayed through the campaign
  fit's own stage form, and the acceptance polish replaying to its own
  start summary).
- **EC-STEP** — B27U passed the strict diff-0.0 form. The three
  stage-3b starts missed it by 2.0e-17…5.3e-17 and proceeded under
  **incident I-1256-1**'s amended criterion (see below).

## The cure: r = 2.6000000000 via B26U

B26U walked down from 2.6509739290: landed 2.6409739290 (dev 1.03e-05);
one failed step to 2.6309739290 (max row 6.9e-02); landed 2.6359739290
(halved step), 2.6259739290, 2.6159739290, 2.6059739290 (dev 3.1e-07);
landed the target with dev 1.865e-05 / E_σ 1.816e-05; the acceptance
polish (1241's form) improved the kept read to **dev_rel
6.8366889604115054e-06, E_over_sc [2.2e-17, 5.3e-18,
6.694188940185124e-06]** — deciding bars met. Acceptance strength was
NOT reached on the DEV row (6.84e-06 vs 3.0e-06); the cure is banked at
deciding-bar strength, the same basis as 1241's substituted cure at
2.8406185899 (also acceptance=False). The cured z's s0 component is
6.006 — inside the f64 window, no representability caveat.

B26L (from below) broke: landed 2.56, 2.57, 2.58, failed to 2.59,
landed 2.585, then failed at every halving to the floor with max rows
falling roughly ∝ step size (0.44 → 0.031), the DEV row failing. The
point-solve stationarity at 2.6 (1241: five starts, one endpoint) was a
one-sided basin property: the branch exists through 2.6 from above and
dies ~0.015 short from below.

## The open radius: r = 2.7156185899 — both branches break

- **B27L** landed 2.6609739290, 2.6709739290, 2.6809739290, then
  **broke at 2.6809739290**: steps toward 2.6909739290 failed at
  Δ = 0.01/0.005/0.0025/0.00125/0.000625 with best max rows
  2.697/3.412/2.484/14.32/0.9321 — O(1), non-monotone in step size;
  failing row at the floor: dev_rel 0.932.
- **B27U** landed 2.8306185899, 2.8206185899; the full step to
  2.8106185899 failed just over the EOM bar (1.280e-03, E_ψ climbing:
  6.08e-04 → 7.46e-04 → 7.91e-04 across the landings); landed
  2.8156185899 via halving; then **broke at 2.8156185899**: downward
  steps failed at every halving to the floor (max rows
  0.326/0.365/0.250/0.250/0.978); failing row dev_rel 0.978.

Every failed attempt exited on the solver's own stall at 61 refined,
never the 300 budget: at this solver form the branch does not extend
to 2.7156185899 from either side (last landings 0.0346 short from
below, 0.1000 short from above). The radius stands open — now the
record's only EOM-open radius.

## Confirmations (charged inside caps)

- **Joined-profile re-read** (1248's form; EC-RECORD at the four prior
  substitutions diff 0.0, EC-BASELINE at 12 unchanged knots diff 0.0,
  both pass): the cure **holds** at 2.6000000000 — dev_rel
  6.902301621218346e-06, E_over_sc [0.0, 6.4e-17, 6.694188940185123e-06].
  Profile maxima restated exactly: DEV max 9.994153961234171e-06
  (0 over bar, delta 0.0); EOM max 0.5293115353633052 at 2.7156185899
  (**1 knot over bar, was 2**); CONS max 1.0, 1,575 over, set
  identical (disposition stands). Changed knots: exactly the cured
  knot plus its two neighbours' cons fields.
- **Audit-debt re-read** (1245's form; samples A and B and the probe
  all pass): debt **4 / nonresidue 0**, the same radii as 1245's
  banked list, all Type-I residue family. Three radii bit-identical;
  at the cured radius itself the min margin moved −6.878375953947958e-12
  → −6.878442514413216e-12 (diff 6.66e-17, dust) because the audit now
  reads the substituted field — flagged on the verdict's face per the
  registration's interpretation rule; the debt list is unchanged.

## Incidents

- **I-1256-1** — EC-STEP's strict diff-0.0 form is cross-path for the
  stage-3b starts: 1231's stage 3b banked summaries computed from the
  fits' unrounded mpf endpoints, while the banked z's are those
  endpoints' float roundings (measured max diff 5.34e-17). Amended
  criterion (diffs ≤ 1e-15 + step-0 read at the deciding bars +
  EC-BANKED at diff 0.0) banked in `p1256_entry_controls.json` and in
  each branch record. No deciding read affected.
- **I-1256-2** — the clauses EC stage's first run crashed on a
  mirrored-driver path defect (banked-clauses path pointed into
  phase1248 with this phase's filename) after assembly + EC-RECORD had
  passed; fixed and re-run clean. The four EC-RECORD legs were charged
  twice (~350 screens / ≤4 refined, inside the banked totals).

## Standing after this phase

The realisation record for 982's member: DEV clean at all 1,636 knots;
EOM failing at exactly one radius (2.7156185899); CONS disposed as a
joining-form instrument property; audit debt 4, residue family, dust
scale. The formation objection remains discharged at K1p strength; no
member standing moves. 982's member, BREP and BREP2 remain **NOT
FTL-legal**; the continuum refusal is untouched. Continuation is
decided at 2.7156185899 from both directions at this solver form; a
further attack there needs a new mechanism or a new registration.
