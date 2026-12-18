# PHASE 1003 — THE TIME-DEPENDENT AUDITOR + THE TRAVELLING-WAVE WALL

**Verdict: A2 — THE AUDITOR IS VALIDATED AND THE WAVE WALL IS BOUNDED AT
SCOPING DEPTH.** Charged at ledger entry 2061 (Intake 55); the auditor is
955's priced build item (entry 2007, memo §5). Registration filed before
any deciding read: `phase1003/work/p1003_registration.md`. Auditor banked:
`phase1003/work/p1003_lib.py` (drivers `p1003_stage1.py`,
`p1003_stage2.py`). Results: `p1003_stage1.json`, `p1003_stage2.json`,
spend `p1003_spend.jsonl`. NO ledger append (per charge).

**Statement discipline.** Every stage-2 read below is TIME-DEPENDENT-
AUDITOR FORM. Nothing here is a member, a pose defence, or a standing;
nothing is merged with any steady-state standing. The stage-2 base is
943's terminal member (σ ≡ 0 — the frame-sound regime); the doorway
address is r = 4.2906185899, zone Z = [4.2, 4.9].

**Incidents (on the face).** (1) The first canonical stage-1 run was cut
by a runtime restart after control V-a; the spend mirrors stop at
`stage1_after_Va`. (2) The second full run completed all controls but
V-a′′ FAILED on a control-design defect: it compared energy-condition
margins at an event that BOTH independent routes classify non-Type-I
(margins NaN on both sides); the machinery was in agreement throughout
(Type-I false on both routes). The control was repaired to compare the
Einstein tensors directly and re-run; it then passed at 2.0e-15. The
run was killed and stage 1 re-run in full. (3) Consequence of (1)–(2):
the spend file carries the stage-1 controls charged up to three times
(once per attempt). Final spend: **audits 48 / 150, screens 2,391 /
150,000, refined 7 / 15,000** — far inside caps under any accounting.

## 1. The auditor (stage 1)

