# PHASE 1338 — THE DECOUPLED-RETURN BUILDER, THEN THE 1337 KILL-TEST

Registration: results/p1338_registration.md (parent charge,
ledger entry 2615), on 1337's blocking fact (entry 2614).
Plan: results/p1338_plan.json (with plan amendment 1,
recorded before any build ran). Stage 2 executes
phase1337/results/p1337_registration.md verbatim.

## VERDICT

**Stage 1: PASS.** The decoupled builder's reduction
control — the stage's deciding read — passes at diff 0.0,
and the coupling probe shows the return's placement
tracking rho_ret exactly on the robust reads.

**Stage 2: K2** (1337's bars verbatim). The de-synchronised
return cycle fails: every one of the 16 phases fails
Type-I and shell NEC at both spacings. W-21-1 closes as
decided-negative at the registered pose. The anatomy is
structured, not flat — §3.

Spend {21 audits / 76 screens / 0 refined} against caps
{40 / 120,000 / 6,000}. (Stage 1 {1/20/0}; Stage 2
{20/56/0}.)

## §1 STAGE 1 — THE BUILDER RE-POSE

**The link re-posed** (stated in the plan before
building): the g0 WINDOW LINK — the builder's own
683 SS2 re-pose site, where the onset dead zone already
lives. One multiplicative window is added to g0, the
return-separation window W_ret(r; rho_ret): a zero band
in g0 on the interval between rho_ret and r_m, with a
C1 smoothstep ramp of fixed width TW_SEP = 0.125 at
the rho_ret end and a hard edge at r_m (harmless:
g0(r_m) = 0 identically at the tanh centre, and the
chain's own lambda split already jumps g's magnitude
there). Nothing else moves: the tanh centre, the
lambda split at r_m, the F anchor at r_m and the knot
span [knot_lo, r_m + Δ] are the banked chain's,
verbatim (work/p1338_lib.py is p684_lib.py copied with
only the registered edits; the diff is in the phase
record).

Why this link, from the chain's algebra (686 §5.3;
1337 legs (1)–(3)): F is the cumulative integral of
g r², and sign(g) = sign(r_m − r) under every
nonnegative multiplier of g0, so F's maximum is pinned
to r_m by the tanh/lambda/F links jointly. A zero band
is the one link that separates the return from the
sign-balance radius without moving the sign change:
F saturates across the band (the L-20-4 saturation
mechanism, made an actuated coordinate rather than an
emergent property of a polish). The plan stated the
resulting asymmetry in advance: saturation can move
the |S′| peak off r_m only on the rho_ret < r_m side;
on the plus side the peak plateau extends but
|S′| = kF/r² still peaks at its left edge, r_m.

