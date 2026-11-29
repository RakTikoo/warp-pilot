# P69-1 MEMO — STENCIL REPLACEMENT (F-P66-1a)

Worker memo; verdict read off the registered attribution rules of
CHECKPOINT69 §P69-1. Checker `p691_check.py`: **ALL PASS** (33
checks recomputed from `results/p691_g0.json` +
`results/p691_results.json`). Run record:
`results/p691_run_record.md` (scheme stated before computing;
Amendment 1 dated and post-hoc, recorded before any ladder read).
Interpreter: `~/workspace/warp-pilot/venv/bin/python`. float64.
INTERRUPTION, ON RECORD: the first main run was killed by a service
restart before writing any output; it was re-run from the (G0)-passed
state and completed; no numbers affected.

## VERDICT (fixed form)

**RESIDUE DIES WITH THE STENCIL — BAR NOT REACHED**

Certification: **NOT achieved.** Clause (i) fails at every
candidate setting (best read 0.008487 nat/m⁴ at the stretch rung,
bar 5×10⁻³, not lowered). P69-4 is not unlocked by this item.

## The replacement

(S1) ODE-DERIVATIVE ASSEMBLY (run record §2): per (ξ, k⊥) the pair
function's derivatives come from the GF's own ODE — g(D) =
C₋ e^{λ₋D} + C₊ e^{λ₊D}, λ± = (ξβ ± S)/(1−β²), amplitudes
least-squares fitted to the block's pair samples (separations
0..6h, source column c = 0); P = g(ε), Dxx = −g″(ε), A = 2g′(ε)
evaluated at any ε — ε and h are independent dials. The same S1
extraction consumes the analytic lead, so bracket1 remains an
identical-assembly difference. On analytic blocks S1 reproduces
the closed-form split bilinears to ≤ 5.5×10⁻¹³ (G0 JSON, amended
T2 — see below).

## (G0) — PASS, EXACT

ρ_const = −0.022745503555538192 and ρ_flat =
−0.030870801291118338 nat/m⁴ reproduced from the phase69 substrate
with the inherited extraction, rel. diff. 0.0 each; flat
Fewster–Eveson Gaussian gate passes (≤ 1e-9). Sign checks pass
(Killing norm −0.7975; λ₋ < 0 < λ₊ off the origin).

INSTRUMENT FINDING (Amendment 1 to the run record, anatomised
before any ladder read): the inherited FD pair stencil's Dxx is
NOT an approximation to the split mixed derivative. At (ξ, k⊥) =
(1, 1), β = 0.45, h = 0.125: S1/closed-form Dxx = −0.351870 vs the
stencil's +0.760176 (P and A agree). The stencil's mixed-difference
rectangle has corners at separations {2h, 6h, −2h, 2h}; its inner
difference straddles the source cusp at D = 0 and carries the
derivative-jump term (g′(0+) − g′(0−) = −1/(1−β²)). In the
inherited bracket1 that cusp contamination is identical in T_GF
and T_lead and cancels — one concrete mechanism by which the FD
stage masked the GF solve's own discretisation error, which the
replacement now exposes (below).

## Deciding numbers (cut 6, M1 ε-extrapolation, nat/m⁴)

Axis H (Q baseline; ε/h ∈ {0.5, 0.75, 1, 1.5, 2, 3, 4}):

| h | ρ_const | ρ_flat |
|---|---|---|
| 0.25 | +0.579278 | +0.459972 |
| 0.125 | +0.305942 | +0.226063 |
| 0.0625 | +0.107626 | +0.074820 |
| 0.03125 | +0.031618 | +0.021665 |
| 0.015625 (stretch) | +0.008487 | +0.005825 |

No plateau anywhere: successive ratios grow toward 4 (last two
steps 3.41×, 3.73× const). Log-log exponents: all-fit 1.546
(const) / 1.599 (flat); last-three 1.83; last-two 1.897 / 1.895 —
an h²-class scaling law, exponent converging to 2. Rung C69
(h = 0.03125 × Q2): ρ_const = +0.031613, ρ_flat = +0.021661 —
Q-invariance holds (Q1/Q2 at h = 0.125 agree with Q baseline to
< 10⁻³ relative): the replacement has not re-opened the
quadrature. Fixed-ε = 0.125 diagnostic bracket falls likewise
(0.494 → 0.00235 over the axis, last-step exponent 2.16).
Per-cut at C69 (const): 4.70×10⁻⁵ (cut 2), 5.43×10⁻⁴ (3),
5.93×10⁻³ (4.5), 3.16×10⁻² (6) — the residue is carried by the
high-(ξ, k⊥) region, the same ladder-top sector whose diagonal
calibration error P66-1's (D-cal) measured. Model-variant spread
at C69 is narrow ([0.0284, 0.0337] over M1–M5, full + finest-four):
at fine h the ε-fit is not the problem under the replacement.

