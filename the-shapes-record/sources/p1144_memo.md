# Phase 1144 — Gate-68 Rotating: The Port and The Screen — MEMO

**Verdict: R2.** The port validates on every registered
bar; the screen runs at ε = 2e-3 through the rotating
route; the member fails BOTH legs of 1119's screen at its
binding cell. It is not a Gate-70 base candidate.

Charged in ledger entry 2222. Registration:
`p1144_registration.md` (filed before any read; the touch
restatement on its face). Route code:
`phase1144/work/p1144_lib.py` (that_mp_rot + the (y, w)
family port). Spend: ONE append-only file,
`phase1144/results/p1144_spend.jsonl`, mirrored after
every stage; cap guards hard on every axis, reading the
cumulative file inside the iteration loops.

## 1. The port (that_mp_rot)

788's closed-form assembly at mp on the p980-dressed
carriers: jets of (α, β̄) from the dressed bank (genuine
CubicSplines, σ ≡ 0, no writes — re-verified at stage 0),
the two-component position-dependent shift
u = (−βS + εSy, −εSx, 0) with its analytic derivatives,
the spatial block and g_tt = −(α² − |u|²) verbatim, and
788's Δ closure. One derivation worth banking: with
S = α² − 1 the shift's squared norm closes as
|u|² = S²β² + εS²(−2βy + ε(x² + y²)), so the correction
788 writes through Δ is exactly this — the assembly
needs no separate Δ evaluation beyond it. Post-processing
(the Type-I test, the Eulerian T̂, the adapted frame,
the m and D3n legs) is that_mp987's, verbatim.

Build checks (unregistered code checks, charged honestly
to the spend file): the f64 twin's metric against 788's
`closed_factory` — max abs diff 2.22e-16 over 179 audit
points; centred-FD check of the twin's analytic dg/d2
against the factory — dg max 3.63e-10, d2 max abs
1.16e-5 (32 points, FD truncation scale); the mp route's
g against the factory — 2.22e-16 over 8 points.

## 2. Validation (stage 1; `p1144_validation.json`)

- **V-A (comparison, cross-path):** 70 registered points
  (KT-2's/KT-3's cells + the band_left 4), ε = 0, new
  route vs standing route: max |ΔT̂| 3.39e-20,
  |Δmin margin| 2.44e-19, |ΔD3n| 2.69e-24; Type-I and
  margin patterns agree everywhere. PASS, orders inside
  the registered comparison bars.
- **V-B (reproduction, same path):** KT-2's and KT-3's
  cell records re-read through the rotating route at
  ε = 0 reproduce 1143's banked records at **diff 0.0 on
  every field**. PASS.
- **V-F:** f64 legs vs mp legs at ε = 2e-3 on V-A's
  points: max |Δec| = max |Δm| = 3.25e-19, |ΔD| 0.0.
  PASS.
- **V-C (rotating pilots):** band_left idx 0 at ε = 2e-3
  CERTIFIES — floor_m +2.2436418623224792e-04, floor_D
  +7.903237801751397e-10 (the subject at ε = 0:
  +2.2691289874810031e-04; the rotation costs 2.55e-06
  of floor at that cell). thin_sec idx 0: floor_m
  −2.3131735627714586e-09 (subject −2.31314059319051e-09).
  PASS.
- **V-D:** Q1 (same-path `p789_lib.quote_record`) —
  tier_M 1.8277521018470714e-07, BAD 0, defended True,
  diff 0.0. Q2 (the same record re-quoted through the
  port's stack) — identical, diff 0.0. PASS.

**Validation passes. The route is not convicted.**

## 3. The family port (stage 2; `p1144_family.json`)

The (y[30], w) family with the registration's touch
restatement on its face: y under 1119's carrier-jet rule
verbatim; **w under read-based touch** — w touches a cell
iff an f64 leg component (m or D, minimum over the cell's
9 samples) changes by > 0.0 exactly under +h or +100h at
the cell. Smoke at KT-2's cell: subset 30/31 (only y[0]
non-touching); w touches (responses 3.19e-12 / 3.19e-10
— the rotation genuinely reads through the w knob).

## 4. The screen (stages 3 + 3b; `p1144_screen.json`,
`p1144_screen_correction.json`)

The scan at ε = 2e-3, through that_mp_rot, 20 cells:

| window | result |
|---|---|
| band_left, β = 0.1363 | **8/8 certify** — floor_m +1.9852011348917418e-04 … +2.2436418623224792e-04, floor_D +7.08e-10 … +1.03e-09 |
| thin_sec, β = 1.0 | 0/8 — idx 50/75/100/125/150 m leg undefined (non-Type-I samples); idx 25/175 B_m = inf (non-Type-I points inside the stencil reach); idx 0 floor_m −2.31e-09 |
| doorway, β = 1.0 | 0/4 — idx 20/40/60 m leg undefined; idx 0 floor_m −1.487e-06 |