**Plan amendment 1** (in the plan file, timestamped by
construction order — no build, read or charge preceded
it): the first draft set the ramp width to
|rho_ret − r_m|/4 (the dead zone's convention), which
makes the placement law's slope 0.75 and contradicts
the plan's own slope-1 probe expectation. Amended to
the fixed TW_SEP = 0.125, under which sat_radius =
rho_ret + TW_SEP and decay_onset = rho_ret − TW_SEP
exactly, and the window degrades smoothly to absent
as rho_ret → r_m through the cycle's crossings.

**Reduction control (deciding read): PASS at diff 0.0.**
The variant at rho_ret = r_m (window structurally
absent, flag False — the dead zone's own precedent)
reproduces 684's EC-S3 failure record leaf-by-leaf,
n_diffs = 0, both spacings (results/
p1338_reduction.json). The decoupling is a strict
generalisation of the banked builder, not a new host.

**Coupling probe** (results/p1338_probe.json; 1337's
form, extended with sat_radius / decay_onset as the
robust placement reads):

- Control leg: on the BANKED builder, sat_radius,
  decay_onset and argmax F move by exactly 0.0 under
  q (±0.01), r_on, a_0, c_0 (±0.05) perturbations, and
  by exactly the perturbation under r_m ±0.05 (the
  contrast leg) — 1337's pinning, re-verified for the
  two new reads.
- Minus side: sat_radius = rho_ret + 0.125 − 0.00013
  at d = −2 and d = −0.5 (predicted rho_ret + TW_SEP);
  slope 1.0000. argmax |S′| separates: distance to r_m
  1.940 at d = −2, 0.707 at d = −0.5.
- Plus side: decay_onset = rho_ret − 0.125 + 0.00087
  (d = +0.5) / +0.00062 (d = +2); slope 0.9998.
  argmax F (first) and argmax |S′| stay at r_m
  (distance 0.025, the banked value) — the plan's
  stated asymmetry, confirmed.
- Chain health at every variant build: lambda > 0
  (0.01062 / 0.01499 minus side; 0.01659 / 0.01685
  plus side; banked 0.01656 — falling/rising as the
  plan predicted from which lobe's mass the band
  removes); F ≥ 0 (spline-read min ≥ −4.6e-9
  absolute, inside the stated tolerance); S exactly
  monotone (max positive diff 0.0).
- One banked imperfection, stated plainly: np.argmax
  F (first occurrence) is ulp-sensitive through the
  S-spline read — at d = −0.5 it reads r_m while
  sat_radius reads rho_ret + TW_SEP exactly. The
  probe's gated reads are the robust pair
  (sat_radius / decay_onset), per the plan; the
  first-argmax rows are banked as measured.

## §2 STAGE 2 — ENTRY CONTROLS

- **EC-A** = the Stage-1 reduction: PASS, diff 0.0.
- **EC-B** (TD static identity): PASS at diff 0.0 —
  max rel diff 0.0, zero bool diffs, against the
  registered bar of clause-pattern identity plus
  leaves ≤ 1e-12 rel (617 C-617-3 form). The TD
  auditor at zero actuation velocity reproduces
  EC-A's legality block bit-exactly.
- **EC-C** (TD teeth): PASS at diff 0.0 —
  Δ = −0.00023704744308948266, the banked 617 C-617-3
  value, reproduced exactly through the verbatim
  code path (BR-1b, T_p = 16, subset + frozen worst
  point).
- **EC-D** (attribution statics, now buildable):
  BOTH FAIL. At rho_ret = r_m − 2: Type-I 0.8692,
  shell NEC −4.104e-05. At rho_ret = r_m + 2:
  Type-I 0.8154, shell NEC −6.474e-05. Static
  displacement alone cures in neither direction —
  so the cycle's failure (§3) is not an attribution
  artefact, and had the cycle passed, the
  K1p-attribution question was live.

## §3 STAGE 2 — THE CYCLE: K2, WITH THE ANATOMY

Pose as registered: rho_ret(τ) = r_m + 2·sin(2πτ),
T_p = 160, β = 0.1363, frozen z; TD twin paths
(wa_t + audit4_t), ht = T_p/200, both spacings; the
EC-S3 legality block assembled in p417_lib /
p664_common's exact form. All 16 phases fail the
Type-I clause and the shell-NEC clause at both
spacings (results/p1338_phase_00.json …
p1338_phase_15.json; summary in
results/p1338_stage2_summary.json). The stationary
baseline band count (same read form, h = 0.0375) is
213.

By phase class (1337's K2 anatomy):

- **Crossings (τ = 0, 1/2)** — the instants where the
  radii coincide at maximal placement velocity: the
  failed steady pose's values. Type-I 0.8145 / 0.8154,
  shell NEC −6.344e-05 / −6.343e-05, band 214 / 213.
  The ∂_t content the auditor prices at T_p = 160
  does not rescue the coincidence instants; τ = 0's
  small deviation from the static record (0.8145 vs
  0.8154) is the teeth's genuine read, and it changes
  nothing in kind.
- **Turning point τ = 1/4 (rho_ret = r_m + 2)** —
  failed-pose values: Type-I 0.8154, shell NEC
  −6.474e-05, band 213, |S′|-peak distance 0.025.
  The plus-side displacement does not separate the
  slope peak at all (§1's asymmetry, at audit grade):
  the cycle spends this quarter at the hazard it was
  built to evade.
- **Turning point τ = 3/4 (rho_ret = r_m − 2)** — the
  cycle's best instant, failing both K2 clauses:
  Type-I 0.8692 (bar 1.0), shell NEC −4.104e-05
  (bar > 0), band 144 (baseline 213), |S′|-peak
  distance 1.940.
- **Other phases** — the plus half (τ ∈ (0, 1/2)) is
  flat at the failed pose's values (Type-I
  0.814–0.816, band 212–214, distance 0.025
  throughout). The minus half improves monotonically
  with separation: as rho_ret goes 16.03 → 14.80,
  Type-I rises 0.820 → 0.869, shell NEC improves
  −5.40e-05 → −4.10e-05, band falls 205 → 144,
  distance grows 0.707 → 1.940.

Consistency witness: the TD reads at the
zero-velocity turning points reproduce the EC-D
static blocks (d = −2 identical to all printed
digits; d = +2 to ~5e-19 in shell NEC) — the two
instruments agree where they must.

## §4 CONSEQUENCE

K2 closes W-21-1 as decided-negative at the
registered pose, per 1336 §5 and the 1337
registration: the item does not carry, and no
successor is charged by this phase. The record the
kill-test leaves is sharper than a flat failure:

1. The decoupling mechanism is real. Separating the
   slope peak from the sign-balance radius shrinks
   the hazard monotonically (band −32%, shell NEC
   35% toward zero at separation 2, minus side) —
   the hazard IS the coincidence, as Intake 20
   named it, and it is partially priced by
   separation.
2. It cannot close at this pose, for three measured
   reasons: the plus side is unreachable in this
   chain form (the |S′| peak is pinned to r_m by
   the 1/r² tilt on a saturated F — a property of
   the chain, now measured at audit grade, not only
   argued); the crossings inherit the failed pose
   and T_p = 160 ∂_t terms do not rescue them; and
   ±2 of separation on the reachable side leaves
   Type-I at 0.869 and shell NEC at −4.1e-05.
3. Static displacement (EC-D) fails in both
   directions, so none of this is an attribution
   artefact; the gradient in (1) is stated as a
   diagnostic consequence for L-20-4's registered
   question (decoupling first among the shape
   attacks), not as a verdict on it — L-20-4's own
   deciding read (a re-posed-source campaign at
   Δ = 3.5 under its firing conditions) is a
   different, larger pose and is untouched by this
   phase, as are L-20-3, 617/625/674 Arm B and 684's
   F3.

## SOURCES

- results/p1338_registration.md; results/
  p1338_plan.json (incl. plan amendment 1);
  phase1337/results/p1337_registration.md,
  p1337_memo.md, p1337_verdict.json (the blocking
  fact); phase1336/results/p1336_memo.md §5 (the
  design); NEW_PHYSICS_LEDGER.md entry 1696
  (W-21-1 as posed).
- phase684/work/p684_lib.py (banked builder);
  phase684/results/p684_verdict.json
  (best_round_vec), p684_ecs3_failure.json (EC-A's
  comparison target).
- phase686/results/p686_ftl_successor_scoping.md
  §5.2, §5.3 (return = F's decay; F extremised at
  r_m by the chain's form; the saturation sharpening
  of L-20-4).
- Instruments: phase664/work/p664_common.py
  (set_read, legality_block), phase664/work/
  p417_lib.py (pts_1020_control, summarise, legality,
  second_path_signs); phase617/work/p617_wa_t.py,
  p617_audit4_t.py (the TD twin paths),
  p617_controls.py (C-617-3, EC-B/EC-C forms),
  phase616/results/p616_frozen.json (EC-C's frozen
  worst point).
- This phase: work/p1338_lib.py, work/
  p1338_stage1.py, work/p1338_stage2.py; results/
  p1338_reduction.json, p1338_probe.json,
  p1338_entry_controls.json, p1338_ecb.json,
  p1338_ecc.json, p1338_ecd.json,
  p1338_phase_00–15.json,
  p1338_stage2_summary.json, p1338_spend.jsonl.

DESK: NO DATA CONTACT
