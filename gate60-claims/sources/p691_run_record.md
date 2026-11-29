# P69-1 RUN RECORD — STENCIL REPLACEMENT (F-P66-1a)

Written BEFORE any Phase-69 P69-1 number was computed (2026-11-22).
Worker for item P69-1 of Phase 69, per `phase69/CHECKPOINT69.md`
§"P69-1 — STENCIL REPLACEMENT". This record states the chosen scheme,
the exact ladder rungs, the second path, and re-runs the sign check, as
registered. Nothing in CHECKPOINT69.md is edited by this worker.

Interpreter: `~/workspace/warp-pilot/venv/bin/python` (numpy 2.5.5,
scipy 1.18.1). float64 everywhere.

## 1. Object (fixed, restated)

P60-1R route A assembly on its two controls — constant β = 0.45
(ρ_const, true 0) and flat (ρ_flat, true 0) — β_site = 0.45,
KN = 1 − β² = 0.7975, cut Λ = 6, cuts {2, 3, 4.5, 6} read at every
rung. ONE stage replaced: the FD pair extraction. Inherited unchanged:
numeric GF blocks (phase69/gf_cache_p601r/ + phase69/gf_p66/),
analytic const-β lead blocks (`p661_lib.const_blocks`), the (ξ, k⊥)
quadrature and `T_integral`, bracket1 = T_GF − T_lead. No wall read.

## 2. Chosen scheme (PRIMARY): (S1) ODE-DERIVATIVE ASSEMBLY

Motivation. For the two controls the pair function is, per (ξ, k⊥),
a function g(D) of the signed separation D = x − x′ only (constant
coefficients), and the three bilinears the assembly consumes are
exactly

  P   = g(ε),
  Dxx = ∂x∂x′ G|_{D=ε} = −g″(ε),
  A   = (∂x − ∂x′) G|_{D=ε} = 2 g′(ε),

(signs re-checked numerically in §6 before any ladder read). The
inherited extraction estimates g, g′, g″ by differencing tabulated
7×7 block entries at the single locked separation ε = 2h. The
replacement instead obtains g′, g″ from the differential equation
the GF satisfies: for D > 0, g solves the homogeneous constant-
coefficient ODE

  −(1−β²) g″ + 2ξβ g′ + (ξ² + k⊥²) g = 0,

whose two characteristic roots are known in closed form,

  λ± = (ξβ ± S)/(1−β²),   S = sqrt(ξ² + (1−β²) k⊥²)

(with β the control's β_s and ξ the SIGNED full-line ξ; for the
negative-ξ full-line rows, sourced from the β → −β blocks, the
(ξ, β) → (−ξ, −β) symmetry of the operator makes the same formula
apply — stated here, exercised by the (D-sub) self-check). Hence
g(D) = C₋ e^{λ₋ D} + C₊ e^{λ₊ D} on D ∈ [0, 6h]. The extraction is:

  (i)   read the pair samples g_m = G(x′₀ + mh, x′₀), m = 0..6, from
        the block column c = 0 (source fixed at the block's left
        column; separations 0..6h) of the full-line block, per
        (ξ, k⊥);
  (ii)  least-squares fit (C₋, C₊) to {g_m} with column-scaled design
        [e^{λ₋ mh}, e^{λ₊ mh}] (degenerate case |λ₊ − λ₋|·h < 1e-8:
        basis [e^{λ₋ D}, D e^{λ₋ D}]);
  (iii) evaluate P = g(ε), Dxx = −g″(ε), A = 2g′(ε) analytically
        from the fitted ODE form at ANY ε > 0.

