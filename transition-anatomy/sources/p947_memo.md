# Phase 947 — THE CLOSURE SCOPING AT SPEED

**Verdict: S1 — AN ATTACK IS POSABLE (priced).**

Base object: 928's banked bar candidate
(`phase928/results/p928_coef_b0.75_stage1_best.npz`,
dev_max 2.9993029769880072e-05 at β = 0.75, closure-inadmissible).
All deciding reads float64 exact. Entry control (E-947-1): the bar
audit re-run through 928's own call path reproduces the banked
record under cmp_deciding at diff 0.0 (`p947_entry.json`,
diffs_zero True). Grid replication control (E-947-3d): the
replicated grid worsts equal the banked grid record at diff 0.0
on all five faces (`p947_grid.json`).

DESK: NO DATA CONTACT.

## 1. THE ANATOMY — where the closure fails

**At t = 0 the failure is broad, shallow-rooted, and carried by
one summand.** 3,220 of 6,642 SET points fail at least one face;
every one of the 41 radii has failing points; the failure
concentrates in the outer band r ∈ [15.5, 19.9] (the edge shell's
span), where at several radii 60–90 % of points are SEC-negative.
Type-I fraction 0.7333634447455586 (1,771 non-Type-I points).
Face order at the worst addresses: SEC −4.6552547000777396e-04
(idx 5435, r = 18.170731707317074, non-Type-I, im/scale 0.679),
WEC −3.4287601505114565e-04 (same point), NEC = DEC
−7.19722091614514e-05 (idx 147, r = 10.121951219512194, Type-I).
ρ_min is positive everywhere (+2.1165866361052394e-04): the
failure is never a negative-density failure.

**The grid is the same failure field, rigidly carried.** All 257
instants fail (worst SEC per instant ∈ [−4.8556e-04, −4.5310e-04]);
the worst instant (t = 1.8385533219566028, j = 75) is only ~4 %
deeper than t = 0, and across the whole cycle the SEC argmin is
one of exactly two addresses — idx 4276 (r = 16.46341463414634,
148 instants) and idx 5435 (109 instants). The host's time
evolution moves the tensor at the binding point by 1.30e-05 in
norm; it modulates the failure, it does not create it.

**Decomposition at the binding points** (`p947_t0_anatomy.json`):
at every binding point the host-plus-shells partial sum is
comfortably clean (SEC +2.03e-04 … +2.67e-04, Type-I), and the
**carrier summand alone is deeply non-Type-I** (SEC ≈ −2e-03,
im/scale 0.19–0.74; at idx 5435/4276 its Eulerian ρ is negative).
The total inherits the carrier's character, partially cancelled
by base+shells. The closure failure is born in the fitted
carrier's SET, not in the host, the shells, or the boost.

**The saturation is measured, and it is the objective's
blindness.** At every binding point the total tensor is
BIT-IDENTICAL between 928's pass-6 coefficients and the bar
coefficients (max |ΔTc| = 0.0); over the whole 3,220-point
failing set only 187 points changed at all while dev_max fell
1.07e-04 → 3.0e-05. The minimax's late passes never touched the
binding neighbourhoods — their deviation was already below the
active maximum — so the closure deficit froze exactly
(set_sec_min bit-frozen from pass 6) while the deviation
objective kept improving elsewhere. 928 Stage 2's joint fit,
guard-stopped after 2 accepted steps, is the same story from
the other side.

**The demand has a floor, and it is not the wall.** At idx 5435
and 4276 the demand itself (TG_REQ = TG_CORR at those addresses;
the correction is zero there) is weakly non-Type-I in the
eigenvalue form: im/scale 0.0061 / 0.0046, sampled SEC
−2.65e-06 / −2.53e-06 at rest, with the invariant content
constant across β bindings {0, 0.25, 0.5, 0.625, 0.75, 0.875}
(the sampled margins wobble inside the C-10 frame band; at the
Type-I point idx 147 the demand's margins are exactly
β-invariant, +1.0375e-05). No candidate can beat a ~2.6e-06
deficit at those two addresses in the audit's margin form. The
candidate fails 175× deeper; the floor is a companion item for
the attack (§3, Form B), not the explanation of the wall.

**Absorption.** At idx 147 (demand clean, margin +1.04e-05) the
fit's residual (‖E‖ = 2.9375e-05) is absorbed only to s* ≈ 0.10
(SEC) / 0.15 (NEC, WEC, DEC) of the way from the demand: the
margin response to the residual is amplified ~2.8× (swing
8.2e-05). At 5435/4276 the demand starts below zero and the
residual deepens it to −4.66e-04 / −4.47e-04.

