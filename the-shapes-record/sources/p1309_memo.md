# Phase 1309 — Anchors on the disc's front face: the face-carrier question in its disc form

**Verdict: K2 FAIL — on the column clause. The pair pays BOTH of the face's debts at the aim, at every rung of the ladder, by orders of magnitude; the column breaks by REACH, not by delivery.**

Registration: `phase1309/results/p1309_registration.md` (ledger entry 2554). Plan: `p1309_plan.json`, stated before reading. Spend {0 audits / 0 screens / 137 refined} vs caps {40 / 120,000 / 6,000} — exactly the plan's maximum projection (EC 64 + baseline 7 + ladder 21 + columns 45). No incidents.

## Entry controls — all pass at diff 0.0

- **EC-STACK**: versions match the lineage record (3.12.3 / 2.5.5 / 1.18.1 / 1.3.0 / 1.14.0).
- **EC-1292**: all 34 rows of `p1292_reads.json` (front 15 + back 15 + side 4) reproduced through `p1292_lib.audit_face_w` at max abs diff **0.0**. The named row (front, w = 0) reads Type-I, im/s = 0.0, flux02 = 0.0, s = 1.8135303813528394e-05, min_margin = −3.627060762705679e-05, D3n = 2.1415394043313564e-105.
- **EC-1298**: all 30 aim reads of `p1298_aim.json` (6 unwritten probes + 24 written) reproduced through 1298's own composition and `audit_cfg` at max abs diff **0.0**.
- **Static spec check**: the face pair's specs equal 1279's own pair specs modulo centre; centres seen exactly (24.2049, 24.2051); 8 writes.
- **Cross-route check** (no charge): this phase's unwritten aim read through `audit_cfg` at χ = 0 agrees with 1292's banked front w = 0 row and with 1296's banked χ = 0 w0 row at max abs diff **0.0** on every compared field — the face configuration is the same point on all three routes.

## The placement (stated in the plan before reading)

1298's pair geometry transplanted to the disc's front face: the pair aimed at the face's w = 0 point, xi_aim = '24.205'; centres R_C ∓/± 1e-4 with R_C = float(24.205) (float arithmetic, 1298's formation), so the aim sits at the converting offset (one half-width) inside each group's support. The written host is 1253's all-carrier host with `groups_at(k, centres)` composed through `p1277_lib._WrittenCarrier` / `_Host` — 1298's code path verbatim, the centre list the only changed parameter; no write number re-typed. Reads through `p1296_lib.audit_cfg` at the face configuration (n = (1,0,0), Q = None, inv_Rls = '0', β = 1.0); the column through `p1292_lib.audit_face_w` with the written builder. Ladder k ∈ {1, 4, 16}.

## The aim: both debts paid at every k

The unwritten face at the aim owes two debts: the tangential tension (min_margin −3.627e-05, SEC binding, margin/s = −2.0 exactly) and the D degeneracy (D3n = 2.14e-105, ~97 orders below F = 1e-8). Under the pair, flux02 stays **0.0 exactly** and im/s stays **0.0** at every read — there is no flux on a face and the writes create none. The aim reads:

| k | Type-I | min_margin (SEC) | D3n | written s |
|---|--------|----------|-----|-----------|
| 1 | yes | **+7.669** | **+2.773** | 11.696 |
| 4 | yes | **+30.676** | **+44.360** | 46.782 |
| 16 | yes | **+122.700** | **+709.694** | 187.120 |

The tension debt is not merely outweighed but buried: at k = 1 the delivered margin exceeds the debt by ~2×10⁵, and the ratio margin/s = +0.656 is the anchor's usual legal-block signature. The D debt is lifted from 2.14e-105 to 2.77 at k = 1 — the full ~105 orders, at the weakest rung. **At the aim, the delivery misses neither debt, at any k.** The delivered block has the right shape on a flux-free face: this is the first surface in the programme where the anchor pays a pure tension-plus-degeneracy bill, with no flux anywhere in the read.

## The probes, and the centre law's face form

The offset probes (±5e-5, ±1.5e-4) pass at every k with wide margins (at k = 1: +5.58 … +0.80; D3n 1.51 … 0.028). The centre probes (±1e-4, on the group centres) show the centre law in a **weaker, face-specific form**:

