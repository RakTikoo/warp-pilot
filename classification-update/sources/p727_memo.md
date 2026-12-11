# PHASE 727 — THE JOINT HAZARD MAP (Intake 27's L-27-1, ledger entry 1740)

**Three goals, carried on every phase:** (1) a working FTL drive, (2) a
functional wormhole, (3) the best subluminal record. This phase serves
goal (1)'s successor line: it reads the moderated return's two waterbed
dials JOINTLY — the span Δ (687's dial) and the offset δ (710's dial) —
over the full (δ, Δ) plane, and answers whether the conserved Type-I
hazard has a basin anywhere in it.

**DESK: NO DATA CONTACT**

Machine-readable verdict: `p727_verdict.json`. The full map:
`p727_map.json` (63 cells; per-cell records mirrored in `pool/`).
Registration (written and filed BEFORE the first launch):
`../work/p727_registration.md` (judgements J-727-1..9). The banked
candidates' Pareto table (Intake 27's R3): `p727_pareto_table.json`.
Entry controls: `p727_entry_block.json` (EC-727-1a),
`p727_ec_gpu.json` (EC-727-1b), `p727_ec1c.json` (EC-727-1c).
Host evidence: phase687 memo (the waterbed along Δ), phase710 memo
(the relocation along δ), phase724 integration note (the GPU batch
layer). Builder: SegregatedShift16P, wide pose, r_on = 11.25,
β = 0.1363, WIN = (0.8656185899326059, 27.5), float64 deciding
figures throughout.

## VERDICT: (H1) A BASIN EXISTS

Two cells of the plane beat the host cell (δ = 0, Δ = 5.0; Tier M
+1.1151793827367165e-07, count 130) on BOTH currencies with the
hazard dispersed (no single zone holding ≥ 50% of the count). Both
are CPU-confirmed on the exact path (EC-727-1c, all checks pass):

- **(δ, Δ) = (−2, 5.75) — the basin's centre.** Tier M
  **+2.4953085136330694e-07** (2.24× the host), count **93**, Type-I
  fraction 0.9205, zones Z_rm 21 / Z_old 43 /
  Z_outer 29 / Z_flank 10 — max zone share **0.462**.
- **(δ, Δ) = (−1.5, 5.75).** Tier M **+1.8399435453373993e-07**
  (1.65× the host), count **110**, zones Z_rm 23 / Z_old 54 /
  Z_outer 41 / Z_flank 5 — max zone share **0.491**.

The basin is a JOINT feature: neither dial shows it alone. Along
710's Δ = 5.0 row the inward offsets bought margin but never
dispersion at count < 130 without concentration (the map's own
(−2, 5.0) cell: Tier M +3.973478e-07 CPU-confirmed, count 128, but
Z_old holds exactly 64 of 128 — share 0.500, on the wrong side of
the registered dispersion clause by the boundary itself). Along
687's δ = 0 column the counts never fell below 106 at any span.
Only the inward offset COMBINED with the widened span Δ = 5.75
thins the hazard AND spreads it.

**Recommendation (per the charge):** a gate campaign on the
(−2, 5.75) cell's banked best vector (`p727_vec` form in
`pool/p727_cell_dm2.0_D5.75.json`: `best_vec`), at full 710-form
campaign depth with the standard gate reads, with (−1.5, 5.75) as
the basin's second member. The map's polishes ran at the scaled
map budget (J-727-1: 2 rounds × 150 evals per cell); the basin
cells plateaued at that budget, so the campaign's marginal depth
buys gate-grade confirmation, not a new search.

## The map (Tier M / count per cell; GPU f64 figures)

δ across (−2 … +2), one row per Δ:

