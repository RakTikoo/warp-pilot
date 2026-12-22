# Phase 1259 — memo: the sub-cell variation anatomy of SR2

Charge: ledger entry 2457. Registration: `p1259_registration.md`.
Plan (object, decomposition, instrumentation, write anatomy, charge
table, bars mapping — all stated before running): `p1259_plan.json`.
Records: `p1259_anatomy.json` (416 sub-cell records with the bound's
internal decomposition), `p1259_entry_controls.json`,
`p1259_spend.jsonl`. Verdict: `p1259_verdict.json`.

## The question

1257 refused cell SR2 (L16 cell, r [24.218, 24.2195]) on the centred
pair background on the bound side only: the sampled side was fully
clean (sampled_m +2.7363994279235277, sampled_D +0.35717877100697953)
yet B_m = 99.252. 1254 had found that the bound's binding feature
switches identity inside a cell as the shape varies. This phase
measured the bound's anatomy directly: decompose SR2 dyadically
(halvings in r and θ; L1 2×2, L2 4×4, L3 8×8 per θ column; sub-cell
r-widths 0.00075 / 0.000375 / 0.0001875) and record, per sub-cell, both
legs' B, the sampled minima, and the location of the attaining
(max-variation) feature against the background writes intersecting the
cell — the narrow resident group at L16 (centre 24.2186185899, width
0.0002, support [24.2185185899, 24.2187185899]) and the centred M2 pair
group at L16 (same centre, width 0.0015, support
[24.2178685899, 24.2193685899]). The bound was decomposed from the same
cached point values cell_record itself used (which component attains
B — SAFETY·Taylor vs secant; the five Taylor terms; the attaining
secant pair / extremal stencil point), at zero extra uncached reads on
every record.

## Entry controls

EC-STACK banked. EC-CELL PASS at diff 0.0: all four SR2 records (both
betas, both θ columns) reproduce 1257's banked sampled_m, B_m,
sampled_D, B_D and slack_min exactly through `p1206_lib.cell_record`
(dps 50). Tag P1259-PAIRBG read-back verified before any read; the
first read cost 21 > 0 (no I-1251-2 signature). Cost 78 refined.

## What the anatomy shows

**1. The bound does not fall under refinement — it grows.**
Max sub-cell B across the levels (β = 1.0; β = 0.1363 identical to
three figures):

| level | max B_m | ×whole (99.252) | max B_D | ×whole (55.741) |
|---|---|---|---|---|
| L1 | 169.85 | 1.71 | 112.26 | 2.01 |
| L2 | 105.81 | 1.07 | 30.47 | 0.55 |
| L3 | 974.96 | 9.82 | 2191.99 | 39.32 |

The median sub-cell B_m does fall (86.8 → 7.5 → 4.0) — most of the
cell is quiet — but the maximum, which is what a decomposition
certificate must clear in every sub-cell, rises: 48 of 128 L3
sub-cells exceed the whole-cell B_m. No sub-cell at any level
certifies (0 of 416 records with slack_min ≥ 0). There is no
certification scale in the refining direction.

**2. The attaining feature sits at the writes at every level.**
At every level maximum, both legs, both betas, B is attained by the
Taylor component (the secant attains in 136 of 832 leg-records
overall, never at a level maximum), and the attaining stencil point
lies inside the M2 pair's support — class IN-WIDE — never in the open
cell (the only open r-region in SR2 is (24.2193685899, 24.2195]) and
never inside the narrow group's support. The variation at the maxima
is purely radial (Lt = Ltt = 0). At L1 and L2 the max-B_m attaining
point is r = 24.21846875; at L3 the maximum sits in the bottom r-strip
(r ∈ [24.218, 24.2181875], all 16 θ sub-columns, attaining stencil
point r = 24.218046875) with Lr = 5.20e6 and Lrr = 2.22e11 (m leg) —
the two radial Taylor terms contribute almost equally (243.8 and
243.6), the signature of a margin function varying on a scale at or
below the stencil width there. The variation concentrates at the
write structure and sharpens as the decomposition resolves it.

**3. The sampled side is not clean inside SR2 either — a new
pointwise fact.** The whole-cell 3×3 grid reads +2.736, but the finer
grids find Type-I points with negative margins inside the cell: min
sampled_m −4.859 at L1/L2 and −16.165848930674183 at
r = 24.21846875, θ = π/2 at L3. Every L1 and L2 sub-cell, and 96 of
128 L3 sub-cells (both betas), contains a negative sampled point. The
margin function oscillates radially between the deciding grid's
nodes (r = 24.218 / 24.21875 / 24.2195 read clean; the inter-node
radius 24.21846875 reads −16.17). The D leg's sampled side stays
positive at all levels (min +0.00308 at L3). So on the pair
background, SR2 fails pointwise at fine sampling, not only on the
bound — the same species of fact 1257 found inside SR1 (there at an
off-plane point), here on the m leg at inter-node radii.

**4. The control agrees.** SR1 on the SPLIT base (whole-cell B_m
37.739, sampled_m +1.449): max B_m 456.17 at L1 (12.09×) and 128.55
at L2 (3.41×); max B_D 293.14 (3.77×) and 173.53 (2.23×); attaining
features inside write supports at every level; sampled side degrades
the same way (min sampled_m −9.5225 at r = 24.216875). Control L3
was cap-stopped at projection by the guard, as registered
(cumulative 5,874 + projection 2,816 > 8,000).

## Verdict against the registered bars

**K2 FAIL — indecisive on the registered patterns, reason named:
CONCENTRATION-WITH-GROWTH.**

- SPREADING is refuted on every limb: no monotone fall (the m-leg
  maximum rises overall, 99.25 → 974.96), no factor-≥5 fall by L3,
  and the attaining feature is never in the open cell.
- JET-CONCENTRATED holds its location limb at every level but fails
  its registered factor-2 magnitude limb at L3 (9.82× m leg, 39.32×
  D leg) and marginally at L1 for the D leg (2.014×). The bar was
  not amended after the numbers were seen.
- The measured pattern is a third one: the bound concentrates at
  the writes and grows under refinement. In substance this confirms
  and strengthens the direction of the parent's theory (entry 2457)
  — the variation is jet-carried at every scale probed, and no
  decomposition of this certificate form at L1–L3 certifies this
  cell — while falsifying the theory's precise factor-2 form. The
  refined-decomposition licence (which required SPREADING) is NOT
  granted.

## Spend and incidents

Spend {0 audits / 0 screens / 5,874 refined} vs caps
{40 / 120,000 / 8,000}. By stage: EC-CELL 78; L1 282; L2 904;
L3 1,712 + 1,712; control L1 282; control L2 904. The cap guard read
the cumulative spend file before every block and every record; the
control's L3 block was refused at projection, as registered.

I-1259-1 (instrumentation note): the decomposition's recomputed B
differs from cell_record's banked B on 211 of 832 leg-records by a
float-rounding residue (max relative 4.16e-16 — one-ulp scale, a
comparison-class agreement from re-summing the Taylor expression).
No deciding read rests on it: every deciding B in this memo is
cell_record's own output. Decomposition cache consumption was 0
uncached reads on every record, as designed.

## Scope

A measurement of one cell's bound anatomy plus a control. It
certifies nothing, defends nothing, and moves no standing. BREP,
the pair background and 982's member remain NOT FTL-legal at every
outcome. What it decides: a refined-decomposition certificate
attempt on SR2 is not licensed, and the certificate's refusal of
this cell is not a coarse-grid artefact — refinement makes both
the bound and the sampled side worse.