## Arms

- (D-x) SWAP-BACK, stated plainly: at the baseline setting
  (h = 0.125) the replacement reads ρ_const = +0.305942 against
  the inherited −0.022746 on identical blocks — FARTHER from 0,
  opposite sign. The registered (A-ext) 5×-toward-0 baseline
  clause therefore does NOT fire, and this memo does not claim
  it. What the swap-back + ladder jointly show is the mechanism:
  the FD stencil's cusp contamination cancelled GF discretisation
  error inside the inherited bracket at coarse h while pinning
  the ε = 2h read to a refinement-resistant plateau (−0.0239 at
  P66-1's Rung C); under S1 no plateau exists at any rung — the
  P66-1 term does not survive the replacement — and what remains
  is the GF solve's h² systematics, exposed. At the stretch rung
  the replacement's read (+0.008487) is already 2.5× below the
  inherited ladder's best (0.02153, P66-1 H2) and falling.
- (D-β): Δ(β) ∝ β^2.15 at BASE (h = 0.125) and β^2.21 at the
  finest setting (h = 0.03125, Q2) — super-quadratic, the same
  shape class as P66-1's β^2.54–2.70 under the old extraction,
  now attached to a scaling (not plateauing) read. Δ(0.45):
  0.079879 (BASE) → 0.009951 (finest).
- (D-sub): full substitution returns bracket1 ≡ 0.0 exactly
  (max |bracket| over the ε-ladder at cut 6 is 0.0 for both the
  flat and const controls) — the replacement assembly's
  self-check passes.

## Certification (phase rule, clauses (i)–(v))

Candidates C69, H h = 0.03125, H h = 0.0625, E h = 0.125, stretch
h = 0.015625: (i) FAILS at all (0.0316 / 0.0316 / 0.1076 / 0.3059
/ 0.008487 vs 5×10⁻³); (ii) passes at all candidates (e.g. stretch
0.008487 ≤ 3 × 0.005825); (iii) a scaling law exists (exponent
→ 1.90, above) but cannot rescue clause (i); the ε-shift
perturbation at C69 reads +0.029975 (no lone zero-crossing);
(iv) passes at the fine candidates (C69: full 0.031613 vs
finest-four 0.033127, 4.8%; stretch: 2.25%); (v) the second path
(discrete-propagator implementation, run record §7) concurs in
sign and magnitude class at every deciding setting (C69: +0.031549
vs +0.031613; h = 0.125: +0.296918 vs +0.305942). NOT CERTIFIED —
clause (i) alone binds. The bar was not lowered.

## Attribution

(A-pair) does NOT fire: the two extractions do not plateau at a
common value class — the inherited extraction plateaus at
−0.023-class while S1 falls through zero's neighbourhood with
h² scaling and opposite sign. (A-ext)'s baseline clause does not
fire either (see D-x). The verdict form above is nevertheless the
registered form the reads select: the refinement-resistant term
P66-1 identified is a property of the FD pair extraction (it
exists only inside that extraction's cusp-cancelling bracket),
and the replacement's own residue is ordinary, scaling GF-solve
systematics with a fitted crossing — the anatomy form 2
registers. The specific respect in which (A-ext)'s letter is not
met is stated here, not smoothed over: at coarse h the
replacement's exposed systematics exceed the inherited read.

## Follow-ups (registered)

- F-P69-1a (the fitted crossing): generate GF blocks at
  h = 0.0078125 (Q baseline and Q2) and re-run this item's S1
  certification at that setting. Predicted by the last-two
  exponent (1.897): ρ_const ≈ +0.0023 (all-fit exponent 1.546:
  ≈ +0.0029) — below the 5×10⁻³ bar with clause (ii) predicted
  to hold (flat ≈ +0.0016–0.0019); crossing h ≈ 0.0118. This is
  a one-rung extension of the registered ladder, decided by
  clauses (i)–(v) as written.
- F-P69-1b (mechanism): the binding term under the replacement is
  the GF solve's discretisation error in the split bilinears,
  concentrated at high (ξ, k⊥) (per-cut profile above; (D-cal)'s
  ladder-top sector). A higher-order or Richardson-extrapolated
  GF solve at fixed h attacks exactly that term and would lower
  every S1 rung; registered as the assembly-level follow-up if
  F-P69-1a's rung is not run.

C12: a subtraction-certification result on a pre-existing designer
configuration; no transport claim; no row priced by this item.

Files: `p691_lib.py`, `p691_g0.py`, `p691_main.py`,
`p691_check.py`; `results/p691_run_record.md`,
`results/p691_g0.json`, `results/p691_results.json`,
`results/p691_memo.md`.