The member at its defended rung (β = 0.1363) is
certificate-clean across the whole scanned band WITH the
rotation on — a genuine positive read. At β = 1.0 the
field is not viable, exactly as 789's banked sweep said
(defended at β ∈ {0, 0.1363} only; β = 1 Tier M
−4.125380e-04).

**Binding cell** (1119 stage-0's rank_key verbatim —
see I-1144-2): **thin_sec idx 50, β = 1.0, r ∈ [2.55,
2.56], θ ∈ [0, π/10]** — baseline m leg UNDEFINED
(sampled_m None; f64 baseline defines 7/9 samples, min
−3.359034363681948e-11), floor_D −7.33e-23, allowance
1e-8. Touch subset 17 (y[1..15], y[29], w).

- **C2 (reach): FAIL.** The probe stalls at iteration 1
  (diag: lp_fail 0, guard_reject 0, no_improve 4 — the
  family's local motion does not improve the
  lexicographic objective at all). No step is accepted,
  so the deciding read is the scan read of the stall
  state: sampled_m still undefined → reach undefined,
  **reach_ratio 0.0**.
- **C1 (separation): FAIL.** For an undefined baseline a
  probe is material only if it defines all 9 samples or
  raises the defined count with a finite min_m. No probe
  does either: the defined count stays 7/9 under every
  one-sided probe, and the best dmin_m_100h is +2.13e-16
  (y[1]) — dust. No immaterial D-spender exists either
  (max |dmin_D_100h| 4.3e-23 over the table), and the
  deciding D spend is exactly 0.0. This is 1135's
  failure form — **absence of separation evidence**,
  not the coupled form: at this cell the (y, w) family's
  motion neither moves the m level nor spends D; the
  level is simply not there to separate (the samples are
  non-Type-I).

For completeness, stage 3's run at thin_sec idx 175
(the cell the prose-form tie-break picked first) reads
the same way: C1 FAIL, C2 FAIL (stall no_improve ×4,
reach_ratio 0.0, baseline sampled_m
−1.7912363400101776e-10 against need 5.02e-08, B_m =
inf). The correction changes the deciding cell, not the
verdict.

## 5. Spend

| axis | spent | cap |
|---|---|---|
| audits | 8 | 20 |
| screens | 51 | 6,000 |
| refined | 656 | 2,000 |

(f64_points 4,814; screens_direct 2.) Guards hard on
every axis throughout; no cap approached. EC-F closes
byte-identical (16 foreign files re-hashed at close,
matching stage 0's open record).

## 6. Incidents (on the memo's face)

- **I-1144-1 (cache-reuse expectation).** The
  registration said the V-C pilot cells' reads would be
  cached and reused by the scan at no further charge.
  The point cache is per-process and the stages ran as
  separate processes, so the scan re-read and re-charged
  the two pilot cells (+42 refined; 656 total vs ~614
  with reuse). Accounting stayed honest — every compute
  charged; no cap approached.
- **I-1144-2 (binding-cell tie-break deviation and
  repair).** Stage 3 selected the binding cell with the
  registration prose's tie-break (window order, then
  sampled_m, None mapped to +inf) and ran at thin_sec
  idx 175. 1119 stage-0's `rank_key` — the lineage's
  operational form — orders (floor_m, sampled_m, window,
  index) with None mapped to −inf, which selects
  **thin_sec idx 50**. Stage 3b re-derived the binding
  cell from the banked scan with 1119's key verbatim and
  ran the full binding-cell machinery there; **the
  screen's verdict rests on stage 3b**. Stage 3's
  idx-175 record is retained and labelled
  (`p1144_screen.json`, and `stage3_idx175_record` in
  the verdict file); both cells fail both legs, so the
  verdict is unchanged, but the deciding cell on the
  record is idx 50.
- **I-1144-3 (stage 3b's first run killed).** A service
  restart killed stage 3b's first run after it printed
  the corrected binding (its partial charges — 18 f64
  points — stand in the cumulative file and were
  re-charged by the re-run; the file carries both, and
  the totals above include them). The re-run under
  setsid completed; no deciding read was lost.
- **I-1144-4 (observation).** The factory's own
  RuntimeWarning (p658's masked log evaluated under
  np.where, inherited via p752) recurs on builds — the
  same observation as 1143's I-1143-3; no read affected.

## 7. What this settles

The rotating member is now readable by a validated sound
route at ε = 2e-3 (the G-D obstruction is removed), and
1119's screen has run on it under its own name. The
answer is R2: at its binding cell — β = 1.0, where the
member was never defended — the field's m leg is
undefined and the (y, w) family cannot separate or
reach. The changed-base campaign's record stands: every
candidate so far fails at least one leg. The member's
own positive content survives the screen intact: at
β = 0.1363 the rotating field certifies across the whole
scanned band_left window at ε = 2e-3.

No ledger append by the coordinator; this memo and
`p1144_verdict.json` are the record.
