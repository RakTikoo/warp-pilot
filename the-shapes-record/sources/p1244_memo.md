# Phase 1244 — The Flux-Coupled Write, Stage-0 Kill-Test

**VERDICT: K1p POSITIVE.** The displaced-centre write —
one HDN group placed half a width off the worst
left-edge radius, at amplitude |k| = 16 — improves the
radius's worst D3n by **10.09×–13.82×** at β = 1.045
(best **−729.73**, DISP− k=−16, vs banked −10086.92),
with the window guard **clean** on that builder. It
does so through the *other* door 1237's reopening
condition named: it leaves the flux M02 essentially
untouched (≤ 0.3%) and instead swings the diagonal gap
**|M00 − M22| from 1.62 to ≈ 79** (of the ~100 that
disc ≥ 0 would need at fixed M02). The symmetric
dipole form, by contrast, is blind — its two writes'
diagonal contributions cancel at the radius by
construction (|ΔM02| ≤ 2.1% even at |k| = 64). The
radius is improved ≥ 10×, **not cured**: the worst
direction remains non-Type-I under every tested form.
A campaign at the four left-edge radii may be
registered. Spend **{7 audits / 11,398 screens / 1,638
refined}** against caps **{40 / 120,000 / 6,000}** —
inside on every axis; no guard stopped or was
softened; no pickle anywhere. The ledger was not
touched by this phase.

---

## 1. Entry controls — all pass

- **Spend-file ownership — PASS.** Before the first
  charge, `p1244_spend.jsonl` was verified as this
  phase's own file (path and caps), fresh.
- **EC-STACK — PASS.** The mp route import-tested:
  sound Tcov of 987, the true adapted frame of 993/998
  (`_frame_mp_true`), spectrum `spectrum_mp`,
  discriminant `cubic_disc_mp` on `block_of_mp`; the
  point read transcribed verbatim from
  `p1237_lib.point_mp_full`.
- **EC-EDGE redux — PASS at diff 0.0.** The worst
  radius re-read on BREP (26 dirs, β {1.045, 0.97})
  reproduces 1237's banked anatomy **exactly** — 0
  diffs on every field (D3n, typeI, block, That) at
  both betas. Worst D3n **−10086.924453416821** at
  β = 1.045 (dir 19; M02 = 50.223399753122,
  M00 − M22 = 1.62133334978558); worst
  **−8691.621563125855** at β = 0.97
  (M02 = 46.6196790543952). Charge: 52 refined.

## 2. The mechanism — named before the reads

Banked in `p1244_mechanism_plan.json` before any test
read, with the charge table. The unit is 1186's banked
4-profile narrow group (width 0.0002, jets × k) — the
same unit 1237 tested centred; only placement and sign
structure are new. In the lineage write form
v = P(x)·B(x/w), B is even on |x| < w, so a write's
slope term P·B1/w vanishes at its own centre and is
large at |x| ≈ w/2 (1/w = 5000): the odd-jet channel
1237 never tested. Three forms, offsets δ = w/2 =
0.0001:

- **DIP**: groups at W∓δ with jet signs +k/−k (a
  dipole: even jet parts cancel at W, odd parts
  reinforce). Ladder k ∈ {4, 1, 16, −4, −1, −16,
  64, −64}.
- **DISP+ / DISP−**: one group centred at W ± δ.
  Ladder k ∈ {4, 1, 16, −4, −1, −16} each.

Deciding reads per attempt (26 dirs, mp, β = 1.045):
worst-dir D3n; M02, M00 − M22 at the worst dir and at
dir 19. Material attempts (plan rule) got the β = 0.97
persistence control; the guard builder and every K1p
attempt got support-interior probes at
W ± {0.00005, 0.0001, 0.00015}.

## 3. Results — the coupling is the diagonal gap

**DIP is blind.** Across the full ladder the dipole
moves M02 by at most 2.09% (k=−64: 49.1745; k=+64:
51.2723, the wrong way) and worst D3n stays within
+2.9%/−4.7% of banked (−9796.63 … −10563.30). The
anatomy is exact: whatever the displaced write does to
the diagonal entries at W (§below), the dipole's two
writes do it with opposite signs at symmetric offsets,
and the contributions cancel at W. The form designed
for the flux channel does not reach the channel that
couples — because the channel that couples is not the
flux.

**DISP couples — through M00 − M22.** A single group
displaced by half a width leaves M02 at the worst dir
at 50.09–50.35 for every k (≤ 0.3% movement — the flux
itself is as jet-blind off-centre as on), but its
slope/curvature terms at W land on the block's
diagonal entries differentially: the gap M00 − M22
responds monotonically in |k| (k=±1: ∓3.2/±6.5;
k=±4: ∓17.7/±21.0; k=±16: ∓75.8–75.9/±79.0–79.1; sign
set by displacement sign × amplitude sign), the block
scale s rises 50.22 → 93.2–94.0, and the worst
discriminant follows the gap. At |k| = 16:

| attempt | worst D3n (1.045) | × | gap | n_neg | worst D3n (0.97) | × |
|---|---|---|---|---|---|---|
| DISP− k=−16 | **−729.73** | 13.82 | +79.14 | 16 | −391.36 | 22.21 |
| DISP+ k=−16 | −776.80 | 12.99 | +79.01 | 16 | −423.36 | 20.53 |
| DISP+ k=+16 | −981.38 | 10.28 | −75.76 | 17 | −546.70 | 15.90 |
| DISP− k=+16 | −999.78 | 10.09 | −75.89 | 17 | −556.64 | 15.61 |

