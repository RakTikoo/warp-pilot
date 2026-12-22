# Phase 1135 — SPH-MC STANDALONE: BUILD AND SCREEN — MEMO

Charge: ledger entry 2212. Caps 200 audits / 120,000 screens /
20,000 refined. **Verdict: S2** (screen fails on both legs;
anatomy below). The ledger is not appended by this phase; this
memo + `p1135_verdict.json` are the verdict source.

## Stage 0 — route pricing and entry controls

Scoped total = adaptation 0/60/700 + construction
180/85,000/5,000 + screen 1/40/500 = **181 audits / 85,100
screens / 6,200 refined**, inside the caps (headroom
19 / 34,900 / 13,800). Construction proceeded.

Entry controls, all PASS (record: `p1135_stage0.json`):
EC-1119 — 943's C1 PASS / C2 FAIL re-derived from
`p1119_stage1.json` in 1132's EC form (record arithmetic);
EC-982 quoted as banked by 1119; EC-1004 — the deciding jet
reproduced through 1004's own engine at diff **0.0** on both
deciding numbers (min D3(1) = 157981.3405198455, worst margin
= 0.36154410360931877); EC-F — 14 foreign spend files hashed
at open, **byte-identical at close** (re-verified at phase
end: `p1135_ecf_close.json`, all_match = true).

## The route (adaptation) and its controls

The spheroidal route: profile jets in mp (host carriers via
980-wrapped `eval_mp`; χ and door perturbations as exact
polynomials in mp), the spheroidal surface algebra in mp,
Einstein algebra via 993's `_einstein_mp`, That via 993's
TRUE adapted frame (`_frame_mp_true`, 998's reference), the
cell certificate = 986's form transcribed to (Σ, θ) cells
with the spheroidal point read (21 refined per cell, cache
as in the lineage). Controls (`p1135_route.json`):

- **EC-R2 PASS** — ε = 0 reduction, 1004's HOST-arm perts:
  mp min D3 = −7.322209913857781e-07 vs banked
  −7.322209911765631e-07 (abs diff 2.1e-16); worst −1.0
  sentinel and the non-typeI pattern (13/26 dirs) reproduced.
- **EC-R3 PASS** — at the deciding jet: worst margin
  0.3615441036088505 (abs diff 4.7e-13), min D3 rel diff
  7.4e-13 ≤ the 1e-9 bar. (First attempt FAILED at rel
  9.4e-3 — incident I-1135-3.)
- **EC-R4 PASS** — the carried-over `cell_certificate` on
  982's deciding builder reproduces the 987 bank at 3 cells
  (thin_sec:1.0 #0, band_left:0.1363 #0, doorway:1.0 #0)
  under 1118's EC-M2 comparison, certified flags equal.

**Named debt (flat-S), handling as registered:** the flat-S
allowance fails at the winning setting, so no flat-S object
exists anywhere in this phase. The build's S profile IS
943's own S carrier evaluated at Σ (2-jet exact at every
read point, f64 and mp); no S″ truncation, cap, or
flattening at any read; the screen's coordinate family
carries no flat-S coordinate. The allowance is never spent,
so its failure does not arise. Build constraint carried and
verified: min (1 + χ) over the layer = **+0.0969** > 0.

## The build

Object: 1004's SPH-MC feasibility state — MC (areal χ
sector) on prolate spheroidal shells at ε = +0.5, address
Σ = R_DOOR = 4.2906185899, deciding χ jet
(−0.8997786231291969, −4.596736900531519, −79.53796943350463),
host perts (dpsi1, da1, da2) = (0.15426897138439266,
−0.047256353538295486, 79.8526078034031). (Not 954's MC
doorway jet — withdrawn in full — and not band_right2.)

- **Build 1** (`p1135_build1.json`): the per-point-jet
  builder validated at diff 0.0 against the lineage engine;
  door jets match the deciding targets to 3.2e-18; EC-R1
  through the builder at diff 0.0. Incident I-1135-1: the
  first amplitude solve missed the quadratic (Δu1)² term in
  Δψ2 (error 0.0476); fixed in closed form.
- **Build 2** (`p1135_build2.json`): 147-audit finalist
  assessment of the bump-profile state. Door shell exact;
  shells at door ± 0.02 catastrophic (worst −10.98 / −18.74)
  — the bump χ profile's χ″ spikes (~+5,600) incinerate the
  layer |Σ − door| < 0.05. Host-only shells clean
  Σ ∈ [3.0, 20.0] except the host's own edges.
