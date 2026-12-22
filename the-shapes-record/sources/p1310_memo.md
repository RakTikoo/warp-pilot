# Phase 1310 — The face column census-under-writes

**Verdict: K2 FAIL.** 4 of 626 census reads fail -> the face tiling breaks at column scale; the failing reads are named and the break priced on this record.

Registration: `phase1310/results/p1310_registration.md` (ledger entry 2556). Plan: `p1310_plan.json`, stated before building. Spend {0 audits / 0 screens / 733 refined} vs caps {40 / 120,000 / 12,000} (projection 733). No incidents.

## Entry controls — all pass at diff 0.0

- **EC-STACK**: versions match the lineage record (3.12.3 / 2.5.5 / 1.18.1 / 1.3.0 / 1.14.0).
- **EC-1292**: all 34 rows of `p1292_reads.json` reproduced through `p1292_lib.audit_face_w` at max abs diff **0.0** (the named row, front w = 0: Type-I, flux02 = 0.0, s = 1.8135e-05, min_margin = -3.6271e-05, D3n = 2.1415e-105).
- **EC-1309**: all 73 reads of `p1309_reads.json` (baseline 7 + written ladder 21 through 1309's own composition and `audit_cfg`; columns 45 through `audit_face_w` with 1309's builders) reproduced at max abs diff **0.0**.
- **Static spec check**: the tiling's write specs equal 153 copies of 1279's own pair specs at k = 4 modulo the centre fields; centres seen exactly the 306 stated centres; 1224 writes.

## The tiling (stated in the plan before building)

Single anchor pairs at k = 4 — 1309's priced cover (centres covered from k = 4) — one pair per 3e-4 of w, aims at w_j = -0.0228 + j * 0.0003 for j = 0..152 (153 pairs): the front face's full column (u in [-3, +3], w in [-0.0225, +0.0225]) plus one extension pair past each end, so end effects land outside the column's read set. Per pair the centres sit at the aim float -/+ 0.0001 in float arithmetic (1298/1309's formation); composition through 1279's `groups_at` and 1277's `_WrittenCarrier` / `_Host` on 1253's all-carrier host, exactly 1309's code path with the centre list as the only changed parameter. **1224 writes** (153 pairs x 8). All reads through `audit_face_w` at the face configuration (front, n = (1,0,0), beta = 1.0, dps 50).

## The census

| class | reads | pass | min margin | min D3n | max s | median s |
|---|---|---|---|---|---|---|
| column | 15 | 11 | -98.1217 | 1.96809 | 83.344 | 46.7819 |
| aim | 153 | 153 | 30.6327 | 44.1226 | 46.8188 | 46.7819 |
| centre | 306 | 306 | 6.34096e-05 | 1.51158e-08 | 23.5062 | 23.3131 |
| halfstep | 152 | 152 | 6.45691 | 1.96095 | 9.86915 | 9.86143 |
| **all** | 626 | 622 | -98.1217 | 1.51158e-08 | 83.344 | 23.4701 |

The centres — the D-bound class under a single pair (1309: D3n 1.478e-8 alone, 1.48x F) — read in the tiling: 306/306 pass, D3n min 1.51158e-08, median 10.6096, min margin 6.34096e-05.

## The failing reads

- column at w = 0.001875 (xi = 24.2069): margin -96.12086918462666 (dec) (s = 82.42, im/s = 0).
- column at w = -0.001875 (xi = 24.2031): margin -98.12167171748152 (dec) (s = 83.344, im/s = 0).
- column at w = 0.009375 (xi = 24.2144): margin -96.1569048788843 (dec) (s = 82.4414, im/s = 0).
- column at w = -0.009375 (xi = 24.1956): margin -98.05753231441722 (dec) (s = 83.3224, im/s = 0).

## Anatomy of the break

The four failures are exactly the column offsets u = ±0.25 and u = ±1.25. Each of the four sits **2.5e-5 in w from the nearest group centre** — inside the bump's near-centre shoulder shell, a shell the census's own probe lattice (aim offsets 0, ±1e-4, +1.5e-4) never samples; it was 1292's independent u-ladder that caught it. At those points the delivery is large, not absent: s = 82.4–83.3 (≈1.78× the aim's 46.8), D3n +130.6…+148.0 (healthy), Type-I, im/s = 0.0 — the block fails on the DEC leg alone, margin −96.1…−98.1, margin/s ≈ −1.17. The bump's shoulder delivers a strong block whose DEC leg is wrong-signed — the same shoulder signature that cancelled the deepest rim address in 1305, here standing alone as a failure shell around each group centre. The shell's sampled extent: failing at 2.5e-5 from a centre; the nearest passing off-lattice column points sit 3.86e-5 (u = ±0.6584789484624083, margins +6.89/+6.94) and 5e-5 (u = ±0.5, margins +6.46/+6.47) from their nearest centres. The exact centres themselves pass (306/306) — the failure is a shell *around* each centre, not the centre.

Everything else passes, most of it wide: aims 153/153 (min margin +30.63, min D3n +44.12 — 1309's single-pair aim signature, undisturbed by the tiling), half-steps 152/152 (min margin +6.46, min D3n +1.96), centres 306/306. The centres' D3n is bimodal in an instructive way: the two outermost extension centres (w = ±0.0229, no pair beyond them) read 1.512e-8 / 1.525e-8 — essentially 1309's single-pair centre value (1.478e-8), still passing — while every interior centre reads D3n ≥ 10.52: the adjacent pair's offset dose lifts the centre D leg by ~9 orders, as the plan's design expected. The tiling's D-bound point is therefore an extension-end centre at 1.51× F, and its margin-bound point the same centres (+6.34e-5).

The break is thereby priced: at 1309's measured cover (k = 4, spacing 3e-4) the face tiling fails **only** in the near-centre shoulder shell — sampled failing at 2.5e-5 from group centres, sampled clear at 3.86e-5 — on the DEC leg, at s ≈ 82–83, margin ≈ −96…−98. A successor would have to answer the shoulder shell itself (a cover whose additional dose lands in the shell with the right DEC sign, or a probe lattice at ±2.5e-5-class offsets around centres to map the shell's true extent); no successor is charged on this record.

## The price

1224 writes for the column (153 pairs x 8, at k = 4). Written scale over the census reads: max s 83.344, median s 23.4701.

## Verdict basis

4 of 626 census reads fail -> the face tiling breaks at column scale; the failing reads are named and the break priced on this record.

## Remainders

The back face (the same column by 1292's symmetry control — stated as such, not re-read under the tiling); the second lobe; the rho_e = 0.075 and transverse rims (priced by 1296, unanchored); other angles; the speed sweep (every read here is beta = 1.0); the continuum defence; realisation. No member standing moved: BREP and 982's member remain NOT FTL-legal — a paid face column is not a legal shape.