All four clear the ≥ 10× D3n bar at β = 1.045, and
the effect **persists at β = 0.97** (15.6×–22.2×;
gap ±76–79 there too; n_neg 26 → 14–16). At the
radius, 9–10 of 26 directions are cured outright.
This is the second route 1237's reopening condition
named — "raise |M00 − M22| from 1.62 to ~100" —
exercised to 79% of its target by a form 1237 did not
test. The M02 limb of K1p (≥ 10% fall) is met by no
form: the flux pair itself remains out of the bump
family's reach, on-centre and off.

**Not a cure.** The worst dir stays non-Type-I:
|gap| = 79.1 < 2|M02| = 100.5. The gap response is
still growing at the ladder's DISP top (|k| = 16);
the crossing |gap| ≈ 100 sits at roughly |k| ≈ 20–24
by the measured near-linear trend — outside this
kill-test's registered ladder, and a campaign
question, not a kill-test read.

**Support interiors** (guard builder, DISP− k=−16;
β = 1.045): probes at W−0.00015/−0.0001/−0.00005 read
worst D3n −3386.57/−5352.49/−7479.43 (25–26 neg), at
W+0.00005 −490.32 (13 neg), at W+0.0001/+0.00015
−16309.1/−17743.3 (26 neg) — the improvement is local
to the write's reach; outside it the reads are the
background's own disease range (1237: −3.6e3…−1.9e4),
neither cured nor materially worsened. (Under the
DISP+ builders the probe at W−0.00005 reads fully
Type-I, worst D3n +186.26/+168.10 — banked in the
mechanism record; the deciding radius is W itself.)

## 4. The window guard — clean

Guard builder per the plan rule (largest toward-Type-I
worst D3n): **BREP + DISP− group (k=−16) at
24.2065185899**.

- **Acceptance limb — PASS.** 1158's adopted arm_b
  acceptance states (11 radii, β = 1.045, mp) re-read
  on the guard builder: every state reproduces its
  banked min_margin / n_neg / Type-I / feasible values
  **exactly**.
- **Recount limb — PASS.** The full recount on the
  guard builder: totals **0 at all seven rungs**,
  **0 row diffs** against 1158's banked final (1,627
  radii × 7 rungs). The write's support
  ([24.2063185899, 24.2067185899]) contains no audit
  radius and no acceptance radius; both limbs confirm
  that empirically, at full strength.

The ≥ 10× movement was not bought with window damage.

## 5. What this decides

**Decided:** the left-edge disease has a second,
reachable handle. The flux pair M02 is immovable by
the bump family in every placement tested (centred,
dipole, displaced; ≤ 2.1% at |k| ≤ 64) — but the
competing diagonal gap is not part of the member's
protected background in the same way: a displaced
write's off-centre jets move it ~47×, and the worst
discriminant follows it ≥ 10× at both betas, with the
window intact. The four left-edge radii share the
anatomy (1237 §2: same structure at all four), so the
form is a candidate at all four — that is the
campaign this K1p registers the option of. What the
campaign must still answer: whether the gap can be
driven past 2|M02| (the cure line) at the worst dir —
by a larger |k| on this form, or by stacking displaced
writes — and whether the other three radii respond at
the same rate, each with its own guard.

**Bars:** K1p met on its D3n limb (four attempts,
guard clean); the M02 limb unmet everywhere; K2 does
not fire.

## 6. Incidents

- **I-1244-1 (guard recount restart).** The guard
  recount's first launch was killed by a runtime
  restart during rung 0.5 (banked at 575/1,627 rows).
  It was relaunched resumable; banked rows were
  skipped, and 9 screens of read-but-unbanked rows
  were re-charged (guard_recount 11,398 screens vs
  the 11,389 nominal — the same +9 signature as
  I-1237-3). No read was lost and no cap was
  approached.
- The inherited p752 RuntimeWarning (invalid value
  in log) appears throughout, as in every phase of
  this lineage; the exact entry controls are the
  standing evidence it touches no deciding read.

## 7. Records

- Registration: `phase1244/results/p1244_registration.md`
- Mechanism plan (named before reads):
  `p1244_mechanism_plan.json` (charge table on its face)
- Entry controls: `p1244_entry_controls.json`;
  EC-EDGE redux reads: `p1244_ec_edge_beta_1.045.json`,
  `p1244_ec_edge_beta_0.97.json`
- Mechanism: `p1244_mechanism_test.json` (all 20
  attempts, controls, interior probes),
  `p1244_guard_writes.json`
- Guard: `p1244_guard.json`,
  `p1244_guard_acceptance.json`,
  `p1244_guard_recount.json`
- Verdict: `p1244_verdict.json`
- Spend (append-only): `p1244_spend.jsonl` — final
  {7 audits / 11,398 screens / 1,638 refined} vs caps
  {40 / 120,000 / 6,000}. By stage: ec_edge 52 refined;
  mechanism 520; mechanism_control 156;
  mechanism_interior 624; guard_acceptance 286;
  guard_recount {7 / 11,398 / 0}.