Input: a profile surface {(a, m, S, σ)(t, r)} with six jets per profile
(F, F_r, F_rr, F_t, F_tt, F_tr). The derivative-tensor builder completes
(g, dg, d2) with all time components; the Einstein core `einstein_td` is
the banked steady algebra with the dginv/dΓ sums completed over e = 0..3
(the steady core's silent stationarity assumption removed). Margins and
Type-I via the banked wa route on the lab-frame SET; TD-D3 via the true
adapted frame (p944 construction, radial direction supplied per point —
the 998-sound route); Type-I cross-checked by the frame-free
mixed-tensor spectrum. The translating pose g(t, x) = g₀(x − βt ê_x) is
read through the comoving reduction (stationary in (u, ξ); lab SET by
the registered pullback).

## 2. Validation — all six controls pass

| control | result | bar |
|---|---|---|
| V-c static reduction vs the steady core, identical tensors | max rel ΔG = **0.0 exactly**; frames agree 1.1e-16 | 1e-9 / 1e-12 |
| V-b1 FLRW (dust, radiation, de Sitter) through the TD core | max rel err **1.39e-17**; Type-I exact | 1e-10 |
| V-b2 manufactured TD surface vs 30-digit sympy Cartesian Einstein | max rel dev **7.56e-16** | 1e-8 |
| V-a constant path: 982's member, β ∈ {0, 1}, 4 radii × 26 dirs × 2 instants | Type-I agreement **exact**; worst tolerance ratio 4.1e-8; thin-SEC spot 3.4117836201304046e-14 vs banked mp 3.411783620131172e-14 (rel dev 2.2e-13) | registered |
| V-a′ translating pose of 982's member (measurement) | see §3 | — |
| V-a′′ comoving machinery vs sympy lab-frame, manufactured translating profile, β = 0.7 | max rel ΔG **2.0e-15**; Type-I agreement (both non-Type-I) | 1e-8 |

Entry controls for stage 2 also pass: EC-S2 (A = 0 wave surfaces
reproduce 943's steady reads; worst tolerance ratio 1.4e-12, Type-I
agreement exact) and EC-S2b (TD A = 0 min-D3 at the doorway =
−4.535649248579507e-05, identical to the p944 spline route's f64 value,
26/26 negative, matching the banked mp −4.535649e-05).

## 3. The translating pose is a different spacetime (V-a′ measurement)

982's member posed as a rigidly translating profile does NOT reproduce
its steady-boost reads — with the comoving machinery convicted clean by
V-a′′ (2.0e-15), this is a measurement, not an instrument artefact:
at the doorway radius, margin deviations vs the steady reads reach
1.20–1.85 (β = 0.5) and 1.48–2.31 (β = 1.0) — order-unity ∂_t
corrections; at R_NUC (r = 24.2156185899) the translating pose is
Type-I at **0/26** directions (β = 0.5) and **21/26** (β = 1.0) where
the steady read is 26/26. The β = 0 internal control reproduces V-a
exactly. Registered consequence: the steady programme's β is a shift
parameter of a stationary metric, not a translation; no steady standing
transfers to a translating pose, and none is claimed.

## 4. Stage 2 — the travelling-wave wall at the doorway (scoping)

Families (registration §5): **W1** S-wave (A ∈ {0.02, 0.10},
λ ∈ {0.7, 0.35}, v_w ∈ {0.5, 1, 2}); **W1a** a-wave (A_a ∈ {0.005,
0.02}, same λ/v_w); **W2** wall slosh (A_d ∈ {0.01, 0.04},
ω ∈ {0.5, 2, 8}). Reads: 32 instants/period × 5 radii × registered
directions = 1,600 reads per (point, β), TD form and quasi-static (QS,
t-jets zeroed) form side by side; all-pass points re-read at 128
instants. Base scales on the window: S ∈ [0.874, 1.000] (the doorway
transition is carried by S), a nearly constant (−0.63044 ± 3e-6),
m ≤ 2.3e-4.

**Q2 — all-instants legality at β = 1: NO parameter point passes.**
Every one of the 30 (family, parameter) points at β = 1 is decided-bad
at ≥ 234 of its 1,600 reads. Per family:

- **W1 (S-wave), β = 1: killed quasi-statically, everywhere.** All 12
  points are bad at 1600/1600 reads in BOTH forms (the doorway zone of
  the base member is decided-bad at β = 1 before any wave is added;
  status flips TD-vs-QS = 0 at every point). The wave never rescues an
  instant; its worst TD-D3 deepens with amplitude (−5.3e-05 at A = 0.02
  to −1.35e-04 at A = 0.10, λ = 0.35; base −4.54e-05). At β = 0 the
  family is the registered null (the metric is S-independent at β = 0):
  TD ≡ base exactly (max dev 0.0), all points pass.
- **W1a (a-wave): killed quasi-statically at both β.** At β = 0 every
  point is bad at 1600/1600 reads with min margins −1.3e-02 (A_a =
  0.005, λ = 0.7) to −1.4e-01 (A_a = 0.02, λ = 0.35) — the wave's own
  radial curvature (the base a is flat to 3e-6 across the window; the
  wave adds a_rr ~ A_a k²) poisons the instantaneous profile. TD ≡ QS
  to ≤ 1.6e-7 everywhere (see the invisibility note under Q1). At β = 1
  all points are bad at 1600/1600 in both forms.
- **W2 (slosh), β = 1: killed by inherited debt plus TD additions.**
  Bad counts 234–1,566 of 1,600. At low ω the TD and QS bad counts are
  equal (234 at A_d = 0.04, ω = 0.5 — the larger slosh parks the wall
  off its worst position for most of the period, but 15 of 32 instants
  still carry bad reads, clustered at the phases that bring the
  doorway interior onto the read radii); at ω = 8 the TD form adds
  481–1,332 kills on QS-legal reads. Worst TD-D3 values reach ~−1e13:
  the slosh sweeps the base profile's sharp spline features across the
  read radii, where the criterion reads are enormous — recorded as the
  anatomy's scale, not a separate effect.

**Q1 — do the steady bounds apply as stated to a wave wall? NO — in
the strict direction, and never in the rescuing direction (at β = 1).**

- *TD kills what QS certifies:* W2 at β = 0, ω = 8, A_d = 0.01: QS bad
  0/1600, TD bad 1400/1600 (status flips 1,400). The surviving instants
  are exactly the zero-acceleration phases (0, 16, and neighbours of
  32); the worst kill is at the max-|δ̈| phase (instant 8), r =
  4.6906185899, dir 13: TD min margin −1.24e-05 where QS reads
  +5.08e-07 at the same instant and address. At A_d = 0.04, ω = 8,
  β = 0: flips 1,600/1,600 — QS legal at every instant, TD illegal at
  every instant. At β = 1, ω = 8: flips 481 (A_d = 0.01) and 1,332
  (A_d = 0.04).
- *TD materially moves margins without flipping status:* W1 λ = 0.7 at
  β = 1: max |Δmin-margin| grows with wave speed (0.0028, 0.0058,
  0.0117 for v_w = 0.5, 1, 2 at A = 0.02 — the ∂_t terms scale with ω,
  as they must) against a QS margin scale ~100× smaller than the
  deviation; the steady read does not describe the wave's stress
  quantitatively even where its verdict happens to agree.
- *No rescue at β = 1:* across the whole grid, TD bad ≥ QS bad at
  every β = 1 point; not one QS-bad read is TD-legal. In these
  families the time-derivative terms only ever add stress debt at
  β = 1.
- *Two exact invisibilities (the steady form is EXACT, not
  approximate):* W1 at β = 0 (the shift drops out of the metric) and
  W1a at β = 0, where TD ≡ QS to ~1e-17 — the spherical-ansatz
  property that with a static mass function the Einstein tensor is
  independent of a_t, a_tt, a_tr. A lapse wave at rest is invisible to
  the SET; it can neither help nor hurt. The auditor confirms both
  numerically, which is itself a validation datum.

**Rest-frame side record (not the scoping target).** Three gentle
slosh points pass at ALL instants at β = 0, confirmed at 128 instants
(0 bad / 6,400 reads each): (A_d = 0.01, ω = 0.5), min margin
+4.93e-07; (A_d = 0.01, ω = 2), +2.06e-07; (A_d = 0.04, ω = 0.5),
+4.05e-07. At (0.01, ω = 2) the TD correction is material even in
passing: the true min margin is 2.06e-07 where the quasi-static read
claims 5.08e-07 — the steady bound overstates the margin ~2.5×. A
slowly sloshing wall keeps its rest legality; nothing about β = 1
follows.

## 5. What this closes and what it does not

The instrument 955 priced now exists and is validated on six
independent controls, two of them against 30-digit sympy references.
The travelling-wave class, in the registered families on the programme's
doorway anatomy, is **bounded at scoping depth**: the wave does not
open an instant or a parameter point at β = 1 that the steady bounds
miss in the wall's favour — the misses run the other way (the steady
form is blind to acceleration debt it would need to see). This is a
scoping bound on the registered families (one base member, one window
family, the registered grids), not a class theorem: unregistered
bases (a host whose doorway is not already β = 1-debt — e.g. a
near-trapping host), waves posed on other addresses, and
amplitude/frequency regimes off the grid are outside it, each a priced
successor if wanted. The natural successor, if the parent charges one:
the same families posed on a doorway that is QS-legal at β = 1 — the
one configuration in which a TD rescue could in principle appear,
since here the QS debt alone already decided every β = 1 point before
the wave could matter.