ε is a continuous dial, wholly independent of h: an ε → 0
extrapolation at fixed h and an h-refinement at fixed ε are
separately posable — requirement (a). No tabulated entry is ever
differenced — requirement (b), different in kind from the 7×7 FD
pair difference. The SAME S1 extraction consumes the analytic lead
blocks (which are exactly of the fitted ODE form, so the lead's S1
extraction is exact up to the fit's arithmetic), keeping bracket1
an identical-assembly difference. The per-(ξ,k⊥) fit's relative
residual (max over m of |fit − g_m| / max_m |g_m|, aggregated as
median/p99/max per rung) is reported at every rung as the
extraction's own instrument read.

Instrument checks run before the ladder (in the G0 script, results
reported there): (T1) Toeplitz check — block entries depend only on
r − c up to boundary-reflection size: max relative deviation of
G(r,c) from the c = 0 column's g_{r−c} over the block, per config;
(T2) bilinear sign check of §2's formulas against the inherited FD
stencils applied to the ANALYTIC blocks (where both are defined):
P, Dxx, A from S1 at ε = 2h vs `entries_to_bilinears_pair` on the
analytic blocks — agreement to FD-truncation size (reported, bar:
same sign and within 25% in the T_integral at cut 6 for both
controls — a sign/form check, not an accuracy claim).

## 3. (G0) REPRODUCTION GATE (before any new number)

With the INHERITED extraction (`p661_lib.bracket1` + `fit_eps`,
cache path pointed at phase69/gf_cache_p601r/): ρ_const =
−0.022745503555538192 and ρ_flat = −0.030870801291118338 nat/m⁴,
each ≤ 1e-6 relative; flat Fewster–Eveson Gaussian gate ≤ 1e-9
relative (`p661_lib.fe_gate`). The ladder does not run unless G0
passes.

## 4. THE LADDER (exact rungs, within the registered envelope)

ε-ladder (relative class, all E/H rungs): ε/h ∈ {0.5, 0.75, 1.0,
1.5, 2.0, 3.0, 4.0} — 7 values spanning [h/2, 4h] (registered:
≥ 5 values spanning at least [h/2, 4h]).

- AXIS E (ε at fixed h): h ∈ {0.125, 0.0625}, Q baseline
  (dξ, dk⊥) = (0.075, 0.12), L = 200, cache blocks. Read at each h:
  bracket(ε) per ε per cut; ε-extrapolation fit (inherited model
  R(ε) = ρT + aε² + bε² log ε) per cut; ρ = ρT/KN (const) or ρT
  (flat).
- AXIS H (h at fixed ε-class): h ∈ {0.25, 0.125, 0.0625, 0.03125},
  same relative ε-ladder, Q baseline; sources: cache (h ≥ 0.0625),
  gf_p66 H1 blocks (h = 0.03125). PLUS a fixed-absolute-ε
  diagnostic: the single-ε bracket at ε = 0.125 (which lies in
  [h/2, 4h] for every h in this axis) read per h, reported as a
  diagnostic only (not an extrapolated read).
- AXIS Q: h = 0.125, same relative ε-ladder, (dξ, dk⊥) ∈
  {(0.075, 0.12) [= Axis-E h = 0.125 rung], (0.0375, 0.06) [Q1],
  (0.01875, 0.03) [Q2]}, gf_p66 Q-tagged blocks.
- RUNG C69 (certification candidate): h = 0.03125 × Q2 (gf_p66
  Q2 blocks at h = 0.03125), same relative ε-ladder, L = 200.
- STRETCH rung: h = 0.015625 (gf_p66 H2 blocks), Q baseline, same
  ε-ladder — run as an additional Axis-H point (the substrate
  carries it; stated here before solving).

READS AT EVERY RUNG (registered): ρ_const, ρ_flat from the
ε-extrapolation at cut 6; the same at cuts {2, 3, 4.5}; per-ε
bracket values; fit residual (max |fit − bracket| over the ladder)
and fitted (ρT, a, b); finest-four fit (the four smallest ε);
model-variant spread at the deciding rungs (Rung C69, Axis-E
h = 0.125 [the D-x baseline], Axis-H h = 0.03125): fits M1 full
(inherited), M2 drop-log (ρT + aε²), M3 drop-quad (ρT + bε² log ε),
M4 add-ε⁴, M5 add-ε⁴ log ε — each full-ladder and finest-four —
plus M6 constant-only (ladder mean) reported separately as the
control; spread = [min, max] over M1–M5 (both restrictions).

## 5. DIAGNOSTIC ARMS (exact settings)

- (D-x) SWAP-BACK: baseline setting = h-set {0.375, 0.25, 0.125,
  0.0625} inherited (its ρ is the G0 read) vs the replacement at
  the single-h baseline h = 0.125, Q baseline (the Axis-E rung) —
  SAME cache blocks, one script. The (A-ext) 5× test is applied
  to |ρ_const|: inherited 0.0227455 vs replacement at h = 0.125;
  the replacement at h = 0.0625 and 0.03125 reported alongside.
- (D-β): β ∈ {0.225, 0.1125} at (i) baseline: h = 0.125, Q
  baseline, gf_p66 B-tagged blocks, β = 0.45 partner from cache;
  (ii) finest: h = 0.03125, Q2, gf_p66 BC-tagged blocks, β = 0.45
  partner from Rung C69. ρ_flat partners: cache (i) / flat Q2
  h = 0.03125 (ii), each at the same h and ε-ladder. Δ(β) =
  ρ_const(β) − ρ_flat; exponent fitted log-log over β ∈ {0.1125,
  0.225, 0.45} at each setting (P66-1 comparison: β^2.54 BASE /
  β^2.70 Rung C under the inherited extraction).
- (D-sub): flat control, numeric full-line blocks replaced by the
  analytic β = 0 blocks at every ξ (const_blocks on the full line,
  consumed as "blocks" by the S1 extraction, lead likewise S1):
  bracket1 must be ≡ 0 up to the extrapolation's arithmetic —
  reported as the max |bracket(ε)| over the ε-ladder and the
  fitted ρ_flat. Also run for the const control (β = 0.45) as a
  companion read.

## 6. Sign check (re-run, P13-3 lesson)

The assembly's formulas checked against their prose numerically
in the G0 script, before the ladder:
 (S-a) Killing norm at the site: −(1 − 0.45²) = −0.7975 exactly;
 ρ_const = ρT/0.7975 with ρT the fit intercept — sign convention
 inherited from P60-1R/P66-1 and reproduced at G0.
 (S-b) S1 bilinear signs: on analytic blocks, S1's (P, Dxx, A) at
 ε = 2h vs the inherited pair stencils' (P, Dxx, A) — the
 T_integrals must agree in sign (check T2 of §2). Prose: Dxx =
 −g″(ε) (mixed derivative of a function of x − x′), A = +2g′(ε)
 (∂x gives +g′, ∂x′ gives −g′, A is their difference).
 (S-c) λ₋ < 0 < λ₊ for (ξ, k⊥) ≠ (0, 0) (decaying/growing split);
 asserted in code over the grid.

## 7. SECOND PATH (certification clause (v), stated before solving)

INDEPENDENT IMPLEMENTATION OF THE NEW EXTRACTION — the
DISCRETE-PROPAGATOR extraction: the numeric GF's own difference
equation (the Thomas-solver recurrence of `p661_gf.py`) has
characteristic roots r₁, r₂ (roots of −(1−β²)(r² − 2r + 1)/h² +
ξβ(r² − 1)/h + (ξ² + k⊥²) r = 0); the pair function is
g(D) = C₁ r₁^{D/h} + C₂ r₂^{D/h}, amplitudes least-squares fitted
to the same samples g_m, derivatives from the discrete
log-derivatives λd_i = log(r_i)/h. This path shares NO code with
the primary's continuous-ODE roots. It is run at every deciding
setting (Axis-E h = 0.125, Axis-H h = 0.03125, Rung C69, and any
certified setting). Clause (v) concurrence: same sign and same
magnitude class (within a factor 2) of ρ_const.

## 8. CERTIFICATION

Judged ONLY under CHECKPOINT69's phase certification rule,
clauses (i)–(v), at single fully-stated settings; candidates
evaluated in this order: Rung C69 (h = 0.03125, Q2); Axis-H
h = 0.03125 (Q baseline); Axis-H h = 0.0625; Axis-E/H h = 0.125.
Clause (iii) perturbations: each dial moved one rung of this
item's ladder (h one step, (dξ, dk⊥) one Q step, ε-ladder class
shifted to ε/h ∈ {0.75, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0} — stated
here before solving). Clause (iv): full-ladder vs finest-four
fits at the candidate setting. The 5×10⁻³ bar is NOT lowered.

