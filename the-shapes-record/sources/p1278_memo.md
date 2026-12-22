# Phase 1278 — The Lapse Spike — MEMO

**Verdict: K2 FAIL.** The lapse channel is priced and
closed at kill-test depth: at none of the 20 rungs does
any cancelled point pass, and the best margin anywhere
improves only **1.25×** over baseline — the registered
K2 clause (margins move < 2× at every rung) fires
outright. The channel is not inert: it writes stress at
full strength inside its own support, but at the
cancelled points its response is one to two orders too
weak inside the window where the site point keeps its
type, and beyond that window it degrades margins,
erodes Type-I, and collapses the D leg. Per the
registration, the fingerprint theory's coverage extends
to the linear carrier. Charged in ledger entry 2493
(the parent's fingerprint theory). Registration:
`p1278_registration.md`; statement before running:
`p1278_plan.json`. Spend: ONE append-only file,
`p1278_spend.jsonl`; cap guards hard, read inside
`charge()` before every stage and rung.

## 1. Novelty control — PASS to proceed

A free concentrated lapse profile has never been posed
at the cancelled points. The ledger's 285 "lapse" hits
are other generations and objects (member-era and
subluminal-era lapse profiles on their own ansätze;
the f(R)-sector classification of Phase 581, whose
scalaron Hessian is a gravity-sector field, not this
ansatz's lapse carrier; Phase 371's parametrix work).
Phases 1252–1277 contain no `_a`-perturbation pose.
Distinguished on their face:

- **1253**: its `_a` carrier is a broad quadratic Taylor
  mode about r = 24.2 carrying the base's measured jets
  — part of the host's base state, band-wide, with a
  *constant* Hessian (a₂ = −0.00229) nowhere
  concentrated. Never posed as a perturbation.
- **1268**: the joint `_a`/`_m` Taylor-mode amplification
  package scaled the derivative jets of those same broad
  modes (×1/×3/×10/×30, anchors held), the lapse never
  posed alone, never as a free profile, its Hessian
  never concentrated at a deficit site — and its
  question (holding the block's scale up) is not this
  phase's (moving the pressure legs).
- **1274** moved the `_m` anchor; **1264** posed the σ
  sector. Neither touches `_a`.

## 2. Entry controls — ALL PASS

- **EC-STACK**: 3.12.3 / 2.5.5 / 1.18.1 / 1.3.0 /
  1.14.0 — matches the 1252/1253/1267 record.
- **Bump-live check** (machinery, 0 charge, stated in
  the plan): at each placement centre the wrapped host's
  `_a` jets at α = 1e-4 differ from α = 0 by exactly
  (α·h, α·h′, α·h″) = (1e-4, 0, −14.2222…), and the
  `_m`/`_S`/`_sigma` jets are identical — the bump is
  live in the assembly's input and touches nothing else.
- **EC-CANCEL**: α = 0 through the bump machinery
  (bump terms computed and added as exact mp zeros),
  ε = +0.04, β = 1.0, reproduces **1267's banked grid —
  120 rows, every banked field including block and the
  one block_evals row — at diff 0.0, zero mismatches**.

## 3. The pose, as stated before running

1267's spin-cancelled host verbatim (1253's all-carrier
host, wrapped as 1267 wrapped it, read through
`_tcov_mp_rot` at ε = +0.04 via 1267's `read_rot`), plus
a(r) → a_base(r) + α·h(r), h = sech²((r − r_c)/W),
W = 0.00375, in two placements: **inner** (r_c =
24.17525, the innermost cancelled radius — baseline
min_margin −1.3680554064962967, SEC-bound) and **dmax**
(r_c = 24.20775, the D3n-maximum point — baseline
min_margin −0.21520093454393255, DEC-bound). Ladder:
α = ±{1e-8, 1e-7, 1e-6, 1e-5, 1e-4} (Δa″ at the centre
= ∓{0.00142, 0.0142, 0.142, 1.42, 14.2}). Reads per
rung: the 54 cancelled points plus the bump's support
interior (91 points, ±3W at W/15 spacing), θ = π/2,
β = 1.0, dps 50, one assembly evaluation per point,
with the per-point binding leg recorded. Control row
β = 0.1363 at the best rung by the registered rule.

## 4. The reads

**Baseline census** (α = 0, from EC-CANCEL): the 54
cancelled points bind SEC 44 / DEC 10 — the charge's
anatomy, reproduced exactly.

**Inner placement.** The response at the site is real,
linear at small α, and feeble: α = −1e-8 improves the
site margin to −1.2920e-3 (response ≈ +0.054 per unit
a″); α = +1e-8 already worsens it (−1.4414e-3). The
best margin of the whole ladder is at this placement's
α = −1e-7 rung — **−1.0940e-3 at r = 24.17625, a 1.25×
improvement** — and at that same rung the bump's own
site point has gone **non-Type-I** (pair reopened,
D3n −1.71e-8): the only rung with any gain already
costs the site its type. Beyond |α| = 1e-7 every trend
degrades: the site margin worsens monotonically
(−2.01e-3 / −7.27e-3 at α = ∓1e-6; −2.73e-2 / −5.80e-2
at ∓1e-5; −2.81e-1 / −5.64e-1 at ∓1e-4), the site D3n
collapses to ~1e-11, and the Type-I count over the 54
erodes (52 / 49 / 47 at several rungs). The binding leg
at the best point is SEC at 7 of 10 rungs, DEC at 3;
the census migrates inside the family (SEC 44/DEC 10 →
SEC 25/DEC 24 at α = +1e-4) and never leaves it.

**Dmax placement.** The channel is strictly local: the
best cancelled margin (at the innermost point, 8.7 bump
widths away) is unmoved to four significant figures at
every rung (factor 1.000). At its own site the deep
margin (−0.2152) moves at most ~0.7% (best −0.21365 at
α = +1e-6; response ≈ −0.011 per unit a″, against a
cure demand of Δa″ ≈ −19.5, i.e. α ≈ +1.4e-4), degrades
at large |α| (−0.469 at α = −1e-4), and the site point
goes non-Type-I at α = +1e-5 and +1e-4.

**Support interior.** No interior point passes at any
rung. The bump's largest stresses land in its own
support and are margin-negative: the worst interior
Δmargin (against the α = 0 reference at the same
radius) grows with |α| at both placements, reaching
−0.563 (inner, α = +1e-4) and −0.255 (dmax,
α = −1e-4), and exceeds the best cancelled-point gain
at all 20 rungs.

**β = 0.1363 control** (best rung, inner α = −1e-7):
0/54 Type-I, no margins — the cancellation regime is
untouched there, as in 1267/1268.

## 5. What the reads say

The charge's hope for the lapse was structural: alone
among the carriers, its stress enters *linearly*,
through a Hessian whose radial and tangential
eigenvalues differ — a shape-changing term aimed at
the pressure legs that bind. The measurement answers
in three parts. First, the linearity is real but the
coefficient is small: ~+0.054 per unit a″ at the inner
site, ~−0.011 at the dmax site, so a cure needs
Δa″ ≈ +0.026 at the first site and ≈ −19.5 at the
second. Second, **the window closes before either cure
arrives**: the perturbation feeds the flux block as
well as the pressure legs, and the site point loses
Type-I inside the cure window at both sites (at
α = −1e-7 at inner, where the linear trend still reads
−6.1e-4; at α = +1e-5 at dmax, ~140× short of its cure
amplitude). Third, the leg structure does not move:
across all 20 rungs the binding leg at every improved
or best point stays inside SEC/DEC — the Hessian's
eigenvalue split does not cash out as pressure-leg
relief at the cancelled points. What the bump writes
at strength, it writes in its own support, with the
same margin-negative signature the fingerprint theory
records for the gradient channels. The fingerprint's
coverage extends to the linear carrier — with the
mechanism named more precisely than the theory posed
it: not a fixed margin/s ratio, but a small linear
coefficient behind a type-closing window.

## 6. Verdict basis

- **K1p limb 1 (points)**: ≥ 12/54 full passes at some
  rung. Read: 0 at every rung (and 0/91 interior).
  **Not met.**
- **K1p limb 2 (margin + leg)**: best min_margin
  ≥ −1.37e-4 (10×) with the binding leg at the improved
  points no longer SEC/DEC-led. Read: best −1.0940e-3
  (1.25×), SEC-bound. **Not met on either condition.**
- **K2**: margins move < 2× at every rung (best
  movement 1.25×; all other rungs at or worse than
  baseline), **or** move only with worse damage
  elsewhere in the support (also true at all 20 rungs).
  **K2 fires on its first clause.**

## 7. Spend and incidents

| axis | spent | cap |
|---|---|---|
| audits | 0 | 40 |
| screens | 0 | 120,000 |
| refined | 3,036 | 6,000 |

Projected 2,894; the +142 decomposes as +120
(I-1278-1), +24 α = 0 interior references (the inner
placement's sample extends below the grid's innermost
radius — 12 reference points per placement beyond the
projection's midpoint count), +10 inner rung sets (122
distinct points vs 121 projected, same extension),
−12 β control (122 vs the ≤134 bound).

- **I-1278-1**: the first driver launch crashed after
  the EC-CANCEL charge (120 refined) and 1 performed
  read — a variable-shadowing defect (the loaded 1267
  bank dict, named `bank`, shadowed the driver's
  `bank()` function; the completed row was lost with
  the process). Fixed (dict renamed); the relaunch
  re-charged the stage in full and re-read all 120
  rows, per the I-1267-1 pattern. EC-CANCEL then
  passed at diff 0.0. No deciding read came from the
  crashed launch.
- **I-1278-2** (analysis-side, no charges): the first
  summary assembly crashed on None margins — points
  that leave Type-I carry no margin fields, a real
  feature of the data. None-guards added; the assembly
  re-ran on the banked reads unchanged.

## 8. What remains

The registered question is decided at kill-test depth:
a free concentrated lapse profile does not move the
cancelled points' margins, and the fingerprint
theory's coverage extends to the linear carrier. Not
decided, and not charged: lapse profiles of other
widths or placements, multi-bump or sign-changing
lapse profiles, and the lapse composed with other
channels. Any such proposal is a new registration and
must answer this phase's measured obstruction — the
response coefficients and the type-closing windows at
both sites (§5). 1271's screen pass stands untouched,
and the joint metric+matter pose it priced remains
the open direction on that line. BREP and 982's member
remain NOT FTL-legal at every outcome; no member
standing moved.

No ledger append by the coordinator; this memo and
`p1278_verdict.json` are the record.