- At **k = 1** the centres fail — but they do not read as the unwritten host (1299's side-band form, where the centre reads were bit-identical in character at every k). The delivered scale at the centres is s = 1.255e-4, ~7× the unwritten 1.80e-5: a small nonzero delivery that shrinks both debts without paying them — min_margin −5.26e-6 / −5.88e-6 (vs unwritten −3.60e-5) and D3n = 9.79e-10 / 9.78e-10 (vs unwritten ~2.7e-105, still below F).
- At **k = 4** the centres **pass**: min_margin +8.68e-5 / +8.62e-5, D3n = 1.478e-8 / 1.480e-8 — above F by a factor of only ~1.48.
- At **k = 16** the centres pass with room: min_margin +4.55e-4, D3n = 2.26e-7.

The difference from the side band is the size of the debt: on the side band the centre hole is exact against a flux debt of s ≈ 2.8, because the bump's delivered second jet vanishes at its own centre (1299's spec identity). On the face the debts are ~10⁻⁵-scale, and the centre's residual (non-second-jet) delivery, negligible against the side band's bill, is within a small factor of the face's bill — a factor k = 4 of amplitude closes it. Centres on a face are shallow holes, not exact holes. For a face tiling this matters: at k = 1 the centres would need the two-dose cover (1299/1300's path); at k ≥ 4 a single pair already covers its own centres at this aim, with the D leg the binding constraint (1.48× F at k = 4).

## The column: a reach break, priced

At each converting k (all three), the aim's column was read at 1292's 15 offsets under the written host. **Only u = 0 passes, at every k.** The other 14 offsets fail — and every one of them reads **bit-identical to 1292's banked unwritten column** (max abs diff 0.0 over all compared fields, at all three k): the writes do not reach them. The pair's union support is |w| < 3e-4; the nearest other column offset, |u| = 0.25, sits at |w| = 0.001875, more than 6× outside the footprint. The column break is therefore a **reach break, exactly as the plan stated before reading**: one pair covers one sampled surface of the 15-offset column, and the hairline stands untouched at the other 14 (s from 2.15e-05 at |u| = 0.25 to 2.98e-05 at u = +3, min_margin −2s, D3n ~1e-105 throughout — the unwritten values, because they are the unwritten reads).

## Verdict basis

K1p requires the aim to convert **and** the column to hold at that k. The aim converts at every k; the column holds at none. K2's second clause fires on its letter: *a conversion at the aim whose column breaks*. The failure is priced as the clause demands: **at the aim the delivery misses neither debt** (tension: paid with margin +7.67 against a −3.63e-5 debt at k = 1; D: lifted ~105 orders to +2.77 against F = 1e-8); **the column misses by reach at 14 of 15 offsets**, at every k, with the unreached rows bit-identical to the unwritten column.

## What this prices for the successor

The face's tiling question is now well-posed and its parameters are measured: (i) a pair pays the face's full bill wherever it reaches, at k = 1 already, with its centres covered from k = 4 (D-bound, 1.48× F) or by the two-dose cover at k = 1; (ii) the cover through the thickness is one pair per ~3e-4 of w at probe strength — the column spans w ∈ [−0.0225, +0.0225] at the sampled offsets, and the hairline persists undiminished to |u| = 3, where the profile is essentially off, so a through-thickness chain must cover the whole sampled column, not a neighbourhood of w = 0; (iii) the per-pair price is 8 writes, written s at the aim 11.70 / 46.78 / 187.12 at k = 1 / 4 / 16. Whether the tiling is worth its census is the parent's charge decision; this phase's product is that the question is a tiling question only — the delivery itself is proven at the aim.

## Remainders

The back face (the same column by 1292's symmetry control — its w = 0 row is EC-reproduced here, but no pair was aimed at it); the second lobe; the ρ_e = 0.075 and transverse rims (priced by 1296, unanchored); other angles; the speed sweep (every read here is β = 1.0); the continuum defence; realisation. No member standing moved: BREP and 982's member remain NOT FTL-legal — a paid aim point is not a legal shape, and the disc's faces stand unpaid beyond one pair's footprint.
