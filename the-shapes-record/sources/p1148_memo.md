# Phase 1148 memo — THE NEEDLE-WIDTH KILL-TEST

**Verdict: K2.** The needle is not a width artefact. At neither wider width can the segment's centres be matched within the registered tolerance, and at neither width do the footprint bars come close: the bad-state count RISES with width (217 → 257 → 269 of 300) and the worst margin is non-monotone (−338.58 → −73.54 → −605.23). The flank catastrophe scales with the segment's jet content — the |j2| ~ 80 second jets its centres require — not with the writes' width. Spend {0 audits / 1,140 screens / 0 refined} against caps {30 / 20,000 / 1,500} — inside on every axis, no guard approached, none softened.

## 1. Entry controls (all pass, before any construction)

- **EC-1148-OBJECT**: pass, record-level (276 morph writes; the 12 needle writes at the charged indices with centres {24.2156185899, 24.2406185899, 24.250973929}, width 0.006, the registered segments, all j0 = 0.0 to 1e-15).
- **EC-1148-FOOTPRINT**: pass at diff 0.0 — the full 300-state footprint read on the standing path through this phase's route (1147's definition-read form, adjudicate=False) reproduces `p1147_construction.json`'s `needle.pre_flank_states` on every state: 300/300 compared, **0 mismatches** in per-state min_mm and n_bad_f64; n_bad_states = **217**, worst min margin = **−338.5841685627062** at (β = 1.045, r = 24.2456185899), as charged.

## 2. Width w = 0.012

- **Re-fit**: the per-profile jet-state systems are full-rank (9/9 for each of a, m, S, sigma) but INCONSISTENT: max-abs least-squares residuals {a: 0.03043, m: 0.001139, S: 0.02408, sigma: 0.04100} in jet units. No exact centre match exists at this width.
- **Centre match: FAIL** (a deciding outcome, per the registration). The best-fit rebuilt path's centre reads drift from the standing path's by max |Δmm| = max |Δmm_ec| = **0.04208980820666408** — 421× the 1e-4 tolerance (and 7× the smallest standing centre margin, +0.00598). No typeI/typeI_free flag changed and no centre state went bad — the failure is clause (a) alone, by two and a half orders of magnitude.
- **Footprint** (unmatched-centre read, labelled as such): **257/300 bad** (standing: 217); worst min margin **−73.53991191980761** at (β = 1.045, r = 24.2576185899) — a radius CLEAN on the standing path (0/12 bad) that the widened writes break at all 12 instants. K1 clauses (i) FAIL, (ii) FAIL (×4.6 of the ×10 bar).
- **Guard**: 48 guard states, 48 bad on the standing path and 48 on the rebuilt — **no new bad states outside the footprint radii**; clause (iv) PASS.

## 3. Width w = 0.024

- **Re-fit**: full-rank (9/9 per profile) and far more inconsistent: max-abs residuals {a: 0.68185, m: 0.03457, S: 0.33208, sigma: 2.15302} — the sigma residual grows ×52 over w = 0.012.
- **Centre match: FAIL**, decisively on every clause: max |Δmm| = max |Δmm_ec| = **0.5115055052216289** (5,115× tolerance); 72 typeI/typeI_free flag mismatches; 5 centre states that are clean on the standing path gain bad directions (24.250973929 at β = 1.0 gains all 26; 24.2406185899 gains 4–6 at four instants). At this width the best-fit rebuild breaks the centres themselves.
- **Footprint** (unmatched-centre read): **269/300 bad**; worst min margin **−605.2266747429505** at (β = 1.035, r = 24.2186185899) — worse than the standing path on both measures. Clauses (i) and (ii) FAIL.
- **Guard**: 72 guard states, 60 bad on both paths, **no new bad states**; clause (iv) PASS.

## 4. Anatomy — what the flank catastrophe scales with

**Not the width.** Three widths, one direction: the bad-state count rises monotonically as the writes widen (217 → 257 → 269), and the per-radius pattern shows why — the broken region is the writes' support, and widening stretches it. On the standing path the partially-bad gap radii (24.2216185899–24.2336185899, bad at 4–6 of 12 instants) fill in to 12/12 at w = 0.012, the clean radius 24.2576185899 breaks at all 12 instants, and at w = 0.024 every footprint radius is bad at ≥ 4 instants, centres included. The worst margin does not scale with width either: it improves ×4.6 at w = 0.012 and worsens ×1.8 at w = 0.024.

**The centre-match failure is itself geometric, and it worsens with width.** At width 0.006 the three centres are support-disjoint (the closest pair, 24.2406185899 ↔ 24.250973929, is 0.0103553301 apart > 0.006), so each write's centre read is its own and the centres are exactly solvable. At w ≥ 0.012 that pair cross-illuminates: each write's flank lands on the other's centre with the bump's B, B′/w, B″/w² weights, and the separated conditions (own-centre contribution matched AND cross-centre contribution zero, per component) are 12 conditions on 6 unknowns per profile — full-rank, no solution. The least-squares compromise must then spend jet amplitude on cancellation, and the spend grows with the cross terms: the fitted max |j2| inflates 79.93 (standing) → 175.71 (w = 0.012) → 395.27 (w = 0.024), while the centre margin drift still grows 0.042 → 0.51.

**What it scales with: the segment's jet content — its amplitude in the second jet.** Every needle write has j0 = 0; the centres' clean margins (up to +1.12) are bought entirely with first and second jets, |j1| to 4.48 and |j2| to 79.93. Read off-centre, the same content is the catastrophe: at any radius inside a write's support the state's second-derivative slot carries j2·B(t) + 2P1·B′(t)/w + P·B″(t)/w² with P built from those same jets, and the bump profile in t = (r − c)/w is width-invariant — widening stretches the same t-profile over more radii without diluting it. The flank margins of order −10² are the centre jets read at flank t values, at every width. A segment whose three centres, 0.0104–0.025 apart, demand |j2| ~ 80 jets cannot be written with smooth bumps of any tested width without its flanks carrying that content: **the needle is intrinsic to the segment's geometry — the centre margin level and the flank catastrophe are the same jets.** Per entry 2230's K2 terms, the pose front's next form is posed from this anatomy: the disease vector is the pointwise centre-solve itself (centres bought one radius at a time with high-order jets), not the bump width it happened to use.

## 5. Incidents

None deciding. No guard stop occurred; no repair was needed; no bar or read changed after registration. One observation, recorded for completeness: the lineage's inherited `RuntimeWarning: invalid value encountered in log` from `phase752/work/p752_lib.py` (the host builder's guarded log evaluation) appeared on stderr in all three runs — the same inherited warning noted by earlier phases of this lineage (cf. I-1144-4). It affected no deciding read: the entry control reproduced 1147's banked footprint record at diff 0.0 on all 300 states through this exact code path.

## 6. Spend

| stage | audits | screens | refined |
|---|---|---|---|
| entry controls | 0 | 300 | 0 |
| width 0.012 (footprint 300 + guard 96) | 0 | 396 | 0 |
| width 0.024 (footprint 300 + guard 144) | 0 | 444 | 0 |
| **total** | **0** | **1,140** | **0** |
| caps | 30 | 20,000 | 1,500 |

Map builds and the least-squares re-fits are analytic-route arithmetic, uncharged (registration §3, adopting 1147 §5). The spend record is `p1148_spend.jsonl`; the per-width records (fit, rebuilt path, centre comparison, footprint states, guard states) are `p1148_width_0.012.json` / `p1148_width_0.024.json`; the entry controls are `p1148_entry_controls.json`; the verdict record is `p1148_verdict.json`.