## AMENDMENT 1 (2026-11-22, post-hoc, recorded before any ladder read)

The (G0) reproduction passed EXACTLY (rel. diff. 0.0 on both
controls; FE gate passes). The original T2 instrument check FAILED,
and its failure was anatomised at a single point (ξ = 1, k⊥ = 1,
β = 0.45, h = 0.125, ε = 2h) before any change was made:

- S1's P and A agree with both the closed form and the FD pair
  stencil (P = 0.282080; A: S1 −0.630097, FD −0.632146).
- S1's Dxx = −g″(ε) = −0.351870 (closed form, exact) vs the FD pair
  stencil's +0.760176. ANATOMY: the pair stencil's mixed difference
  (G(6,4) − G(6,0) − G(2,4) + G(2,0))/(16h²) has corners at
  separations {2h, 6h, −2h, 2h}; its inner x-difference at x′ = 4
  straddles the source cusp at D = 0, so the stencil is NOT an
  approximation to the split mixed derivative ∂x∂x′G at separation
  ε — it carries a cusp-crossing (derivative-jump) contribution,
  (g′(0−) − g′(0+))/(4ε)-class with g′(0+) − g′(0−) = −1/(1−β²).
  The original T2's premise (FD stencil ≈ split bilinears on the
  analytic blocks, 25% agreement) is therefore FALSE as stated —
  the discrepancy is the phenomenon under study, not an S1 defect.

AMENDMENT: T2 is replaced by a closed-form instrument check — S1
on analytic blocks vs the exact split bilinears P = e^{λ₋ε}/(2S),
Dxx = −λ₋² e^{λ₋ε}/(2S), A = 2λ₋ e^{λ₋ε}/(2S) per (ξ, k⊥), bar
max relative deviation ≤ 1e-6 over S > 0.05. The FD-vs-S1
T_integral comparison is reported as INFO in the G0 JSON. The S1
extraction itself, the ladder, the arms, and all bars are
UNCHANGED. (G0)'s registered content (reproduction + FE gate)
already passed and is unaffected.

## 9. Verdict

Read off the registered attribution rules (A-ext)/(A-pair) and
returned in one of the four fixed forms of CHECKPOINT69 §P69-1,
with ≥ 1 follow-up and the C12 line in the memo.