```
Δ=3.50  +4.6e-07/275  -2.4e-06/263  +2.4e-07/248  -8.6e-07/230  +4.1e-07/216  +3.0e-07/221  -4.2e-05/169  -1.1e-06/180  -3.2e-06/193
Δ=4.25  +4.3e-07/216  +4.6e-07/200  +4.6e-07/201  +4.6e-07/190  +1.5e-07/190  +3.8e-07/180  +4.3e-08/145  +4.9e-08/160  +3.3e-08/173
Δ=5.00  +4.0e-07/128  +1.1e-07/120  +2.9e-07/139  +4.8e-08/138  +1.1e-07/130  +8.0e-08/116  +7.8e-08/108  +6.2e-08/133  +3.3e-08/148
Δ=5.75  +2.5e-07/ 93  +1.8e-07/110  +2.0e-07/ 96  +1.9e-07/105  +1.2e-07/106  +2.3e-08/130  +1.0e-08/141  +1.8e-08/149  +7.1e-08/180
Δ=6.50  +2.7e-07/ 19  +2.7e-07/ 25  +4.1e-08/ 39  +4.4e-08/ 49  +1.1e-08/ 91  +1.5e-08/150  +9.1e-08/187  +4.3e-08/199  -3.3e-06/192
Δ=8.00  +8.6e-08/ 43  +3.6e-08/ 73  +1.1e-08/117  +3.1e-08/119  +2.8e-08/152  +3.4e-08/174  +3.4e-07/208  +3.4e-07/220  -3.9e-06/193
Δ=9.50  +2.7e-08/115  +1.4e-08/139  +1.1e-07/169  +2.1e-08/184  +3.4e-07/196  -7.8e-06/198  -4.1e-05/166  -4.4e-05/160  -4.6e-05/138
```

Pareto classes against the host: DOMINATES 8 cells, MARGIN_ONLY 15,
COUNT_ONLY 11, WORSE_BOTH 29. Stop rules: 58 cells PLATEAU, 5
ROUNDS_DONE, 0 DEFENDED (no cell reached the defended screen proxy
— every Tier M in the plane remains far below a defended read;
the basin is a hazard-basin, not a legal configuration).

## Anatomy of the plane

- **The Δ = 5.75 row is the basin's row.** At δ ∈ {−2, −1.5} the
  hazard disperses (shares 0.462 / 0.491). At δ ∈ {−1, −0.5, 0}
  the same row also beats the host on both currencies (counts
  96 / 105 / 106, Tier M +1.99e-07 / +1.89e-07 / +1.22e-07) but
  the hazard stays concentrated at the balance-point locus
  (shares 0.656 / 0.638 / 0.547, Z_old- and Z_rm-led) — dominance
  without dispersion. At δ > 0 the hazard migrates to the outer
  end (Z_outer shares 0.82–0.95) and counts rise above the host.
- **The Δ = 6.5 row is the count floor — concentrated.** At
  δ = −2 the count collapses to **19** at Tier M +2.676e-07
  (CPU-confirmed) and at δ = −1.5 to **25** at +2.655e-07
  (CPU-confirmed) — but 84% of each residue sits in a single zone
  (the old locus): the hazard is compressed, not dispersed. These
  two cells headline the plane's Pareto frontier on the count
  axis; they do not meet H1's dispersion clause.
- **The plane's Pareto frontier** (deciding figures; CPU where
  confirmed): (−2, 6.5) count 19, Tier M +2.676e-07 → (−2, 5.0)
  count 128, +3.973e-07 → (−0.5, 4.25) count 190, +4.576e-07 →
  (−1.5, 4.25) count 200, +4.600e-07 → (−2, 3.5) count 275,
  +4.602e-07. Margin and count trade along the inward edge
  exactly as the waterbed predicts — EXCEPT at Δ = 5.75, where
  the trade briefly stops binding on both currencies at once.
- **The narrow and wide extremes stay closed.** Δ = 3.5 counts
  run 169–275 (687's pin, now mapped across δ); Δ = 9.5 drives
  the outward half of the plane negative (Tier M to −4.6e-05).
  The outward column δ = +2 is the plane's worst region at wide
  spans and holds all three TRAILING cells (below).

## The banked candidates' Pareto table (R3, headline)

Full table with per-row citations: `p727_pareto_table.json`.
Among the SET-form rows the frontier is: **719's best member**
(count 50, Tier M −4.209120487605144e-05) → **710's δ = +1 offset**
(81, +4.9620152092825665e-08) → **710's δ = −2 offset** (100,
+3.686816684530283e-07), which dominates the host (130,
+1.1151793827367165e-07), 710's δ = −1 (104) and 715's narrow seed
(114, +1.983661020217134e-07). The 682 object (−7.974762398831514e-06)
and 695 endpoint (−6.212348067865614e-06) carry **no SET-form
count** — their deciding instrument is the x126 lineage
gap-map/H4 tier, which does not sample the wa SET — and are
marked NOT-IN-SET-FORM on the table's face (J-727-9). Against
this table, the map's basin cells sit at (93, +2.495e-07) and
(110, +1.840e-07): inside the frontier's span, at counts the
banked candidates reach only at negative Tier M.