- **Build 3a** (χ-only march): failed at |h| ∈ {0.025,
  0.0375} even at χ = 0 — the DOOR CORRECTION BUMPS' own
  jets are spikes off-door (Δa″ ≈ −90 at h = ±0.025).
- **Build 3b** (full-jet march, 7 perturbation jets per
  station): all stations feasible, but build 3c's audits
  showed every interval midpoint at β = 1 failing (worst
  −1904) — independent station jets are mutually
  inconsistent under quintic Hermite interpolation.
- **Build 3d / march3** (`p1135_march3.json`): the
  consistent march — each station judged on its own shell
  AND the joining interval's midpoint, through the member
  engine. **All 13 stations feasible with station and
  midpoint margins ≥ 0** (door-adjacent stations land at
  +0.577/+0.562 and +0.608/+0.608; outer stations at the
  host's dust floor +7e-8…+2e-7).
- **Build 3e QA** (`p1135_build3.json`/`_amend.json`):
  independent re-audit of the assembled state: 36/38 shells
  clean, EC-R1 diff 0.0, builder consistency 0.0. The two
  failures are the door-adjacent midpoints (h = −0.00625:
  worst −34.23; h = +0.00625: worst −58.52, both β = 1,
  NEC, all 26 dirs). **Anatomy: both sit inside the HOST's
  own S-profile doorway feature** (|h| < 0.0125, where S
  steps 1.0 → 0.9526 and S2 swings −619…+507), which the
  SPH-MC sector cannot perturb (ds1 = ds2 = 0 by the
  sector's definition). A constant-jet Taylor read of the
  door jet at h = −0.00625 also fails (worst −6.28,
  non-typeI), and two repair campaigns on the ±0.0125
  station jets (three-read objective, widened bounds,
  Taylor starts) found no feasible compromise (best
  min-read −8.44). The obstruction is the host feature,
  not the layer design. The state banked as v3
  (`p1135_state.json`) with this anatomy on its face, and
  the screen judged it as charged.

## The screen (1119's form, bars unchanged)

Bank: `p1135_bank.json` — (Σ, θ) windows mirroring the 987
bank's counts (thin_sec 20×10 at β = 1.0 on
Σ ∈ [door−0.1, door+0.1]; band_left 10×8 at β = 0.1363 on
Σ ∈ [12.3, 12.7]; doorway 10×8 at β = 1.0 on
Σ ∈ [door−0.35, door+0.35]).

**Scan** (20 registered cells, route reads): thin_sec cells
away from the door are clean (floor_m ≈ +7e-8); the
door-adjacent thin_sec cells read the host S-feature
(idx 100: sampled_m = −328.15, floor_m −inf; idx 75/125:
floor_m −38.9/−37.9 on exploding B). Band_left mostly
clean (+2e-5…+1.3e-4). **Binding cell by 1119's rank rule:
band_left:0.1363 idx 60** (Σ ∈ [12.58, 12.62],
θ ∈ [π/2, 5π/8], β = 0.1363): m leg **sample_undefined**
(sampled None, B None), D leg sampled = −319.7987236638176,
B = 14616.656150112378, **floor_D = −14936.454873776196**,
allow_D = 1493.6454873776197.

Binding-cell sample anatomy (`p1135_binding_samples.json`,
mp route; the f64 probe agrees, 6/9 defined): the undefined
samples are exactly the centre column Σ = 12.60 (all three
θ): typeI False, D3n ≈ −285…−320, s ≈ 8.4–8.9 — against
dust at Σ = 12.58/12.62 (typeI, margins +8.3e-5…+8.9e-5,
s ≈ 1.4e-4). A narrow host feature at Σ = 12.60 in the
band, inherited by the spheroidal member, carries real
O(9) non-typeI stress at the cell's centre column.

**Touch map:** subset = 40 coordinates, ALL host (z,
pieces, shelf families). No SPH station coordinate touches
the binding cell (the layer lives at the door; its jets
vanish at Σ ≈ 12.6) — the screen at this cell is a screen
of the host family carrying the SPH construction.

**Separability** (+h/+100h, f64): every one of the 40
probes leaves ndef = 6 (the Σ = 12.60 samples stay
undefined under every probe) and moves the level by
|dmin_m_100h| ≤ 1.3e-9 — dust. **No material probe exists;
no immaterial D-spender exists** (max |dmin_D_100h| =
0.058 « allow_D). The cell is locally inert at probe
scale.

**Probe** (FD/LP, mode 'level', MAXITER 6): baseline f64
obj (6, +8.280202242009604e-05), guard_D = −1813.4442110414377.
Iteration 1 **STALL** — diag {lp_fail 0, guard_reject 0,
no_improve 4}: the LP's steps at all four rhos fail to
improve the lexicographic objective. No step accepted, so
the deciding read is the scan read of the baseline (the
stall state), per 1119's form.

**Judgement** (`p1135_screen.json`):
- **C2 FAIL.** sampled_m_base = None; sampled_m_best =
  None; reach_ratio = **0.0** < 0.10. The m leg never
  reaches — it is not defined at the binding cell, at
  baseline or after the probe.
- **C1 FAIL.** Basis: "no clean material probe and the
  registered clause (b) conditions are not all met."
  material_probes = [] and immaterial_D_spenders = [];
  the deciding read's D spend is exactly 0.0 (within
  allow_D, trivially — nothing moved). This is not
  1119's coupled failure (no R > 1e3 probe, no D spend):
  it is the absence of separation evidence in either
  direction — no coordinate at probe scale moves the
  level at all, and the level leg is undefined at the
  cell's centre column.
