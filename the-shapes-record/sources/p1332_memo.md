# Phase 1332 — Memo: B r = 24.235 — diagnose the non-regularity, then slice it

**Verdict: K2 FAIL.** Stage 0 named the obstruction — a single
component, index 10 (s2), is flat_big at the banked best — and stage 1
ran 1322's sliced re-pose on it across the full ladder: **no slice
met the deciding bars at all**, degenerately or otherwise. The floor
over held s2 bottoms at score 1.7328e-02 (s2 = +1), ~578× the DEV
bar. The point rests on a sharper fact than "resists everything":
its DEV residual is concentrated in T33, the σ sector must supply
it through s2, and s2's Jacobian column is flat at this radius, so
the solver cannot move s2 off the host's own jet value — and
freeing the other ten components at any fixed s2 stalls ≥ ~500×
above the bar. Pointwise realisation of the tiled host stands at
25/30 with regular data; this point is not one of them.

Registration: `p1332_registration.md` (ledger entry 2599; on
Rakshit's "Ok do all"). Plan: `p1332_plan.json`, stated before
running.

## The question

B r = 24.235 (class B, β = 0.1363, placement C's tiled host) is the
realisation line's named remainder: the single non-regular best of
1312 (dev_rel 0.8318, Jacobian cond 4.86e12), resisting every start
in 1312 and 1317 and excluded from 1321 for that reason. The
standing note said it "needs its own idea; the slice instrument
does not obviously apply, its character is not a runaway." That
judgement was made without reading *which* regularity limb fails.
This phase's idea: diagnose first, then slice the offending
component if there is one.

## Entry controls (all pass before the pose; 30 refined)

- **EC-STACK**: versions equal the banked record.
- **EC-1231**: replayed through the identical code path as
  1317/1322/1323's (itself 1312's EC-1307a) — every comparison at
  diff 0.0 (EC-1231a tries, EC-1231b max abs diff 0.0, EC-1231c
  generalisation all 0.0); identified source again the phase1011
  field-record z. 11 refined.
- **EC-1312**: this point's banked record reproduced through 1312's
  own code path in the I-1312-1 stored-record form as amended by
  I-1317-2 / I-1322-1 and stated in the plan before running. In the
  event every limb reproduced at **diff 0.0 exactly** — validation,
  the rows_full extra, the deciding summary, the Jacobian colnorms
  and cond/eigenvalues all exact (worst mixed-tolerance ratio 0.0
  on every limb); the regularity block recomputed from the stored
  z and colnorms equals the stored block exactly, and from the
  fresh colnorms agrees. (No dust-entry amendment was needed: this
  point's banked z is not a runaway, so its stored record is
  float64-faithful.) 19 refined.

## Stage 0 — the diagnosis (19 refined)

A fresh dps-50 re-read of 1312's banked best z (the
S_sigma_unconditional best) through the lineage code path. The
deciding summary at the banked best reproduces exactly:
dev_rel **0.8317803184979327**, E_over_sc [0.80202, 0.32557,
0.02067]. The registered regularity test, limb by limb:

- **max|z| limb: PASSES.** max|z| = 183.56093567891543 ≤ 1e3,
  at index 10.
- **flat_big limb: FAILS at exactly one index.** Index **10 (s2)**:
  |z₁₀| = 183.56093567891543 ≥ 1e2 with FD-Jacobian column norm
  **0.007703555004760205**, against a flatness threshold of
  1e-6 × max column norm = 947.2734042218052 (max column norm
  947273404.2218052, a ψ-sector column). No other index is
  flat_big; index 10 is the unique index above 1e2.

Per the plan's naming rule, a **single dominant offending
component is named: index 10 (s2)**, and stage 1 was armed. The
anatomy behind it, from the banked record's full residual: the
point's DEV failure is concentrated in one component — full_dev_rel
has T33_dev = −0.8318 (and T02_dev = 9.27e-05, everything else
≤ 2.05e-04) — and the σ sector's iu_max equals λ itself
(0.30838 vs λ = 0.30839): the σ sector carries the target's whole
norm and misses on T33. The banked best's three σ components equal
the host's own jets to float64 (s0 = 1.476e-06, s1 = −0.015312,
s2 = −183.560936 = the host σ″ jet): the best data set is the
unmoved σ seed — with a column that flat, the fit had no gradient
to move it with.

## Stage 1 — the slice (2,293 refined)

