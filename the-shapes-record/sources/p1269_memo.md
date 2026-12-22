# Phase 1269 — Cancellation-Scale Rotation on BREP — MEMO

**Verdict: K1p by the registered letter — with the decisive
caveat that rotation adds zero passes.** At every ε ≠ 0 the
grid reads **14/120 full passes** (bar ≥ 12) with the guard
undegraded, so K1p's letter is met. But the ε = 0 baseline
already reads **14/120, at exactly the same 14 radii**
(write-anchor points, 24.21425–24.23375 step 0.0015), and the
pass set is identical at every ε: spin creates no new pass
and destroys none. The mechanism question — does
cancellation-scale spin plus write-content scale pass points
the unspun member does not — reads **no** at kill-test depth.
The parent should bank the letter and the caveat together;
no standing moves. Registration: `p1269_registration.md`;
plan before any read: `p1269_plan.json`; reads:
`p1269_reads.json`; spend: one append-only
`p1269_spend.jsonl`, verified as this phase's own before the
first charge, guard read inside `charge()` before every
tranche.

## 1. Novelty

1267: spin ε = +0.04 cancels the sideways-flux failure at
54/120 on the smooth host, margins die (best −1.37e-3),
unwound shift carried the stress scale. 1268 closed
spin+diagonal carriers (K2, entry 2478); its memo left
"composition on a different host genus" undecided, and entry
2478's reopening condition is stress at cancelled points
from a channel other than shift/diagonal jets. BREP (982 +
1158 writes, entry 2254) supplies scale via write content.
Prior rotating-member reads only at ε = 2e-3 (1144/1119).
Route-use: `_tcov_mp_rot` consumers are 1144, 1267, 1268 —
cancellation-scale ε ≈ 0.04 on member genus was untested.

## 2. Entry controls — ALL PASS at diff 0.0

- **EC-STACK**: 3.12.3 / 2.5.5 / 1.18.1 / 1.3.0 / 1.14.0.
- **EC-BREP0(a)** (reproduction, same-path): ε = 0 through
  `_tcov_mp_rot` at the banked dust point (β = 1, r = 24.245)
  reproduces D3n 2.5476040827463215e-11, min_margin
  7.921318969979361e-05, s 9.095174477955067e-05, Type-I —
  diff 0.0 on every field.
- **EC-BREP0(b)**: the full ε = 0 rotating grid (120 rows)
  equals the same grid through `_tcov_mp987`, field-for-field
  including block entries — 0 mismatches, diff 0.0. The
  machinery is valid on BREP; no STOP arose.
- **External control**: 1267's banked ε = +0.04 smooth-host
  row recomputed from `p1267_reads.json`: 54/120 Type-I,
  0 passes, best min_margin −0.0013680554064962967 — exact.

## 3. Reads (β = 1.0, 1252 grid, θ = π/2, dps 50, sampled strength)

| ε | Type-I | passes | D3n-healthy (Type-I) | neg-margin (Type-I) | band-median s | margin/D3n Spearman |
|---|---|---|---|---|---|---|
| 0 | 79 | 14 | 14 | 0 | 5.81e-6 | +0.991 |
| +0.01 | 80 | 14 | 14 | 0 | 5.81e-6 | +0.906 |
| +0.02 | 80 | 14 | 14 | 0 | 5.81e-6 | +0.905 |
| +0.04 | 95 | 14 | 21 | 10 | 5.80e-6 | +0.471 |
| +0.06 | 82 | 14 | 14 | 0 | 5.81e-6 | +0.960 |

(Pearson margin/D3n over Type-I: +0.26…+0.28 at every ε —
positive, i.e. no anti-correlation of the 1267 kind; margin
and D3n rise together toward the write anchors. Full values
in `p1269_verdict.json`.)

The pass set never moves: the same 14 anchor radii pass at
every ε, best min_margin ≈ +16.25 at r = 24.22025
throughout. Away from anchors the member-genus block is
dust (median s ~5.8e-6, anatomy point flux02 ~ −3.1e-7) —
unlike the smooth host, there is no large flux pair here for
spin to cancel; BREP is already Type-I at 79/120 unspun.