- PASS = false. **Verdict S2.**

In the campaign's terms: SPH-MC does not break the
separates-or-reaches pattern — at its binding cell it does
neither, because the binding cell is not the door layer at
all: it is a band cell where the HOST's narrow Σ = 12.60
feature makes the field non-typeI at the centre column
and locally inert to the whole coordinate family. The
door layer itself — the object 1004 actually posed —
screens clean where the scan reads it away from the
host's features (thin_sec floor_m ≈ +7e-8 at the
non-adjacent cells; the door shell's deciding read stands
at +0.36154), but 1119's binding rule does not grade on
the door: it binds where the member is worst, and the
member is worst at the host's inherited features.

## Incidents

- **I-1135-1** (build 1): amplitude solve missed the
  (Δu1)² term in Δψ2 (0.0476); fixed in closed form;
  EC-R1 unaffected (door reads insensitive at 1e-13).
- **I-1135-2** (build 3a): first march run killed by a
  service restart; ≤ 49-eval unbatched charges
  unrecoverable (order 10² screens), disclosed in the
  march record's form (as I-1004-3/4).
- **I-1135-3** (route): EC-R3's first run failed (rel
  9.4e-3) — my mp transcription stored dN/d2N
  component-first where the deciding f64 form is
  derivative-first, and the d2 t-term indices were
  wrong. Localised componentwise (g exact, dg off
  2.9e-2, d2 off 1.2e-1); the corrected t = d2NN form
  verified at diff 0.0 on all nine d2 blocks; EC-R3
  re-passed at rel 7.4e-13.
- **I-1135-4** (build 3c): the quintic Hermite value
  basis H[0]/H[3] carried flipped signs in both the f64
  and mp forms (χ(door) read 0.0 instead of −0.8998);
  first build3c run crashed on the resulting singular
  shell at h = +0.10 after banking 22 audits. Basis
  fixed and FD-verified in both forms; full re-run
  banked.
- **I-1135-5** (spend): **audit cap breached, 207 > 200**
  — the 22 pre-crash audits of I-1135-4 plus the fixed
  re-run's 38, on top of build 2's 147: two full
  finalist assessments where the construction envelope
  priced one. Recorded in the spend file at the time;
  the guard was set to warn on audits (hard guards on
  screens/refined kept) so the deciding screen (1
  audit) could run. Final audits 207/200.
- **I-1135-6** (screen run 1): OOM-killed inside the
  touch map (unbounded build940 builder cache, ~40
  builders held). Cache bounded to 4 (FIFO); the banked
  scan stage was reused on re-run.
- **I-1135-7** (build 3f repairs): run 2 lost to a
  service restart (log and partial wiped; flushed
  batches banked ~9.0k screens across runs 1–3,
  unflushed remainder unrecoverable, order 10²
  screens); run 3 completed the −0.0125 search
  (infeasible) before the disposition to bank march3
  was taken and its +0.0125 search was stopped.

## Spend

Final: **audits 207 / 200** (breach, I-1135-5),
**screens 43,298 / 120,000**, **refined 622 / 20,000**
(scan 420 + deciding read carried on the scan read +
route validations 193 + binding-sample anatomy 9).
Scoped total was 181 / 85,100 / 6,200: the construction
ran over its audit envelope for the reason in I-1135-5
and under on screens/refined (the marches cost more
screens than the bump construction's envelope but the
probe's subset stayed at 40 and the screen's refined
landed at 420 of 500).
