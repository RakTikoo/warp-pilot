# Phase 1255 memo — THE INTER-ANCHOR SCREEN (CONTINUUM LINE)

**VERDICT: K1p POSITIVE ON THE REGISTERED LETTER —
WITH THE MECHANISM CORRECTION ON THE FACE.** Five of
five confirmed variants read TRUE inter-anchor
D3n ≥ F = 1e-08 at ALL six fitted radii with centre
conditions passing (best confirmed true floor
0.0276428757213 at β = 1.0) — the letter of K1p is
met. But the floor does **not** move with θ, which
was K1p's stated meaning: the design reads at every
fitted radius are bit-identical across the whole
design grid, and the pure slice background alone
reproduces them at diff 0.0. The lift is the
background's — 1193's RSPLIT-D write list + HDN-4
at V[2], banked since 1193/1204 — not θ's. K2's
letter fails (the floor is 0.0276, not dust) while
its θ-invariance clause is confirmed exactly. The
inter-anchor dust floor is a property of plain
BREP's narrow anchor lattice; on the slice family's
background the between-points floor inside the
L15/L16 cells is healthy at all six fitted radii,
both betas, for every θ. Spend {0 audits /
0 screens / 529 refined} vs caps {60 / 300,000 /
8,000} — inside every axis; no guard softened; no
pickle. Ledger not touched.

## Entry controls — all pass