1322's sliced re-pose verbatim on index 10: s2 held at the ladder
**0, ±0.1, ±1, ±10, ±30, ±100, ±300, ±1000** (centre 0, 1322's
values and order; −100 and −300 bracket the banked −183.56), the
remaining 10-unknown system solved from the banked best with index
10 replaced, S1 fresh-Jacobian sliced fit and S2 restart on a miss,
dps-50 deciding reads, reporting block and verbatim regularity on
any bar-meeting z. All 15 slices ran both fits; **no fit was
budget- or eval-capped**; no start or endpoint met the deciding
bars, so no reporting block ran and no degenerate hit occurred.

| held s2 | start score | best dev_rel | best max E | outcome |
|---|---|---|---|---|
| 0 | 9.999e-01 | 1.554e-01 | 1.549e-01 | not solved |
| +0.1 | 1.001e+00 | 2.666e-01 | 2.797e-01 | not solved |
| −0.1 | 9.994e-01 | 1.334e-01 | 1.639e-01 | not solved |
| +1 | 1.005e+00 | **1.733e-02** | 1.723e-02 | not solved |
| −1 | 9.945e-01 | 3.813e-02 | 4.306e-02 | not solved |
| +10 | 1.054e+00 | 1.225e-01 | 1.082e-01 | not solved |
| −10 | 9.455e-01 | 8.671e-02 | 9.690e-02 | not solved |
| +30 | 1.163e+00 | 9.168e-02 | 8.267e-02 | not solved |
| −30 | 8.365e-01 | 1.703e-01 | 1.920e-01 | not solved |
| +100 | 1.545e+00 | 5.557e-01 | 3.207e-01 | not solved |
| −100 | 8.020e-01 | 3.697e-01 | 3.256e-01 | not solved |
| +300 | 2.634e+00 | 1.513e+00 | 8.009e-01 | not solved |
| −300 | 1.466e+00 | 1.466e+00 | 8.020e-01 | not solved |
| +1000 | 6.447e+00 | 4.300e+00 | 3.759e-01 | not solved |
| −1000 | 5.279e+00 | 2.559e-02 | 7.375e-03 | not solved |

The floor course has a clean shape: slicing s2 away from its
banked value and re-solving improves the floor up to ~48× (0.832 →
0.0173 at s2 = +1; the runner-up is s2 = −1000 at 0.0256), but it
stalls there at **every** held value — the remaining gap is not
the held value. At the best slice the fit re-runs the *free* σ
value component s0 to 3291.6 (with E_psi = 0.01722 and dev_rel
0.01733 binding): the runaway direction exists in the free system,
but nothing here approaches the bars, so — unlike 1317/1321's
points — there is no bar-meeting branch whose regularity was the
only question. This point is unsolved first and non-regular
second; the slice instrument answered the question it was given
(the held value is not the obstruction) and the diagnosis named
the real one (a flat column at a large host-jet value, with the
residual concentrated in the one DEV component that column feeds).

## Bars

- **K1p: NOT MET.** No slice solves with regular data; the line
  does not rise to 26/30 on this point.
- **K2: MET on its letter.** Stage 0 named a sliceable component
  and the ladder met both bars not at all — with the branch
  character banked (the floor course above) and the obstruction
  named (flat s2 column; T33-concentrated residual; unmoved σ
  seed). The point rests on that sharper fact.
- **Between: NOT MET.** The diagnosis did not split (singleton),
  and no slice met the bars on any sub-window.

## Spend

{0 audits / 0 screens / **2,342 refined**} vs caps {40 / 120,000 /
2,500}: ECs 30 (EC-1231 11 + EC-1312 19) + stage 0 diagnosis 19 +
stage 1 pose 2,293 (host_context 6 + 15 slices, 2,287). No fit hit
its evaluation cap, no slice was budget-cut, and every charge
passed through the cap guard on this phase's own spend file. No
incidents.

## What remains

Nothing in this phase. Programme-level: the tiled host's pointwise
realisation stands at 25/30 with regular data. The three
remainders are the two class-A basin points (A r = 24.17925 /
24.17975, exact fixed points of the restart map, stage-1-clean)
and this one, now with its obstruction named: a flat s2 column at
the host's σ″ jet value with the DEV residual concentrated in T33.
A regular solution on a branch the sliced fits from the
banked-best start cannot reach is not excluded, and nothing here
claims otherwise. A pointwise solution is not a field, a
construction, or a member; nothing here is FTL-legal, and BREP and
982's member remain NOT FTL-legal.

Records: `p1332_plan.json`, `p1332_entry_controls.json`,
`p1332_diagnosis.json`, `p1332_slices.jsonl` (per slice, with full
z's and traces), `p1332_points.jsonl`, `p1332_spend.jsonl`,
`p1332_verdict.json`, this memo. The ledger was not touched by
this phase.