**The carry contrast — the anatomy's sharpest read.** The rigid
carry of 916's realised field at the same three points has
residuals ‖E‖ = 3.43e-04 / 9.70e-05 / 2.85e-04 (3–11× the fit's)
and CLOSES there with margins +1.0022e-04 / +4.3512e-05 /
+8.3564e-05 (Type-I, eigenvalue-invariant). Frobenius proximity
to TG_CORR is anti-correlated with closure at these addresses:
TG_CORR sits within ~1e-05 of the Type-I boundary (and past it
at two addresses), while the physical field sits at healthy
margin distance and far in norm. The closure failure has **no
onset on the carry** (closure never binds at any rung
0.5–0.875; the delta face binds first, onset ∈ (0.5, 0.625]).
It is born in the in-frame refit — and, per §2, the fitted
object is closure-inadmissible at every speed including rest:
there is no closure onset β for the fitted tensor at the
binding addresses; the onset is 0.

## 2. THE ANALOGUE TEST — NOT SHARED (all three clauses fail)

Decision rule E-947-5, posed in advance. At the three binding
points, for the candidate's total tensor de-boosted by
Λ(−0.75):

(i) **Rest-frame cleanliness FAILS.** The de-boosted tensors are
already failing: idx 5435/4276 non-Type-I (im/scale 0.679/0.591,
sampled SEC −2.1514e-03 / −2.1118e-03); idx 147 Type-I but SEC
−1.3888e-04 — all far beyond roundoff.

(ii) **The (ρ, 0, p_t, p_t) form FAILS.** Rest adapted
components: p_r = −8.6875e-05 / −2.6132e-04 / −7.9111e-05
against ρ = +4.4498e-05 / +3.2349e-04 / +5.4766e-05 — p_r is
order-ρ and NEGATIVE (944's interiors: p_r ≤ 1e-14); the
tangential pressures are negative; and the rest tensors carry
an intrinsic flux of order ρ (flux_r = −8.17e-05 at idx 5435,
where ρ = 4.45e-05; 944's rest flux is zero by construction —
its flux is boost-generated).

(iii) **The crossing form FAILS.** Pure-boost scans of the
de-boosted tensors: onset β* = 0.0 at all three points (born
failing); at the two non-Type-I points the sampled SEC margin
IMPROVES monotonically with β (−2.2e-03 → +1.1e-04 at β = 0.99)
— the boost partially undoes the complexification, the opposite
of 944's race; the capacity ρ + p_u is NEGATIVE at idx
5435/4276 (−4.6627e-05 / −3.1396e-05), so β*_pred is not a
positive number there.

**The differing element, named:** 944's transition interiors
fail because a boost-generated flux races a tiny positive
capacity inside a clean, radially pressureless, flux-free rest
tensor. 947's binding tensors fail in their own rest frame,
before any boost, because the fitted carrier's SET carries
negative pressures and an intrinsic flux — the tensor the
in-frame fit produced at these addresses is not the SET of
anything physical; it is a Frobenius compromise between a
near-degenerate target and the carrier family's reachable set.
The shared surface resemblance (a complex eigenvalue pair at
speed) is where the similarity ends. Nuance for the record: the
DEMAND's rest tensor at 5435/4276 is nearly 944-shaped (small
p_r, small flux) but with negative p_t2 — its weak intrinsic
pair is a construction-form artefact of the channel-form
correction, not a boost race either.

## 3. THE ATTACK — posed and priced (S1)

**Form A (primary): a margin-first refit.** Seed: the bar
candidate's coefficients. Objective: maximise the audit's own
deciding functional — the minimum joint margin over the 6,642
t = 0 points (eigenvalue form, sampled form where flagged) —
with dev_max ≤ 3.0e-04 (928's delta cap) as a HARD constraint,
the grid leg checked at acceptance. Machinery: 912's joint_fit
(the augmented GN on the margin faces) re-posed — in 928 it was
guard-stopped after 2 steps by guards written around a
deviation-first seed; here the margin faces are the primary
residual from the first step. Grounds: (a) the binding
neighbourhoods' coefficients have been frozen since pass 6 —
the margin objective has untouched freedom exactly where it
binds; (b) existence inside the span is already proven at these
addresses by the carry (a closing tensor at β = 0.75 with
margins +4e-05…+1e-04 at the binding points, at delta
6.1e-04); the open question is only the JOINT reachability of
closure with delta ≤ 3.0e-04 — a fit question, not a structural
one. Honest limit, on the face: the carry's existence point
sits at twice the delta cap; joint reachability is posed, not
proven.

**Form B (companion, named by the anatomy): the demand floor.**
At idx 5435/4276 (and however many further addresses a census
finds) TG_CORR itself fails the audit's margin form by
~2.6e-06, so full closes_t0 = True may be unreachable by ANY
candidate until those addresses are repaired on the demand side
(re-posing TG_CORR's construction in the eigenvalue form at
flagged addresses — a parent decision, not priced here) or the
attack's bar is scoped to the demand floor. The attack's
Stage 0 takes the census (TG_CORR's eigenvalue-form margins
over the full set — one full-set read).

**Price (928's spend units):** Stage 0 scoping ≈ 2 audits /
7,000 screens; the refit ≈ 30 audits / 60,000 screens / 500
refined, fence 72 h. Success bar, stated in advance: one
inframe_fit_audit at β = 0.75 reading closes_t0 True (up to the
Form-B floor), grid closes True, dev_max ≤ 3.0e-04. Deciding
read for the structural question if Form A fails: a bit-exact
margin stall of the 928 saturation signature under the
margin-first objective would be the evidence that the wall is
structural at this pose; nothing read in 947 is that evidence.

## Spend and incidents

Spend (registration units, E-947-2): audits 4 / 40 (entry
control, the pass-6 standalone build, the 916 standalone build,
the grid replication); screens 7,390 / 10,000 (standalone reads
outside audits); refined 0 / 1,000. (The grid script's internal
counter logged per-point reads inside the replication; per
E-947-2 the replication is one audit unit.)

I-947-1: a VM restart killed the first combined Stage 0+1 run
before any banking; the work was split into per-stage scripts
and every bank verified after. I-947-2: three script defects
fixed before any deciding read depended on them — the analogue
scan's β = 1.0 endpoint (γ singular; scan capped at 0.99), the
banked grid key path, and the grid host construction (replaced
by an exact copy of grid_863's loop, validated by its diff-0.0
control).

Files: `p947_entry.json`, `p947_t0_anatomy.json`,
`p947_onset.json`, `p947_analogue.json`, `p947_grid.json`,
`p947_verdict.json`; library `phase947/work/p947_lib.py`;
registration `phase947/work/p947_registration.md`
(E-947-1..6). NO ledger append.