What spin does do, at ε = +0.04 only: Type-I 79 → 95/120
(16 gained, 0 lost, mostly inner radii 24.17725–24.18225).
But 10 of the gained points carry negative margins —
DEC-led (SEC at the deepest), worst −13.86 at r = 24.18025
where s = 8.76 — and none of the 16 passes. The other 6
gained points are dust-D3n. At ε = +0.01/+0.02/+0.06 the
Type-I gain is 1–3 dust points. So cancellation-scale spin
on member genus converts type without converting legality:
the newly-Type-I inner points fail margins deeply, the
mirror image of 1267 (there type was bought and margins
failed shallowly, best −1.37e-3; here margins at the
converted points fail by up to ~10⁴× that).

**Guard** (1179 CTRL sampled set r ∈ {24.22, 24.24, 24.245,
24.25}, sampled strength): undegraded at every ε — all four
points stay Type-I with min_margin ≥ 0 (anchor margins
+13.81/+6.23 essentially unmoved; dust margins ~8e-5–1e-4,
slightly improved), D3n-floor retention holds. Against
1179's banked CTRL rows the ε = 0 guard differs only by the
route note registered in advance (spectrum_mp vs
margins_mp_from_that: |Δmin_margin| ≤ 2.9e-6, Δs = 0.0).

**Best rung** ε = +0.04 (all rungs 14 passes; tie-break most
Type-I) re-read at β = 0.1363: 80/120 Type-I, **14/120
passes, same 14 radii**.

**Support interior** (acceptance-set rule, ε = +0.04,
β = 1): ±0.000125 near-knot offsets around each pass radius,
28 points — all Type-I, all min_margin ≥ 0, 14/28 full
passes (the inward offset of each anchor); the 14 failures
are D3n dust (~3e-12), not margin or type failures. Sampled
strength only; no interval claim is made or supported.

## 4. Verdict basis

- **K1p** (≥ 12/120 full passes at some ε ≠ 0, guard
  undegraded): 14/120 at every ε ≠ 0, guard undegraded
  everywhere. **Letter met.**
- **K2** (0 passes at every ε, or margins negative at every
  Type-I point at every ε): neither limb. **Not met.**
- Between-bars as registered does not describe this outcome
  either. The honest statement is the caveat on the face:
  **the bar was already met by the ε = 0 baseline** — the
  count criterion cannot distinguish spin's contribution on
  a host whose write anchors already pass. Spin's measured
  contribution is zero new passes, +16 Type-I at ε = +0.04
  of which 10 fail margins deeply.

## 5. Spend and incidents

| axis | spent | cap |
|---|---|---|
| audits | 0 | 40 |
| screens | 0 | 60,000 |
| refined | 888 | 4,000 |

888 = 860 projected + 28 support-interior contingency
(registered ≤ 120, fired because passes ≥ 12). One
append-only spend file; unique builder tag
`p1269_brep_rot_v1`; first read on the fresh builder charged
before reading (cost > 0, I-1251-2); banked rows read-back
verified per tranche; JSON only, no pickle.

- **I-1269-1**: inherited p752 RuntimeWarning (log of
  negative argument, guarded in the lineage lib) in driver
  logs; no deciding read affected.

## 6. What remains / reopening condition

Decided at kill-test depth: cancellation-scale rotation on
BREP adds no passes over BREP unspun, and its Type-I gains
at ε = +0.04 arrive with deep margin failures at inner
radii. A reopening mechanism must be judged by **pass-set
gain over the ε = 0 baseline** (points passing spun that do
not pass unspun), not by a raw count bar this host already
meets; any future registration on member genus should state
the bar in gain form. BREP and 982 remain NOT FTL-legal at
every outcome; no standing moves on this kill-test.

No ledger append by the coordinator; this memo and
`p1269_verdict.json` are the record.