## Entry controls and accounting

- **EC-727-1a (CPU reproduction of the banked blocks): PASS.**
  Host, δ = −2 and δ = +2 banked vectors reproduce on this
  phase's CPU copies at Tier M diff 0.0, counts and zones exact.
- **EC-727-1b (GPU f64 quotes of the same vectors): PASS.**
  Counts and zones exact at both SET spacings; Tier M within
  6.7e-11 of CPU (tolerance 1e-8).
- **EC-727-1c (CPU confirmation of the deciding cells): PASS**
  on all six cells run: the two remaining control cells'
  map bests ((−2, 5.0): +3.973478e-07 / 128; (+2, 5.0):
  +3.321031e-08 / 148), both basin cells, and both Δ = 6.5
  frontier cells — counts and zones exact, Tier M within
  1.6e-10 of the GPU figures in every case. The host control
  cell's map best is the 687 d50 seed itself (its polish never
  improved on the carried seed), already CPU-banked at
  EC-727-1a. The GPU layer's figures and the CPU path agree
  everywhere they were cross-checked: 9 vectors, 0 mismatches.
- **Caps:** 18 full CPU audits of the 120 cap (9 fixedy tier
  quotes + 9 SET anatomies across EC-727-1a/1c). GPU batch
  evaluations: 11,627 banked objective-eval rows (each = 2 f32x
  batch jobs) plus ≤ 630 f64 quote jobs, logged per cell in the
  map records. Fence: first launch 2026-12-08 20:08 PT, fence
  ends 2026-12-12 20:08 PT; the map completed 2026-12-09,
  ~4 days inside the fence. Two pool workers (W = 2, set by the
  banked RAM/VRAM probe addendum in the entry block); phase641's
  supervisor untouched throughout.

## Incidents and flagged items (for parent ratification)

1. **J-727-1..9 stand as the phase's elections** — in particular
   the scaled per-cell budget (2 rounds × 150 evals vs 710's
   5 × 150; every deciding cell plateaued at that budget), the
   J-727-6 verdict logic and its flagged H1/H3 boundary reading,
   and the J-727-9 Pareto method with its two NOT-IN-SET-FORM
   rows.
2. **Driver bug (incident, no data lost).** The pool driver's
   first launch crashed both workers at the round-2 seed line
   (`best['best_vec']` on a tuple; fixed to `best[1]['best_vec']`)
   after round 1 was fully banked. Relaunch resumed from the
   banked rounds; ~1.5 h of wall lost. The banking design held:
   no cell's figures were affected.
3. **EC-727-1c harness (incident, no figures affected).** The
   confirmation script's first two launches failed on the diag
   tool's CLI form (argument order, then output-name form);
   the third launch passed all six cells. The rung quotes from
   the failed launches were regenerated identically.
4. **Control-cell reading (J-727-7, flagged in the
   registration).** The charge's reproduction requirement is met
   at the banked-vector level (EC-727-1a/1b exact). The map
   cells' own bests are separate reads at the scaled budget:
   the (+2, 5.0) cell landed at +3.32e-08 / 148 against 710's
   banked +6.07e-08 / 146 (a budget effect; CPU-confirmed as
   the map's read), and the host cell's best is the seed itself.
   The verdict's host reference remains 710's banked host block.
5. **Classification artefact (cosmetic).** The host cell's
   Pareto class reads MARGIN_ONLY rather than HOST_EQUAL
   because its GPU f64 Tier M sits 2.46e-12 above the CPU host
   constant used as the class reference. No verdict impact
   (deciding cells use CPU figures).
6. **TRAILING cells (J-727-1).** (+2, 3.5), (+2, 6.5) and
   (+2, 8.0) were still improving at the round cap and are
   flagged TRAILING, not extended. All three sit in the
   outward column at WORSE_BOTH / COUNT_ONLY class; none is
   verdict-deciding.
7. **Worker B's first launch** silently failed to start (the
   compound launch line was cut by an SSH drop); it was
   relaunched separately minutes later. No data lost.
8. **No ledger append was made.** The basin cells, the
   frontier and this verdict are reported to the parent for
   the ledger and for the gate-campaign charge decision.