- **EC-FIT**: 1222's banked quadratic fit at the
  L15 β = 1.0 slice reproduced at coefficient
  level (worst coefficient rel diff 2.14e-30;
  worst relative residual 5.0812e-12 = the banked
  level; matches 1247's EC record). 0 charge.
- **EC-STACK**: python 3.12.3 / numpy 2.5.5 /
  scipy 1.18.1 / sympy 1.14.0 / mpmath 1.3.0;
  fits at dps 50. 0 charge.
- **EC-CTRL leg 1**: 1179's banked inter-anchor
  structural point P7 (r = 24.2225) at BOTH betas
  reproduced at diff 0.0 (That 16 entries, block 9,
  D3n and s floats exact) through
  p1179_lib.block_mp_pt on the wrapped BREP
  builder.
- **EC-CTRL leg 2**: 1179's radial-scan CTRL rows
  at the scan radii inside the two fitted cells
  (7 at β = 1.0, 1 at β = 0.1363) reproduced at
  diff 0.0 on every banked float field.
- **EC-CTRL leg 3** (baseline, banked): plain BREP
  at the six fitted radii reads the 1179 dust —
  D3n 3.03e-14 … 3.19e-14 at β = 1.0 (floor
  3.02999425494579e-14), 2.95e-12 … 2.96e-12 at
  β = 0.1363 (floor 2.9503345523830563e-12), block
  scale s ≈ 5.68e-06 at every radius. This is the
  unmodified family's floor the screen was aimed
  at — and, it turns out, not the slice family's
  floor (see §3).

Spot checks (route-drift guard): one fresh centre
read per slice at design point (0.5, 0.5) — max
|That diff| vs 1222's banked reads = **0.0** on
all four slices. The machinery is exact where θ
acts (the centres).

## 1. Fitted radii (stated in the plan before fitting)

Anchors: lattice centres L15 = 24.2171185899,
L16 = 24.2186185899 (spacing 0.0015) and the
valleys between them. Cells: 1218's base_cells —
L15 cell [24.2165, 24.218], L16 cell
[24.218, 24.2195]. Fitted radii = the midpoints
between adjacent anchors inside the cells (the
centre↔valley midpoints at centre ± 0.000375 —
1218's SPLIT-375 offsets — and the valleys):

| radius | position |
|---|---|
| 24.2167435899 | L15 − 0.000375 |
| 24.2174935899 | L15 + 0.000375 |
| 24.2178685899 | valley V(L15\|L16) |
| 24.2182435899 | L16 − 0.000375 |
| 24.2189935899 | L16 + 0.000375 |
| 24.2193685899 | valley V(L16\|L17) |

Angle π/2 throughout; slices (L15, L16) ×
β ∈ {1.0, 0.1363}; design grid = 1222's 11
points; 24 fits (4 slices × 6 radii).

## 2. Fits and validation — the surrogate is exact here

Design reads: 264 (11 × 6 × 2 × 2). Per-radius
quadratic fits of all ten That components:
**worst relative residual over all 24 fits =
1.87094e-50** — the components are exactly
quadratic in θ at inter-anchor radii, as the
registration's basis claimed. But the fitted
λ/μ coefficients are zero at the 1e-50 level at
every fitted radius: the reads are θ-*constant*
there (see §3).

Validation (the deciding step): 192 held-out
true reads (1247's 8 points × 6 radii × 4
slices) — **max component prediction error
1.49675e-49** (tolerance 1e-8), max D3n error
3.34e-50, **zero sign disagreements** under the
registered strict reading and under the banded
anatomy alike, max P_sec frame/spectrum
discrepancy 1.23e-6 (gate 0.1). Validation
passes — trivially, because at these radii the
surrogate is predicting a θ-constant state.

## 3. The attribution — whose floor this is

Three facts, all at diff 0.0:

1. The design reads at each fitted radius are
   bit-identical for all 11 design θ (and, per
   the screen, for every screened θ).
2. `group_from_jets` places the θ group at its
   centre with **width 0.0002** (support
   ± 0.0002); the partner group is the same.
   Neither can reach a radius ≥ 0.000375 away.
   θ is a centre-local knob in this family.
3. The **pure background builder** (bg_pair_writes
   alone: 1193's RSPLIT-D list — BREP + the M2-1
   pair at V[2], width-0.0015 writes at the pair
   centres — plus the HDN-4 group at V[2], with
   NO centre group and NO partner group)
   reproduces every fitted-radius read of every
   slice state at diff 0.0, both betas
   (p1255_attribution.json, 12 reads).

So the state at the fitted radii *is* the
background, for every variant. Its D3n there is
healthy because the wide M2 background writes
cover the between-points region — 1179's own
mechanism (support at the read radius lifts the
leg), built into this family's background since
1193/1204. Plain BREP, whose pair region carries
only the narrow resident lattice, reads dust at
the same radii (EC-CTRL leg 3). The "family" of
the registration is ambiguous between the two;
the screen measured the slice family's floor,
and it is not dust.

## 4. The screen and the confirmations

1,100 variants (275 per slice × 4 slices) in
closed form. Centre-passing candidates
(1247's predicted joint pass at the variant's
centre): **180** (L15: 21 per β; L16: 69 per β).
**Every one of the 180 has predicted floor =
the background floor** — 0.0276428757213 at
β = 1.0, 0.0276428374183 at β = 0.1363 — so all
180 are predicted-lifted and the ranking among
them is the registered tie-break only. The best
5 by that ranking (all L15, β = 1.0, λ ∈
{2.28, 2.48}, μ ∈ {0.04, 0.13, 0.22}) were read
truly at all six fitted radii and their centres:
**5/5 confirmed-lifted** — true floor
0.0276428757213 (identical, as it must be: the
same background state), true centre labels PASS.
Per-radius true D3n (β = 1.0, background state):

| radius | D3n | s |
|---|---|---|
| 24.2167435899 | 0.0276428757213 | 1.1725 |
| 24.2174935899 | 0.587940251259 | 5.3710 |
| 24.2178685899 | 0.375337544973 | 4.3000 |
| 24.2182435899 | 0.581951970303 | 5.3668 |
| 24.2189935899 | 0.0282868213283 | 1.1752 |
| 24.2193685899 | 0.0922365813457 | 2.1467 |

The floor is set at the two ±0.000375 radii
nearest the pair centres' outer sides
(0.0276 / 0.0283); everywhere else it is
0.09–0.59. Against CTRL: the background floor
is ~9.1×10¹¹ × BREP's at β = 1.0, and
~2.8×10⁶ × F.

## 5. What this does and does not license

- **No campaign on a "lifted variant"**: no
  variant is distinguished; the lift is the
  background's, already banked. K1p's registered
  consequence does not follow from its letter
  here, and the memo does not pretend otherwise.
- The standing continuum state on this
  background is unchanged: the L15/L16 cells
  refuse on the certificate **bound B** (1218;
  1251's EC-B banked binding-B), and B-design
  closed at 1254. What this phase adds is the
  sampled-D side, measured densely: on this
  background the D-leg shadow 1179 found on
  BREP **does not exist** in these cells — the
  sampled floor is healthy at six inter-anchor
  radii, both betas. (Consistent with 1218's
  cell sampled_D of 0.101 / 0.041 on its grids;
  the min over these six radii is lower,
  0.0276, set at L15 − 0.000375.)
- A future inter-anchor screen must
  parameterise the **background writes**
  (split/M2 amplitudes and placements), not the
  slice θ — a new registration, unpriced here.
- Honesty clause: a sampled between-points
  statement at six radii — NOT a continuum
  defence, NOT a certificate pass, moves no
  standing. BREP, BREP2 (in audit) and 982's
  member remain NOT FTL-legal.

## Incidents

- I-1255-1: inherited p752 RuntimeWarning in
  driver logs; no deciding read affected (every
  entry control at diff 0.0).
- I-1255-2 (registration-scope finding): the
  fitted radii lie outside the θ group's
  support, so the screen as registered measured
  the background's floor rather than a θ effect.
  Recorded as the phase's central scope fact
  (§3), with the attribution proof; the reads
  themselves are verified exact by the ECs, the
  centre spot checks (diff 0.0 where θ acts) and
  the attribution stage.

Ledger not touched.
