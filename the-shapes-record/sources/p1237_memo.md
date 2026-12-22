# Phase 1237 — The Left-Edge Attack, Stage-0 Kill-Test

**VERDICT: K2 FAIL.** The anatomy is complete, and the one
tested mechanism — the HDN-class narrow-group anchor, named
on the record before its test reads — moves the worst
radius's D3n by a factor of **1.000×** at every amplitude.
The address closes at kill-test depth with the anatomy
banked and the reopening condition registered (§5). No
campaign at the four radii is registered. The window guard
was run in full and is **clean**. Spend
**{14 audits / 22,787 screens / 2,002 refined}** (delta sums
of the append-only spend file) against caps
**{40 / 120,000 / 6,000}** — inside on every axis; no guard
stopped or was softened; no pickle anywhere. VM-serial, as
registered. The ledger was not touched by this phase.

---

## 1. Entry controls — all pass

- **EC-STACK — PASS.** The mp route import-tested: sound
  Tcov of 987, the true adapted frame of 993/998
  (`_frame_mp_true`), spectrum `spectrum_mp`, discriminant
  `cubic_disc_mp` on `block_of_mp`.
- **EC-EDGE — PASS on its registered content.** The full
  1152 window sweep (25 radii × 26 dirs × β {0.97, 1.045})
  re-read on BREP through the deciding mp route:
  - **The four left-edge radii reproduce 1151/1152's banked
    reads exactly at both betas** — 0 mismatches in typeI,
    D3n sign, or float value; all four non-Type-I at both
    betas; worst D3n **−10086.9 at r = 24.2066185899**,
    β = 1.045, dir 19 (the phase's worst radius).
  - **β = 0.97: the whole sweep reproduces exactly**
    (0 mismatches in 650 points); the fringe radii read
    Type-I, as banked.
  - **β = 1.045 fringe radii: 122 point differences, all
    classified.** Every one is at the 19 fringe radii and
    one-directional: banked bare-member non-Type-I with
    D3n hairline-negative (−6.5e-14…−4e-14) → BREP Type-I
    with D3n positive (e.g. +1.3465e-09 at 24.2156185899).
    That is exactly the banked effect of the 1153 fringe
    repair plus the 1158 write set that *defines* BREP —
    the comparison baseline (1152) is the bare member,
    which lacks those writes by construction. The
    read script's whole-sweep zero-mismatch criterion was
    stricter than the registration (I-1237-1); the control
    is adjudicated on its registered content, with the
    classification recorded in full in
  `p1237_entry_controls.json`.
- **EC-BREP — PASS.** The full 965-form recount re-run on
  BREP (1,627 extended radii × 7 rungs) reproduces 1158's
  banked recount exactly: totals **0 at all seven rungs**,
  **0 row diffs** (n_bad / flagged / mp_bad /
  crash_dependent / min_margins_f64 all equal).

## 2. Anatomy — one flux component, the member's own field

At the worst radius (24.2066185899), deciding mp reads
(26 dirs, both betas, on BREP and on 982's bare member):

- **Whose field: the base member's own.** The BREP and
  bare-member tensors at this radius are **identical**
  (max |ΔThat| = 0.0, max rel ΔD3n = 0.0, at both betas).
  BREP's added writes (1158's set) have no support reach
  here. 1151's attribution is confirmed at this address
  at deciding strength.
- **The driver: a single momentum-flux component.** At
  the worst direction (dir 19, the worst at all four
  radii), the in-plane mixed block is dominated by one
  antisymmetric pair: **M02 = +50.2234, M20 = −50.2234**
  (β = 1.045) — the adapted-frame momentum flux
  That[0][2]. Every other entry is O(1) or smaller
  (M22 = −1.619, diagonals ≈ 0.0028, M12 = 0.0229,
  M01 ≈ 3.5e-05). The complex eigenvalue pair is
  **(−0.808 ± 50.22 i)**, im_over_scale 0.99987: a
  rotation-dominated 2×2 block — the pair is complex
  because |M00 − M22| = 1.62 ≪ 2|M02| ≈ 100.5.
- **Discriminant decomposition:** e2 = +2522 ≈ M02²
  (2522.4); disc < 0 is carried by the single term
  −4e2³ ≈ −6.4e10 against s⁴ with s = 50.2234, giving
  D3n = −10086.9. This is **not** dust-scale disease:
  the tensor at this radius is O(50), not O(1e-6).
- **Counterfactual zeroing (algebra on the charged
  reads):** zeroing the M02 pair restores disc ≥ 0 in
  **26/26** negative directions at both betas; zeroing
  any other single component restores **0/26**. The
  disc gradient w.r.t. M02 (−7.7e9) dwarfs all others.
  At the worst dir, M02 must shrink to **≤ 1.6%** of
  its value — or the diagonal gap must grow to
  ~2|M02| — to restore disc ≥ 0.
- **β-persistence:** the same structure at β = 0.97
  (M02 = 46.62, worst D3n −8691.62, zeroing restores
  26/26) — one anatomy at both betas, as 1152's tables
  implied.
- The disease is **smooth on scales ≫ the write
  width**: interior probes across ±0.00015 of the
  worst radius read worst D3n from −3.6e3 to −1.9e4
  (all 26 dirs negative at the centre-adjacent probes,
  24–26 at the outer ones). There is no local notch
  to anchor against; the flux structure is a
  large-scale feature of the member's background
  field at this radius.

## 3. The mechanism test — the anchor is blind to the driver

Named on the record **before** the test reads
(`p1237_mechanism_plan.json`), on the anatomy's
evidence: the standing candidate stands (the anatomy
identifies the driver but gives no evidence an
HDN-class anchor cannot move it — the group's jets are
O(100) at ×4, the scale of |M02| ≈ 50). Construction
verbatim from 1186: the banked 4-write narrow group
(da/dm/dS/sigma, width 0.0002), jets × k, re-centred
at the worst radius, added to BREP; primary k = 4
(1186's selected amplitude), brackets k = 1, 16.

| k | worst D3n (β=1.045) | worst D3n (β=0.97) | n_neg |
|---|---|---|---|
| banked (no write) | −10086.9 | −8691.62 | 26/26 |
| 1 | −10086.93 | −8691.62 | 26/26 |
| 4 | −10086.94 | −8691.63 | 26/26 |
| 16 | −10086.97 | −8691.66 | 26/26 |

**Movement factor 1.000× at every amplitude** — four
orders below the ≥ 10× K1p bar. The failure's own
anatomy is exact: at dir 19 the write leaves **M02 =
50.2234 unchanged to all printed digits at every k**;
it moves only the small diagonal entries (M00 by
~5e-4 at k = 4, ~2e-3 at k = 16). The centred bump
jets of the standing families couple to the metric
channels' diagonal structure at their centre; the
(0,2) flux entry at the point is carried by the
member's smooth background and is **jet-blind to a
centred write at its own centre**. Amplitude is not
the missing ingredient — the channel is.

Support-interior probes at k = 4 (§2): no cure
anywhere in the support; the write neither helps nor
harms its interior materially.

## 4. The window guard — clean

Guard builder: BREP + the k = 4 group (the plan's
no-movement clause assigns k = 4; I-1237-2).

- **Acceptance limb — PASS.** 1158's adopted arm_b
  acceptance states (11 radii, β = 1.045, mp) re-read
  on the guard builder: every state reproduces its
  banked min_margin / n_neg / Type-I / feasible values
  **exactly** (including the spanning write's flank at
  +2.23667e-05).
- **Recount limb — PASS.** The full recount on the
  guard builder: totals **0 at all seven rungs**,
  **0 row diffs** against 1158's banked final. The
  write's support (±0.0002 about 24.2066185899)
  contains no audit radius and no acceptance radius;
  both limbs confirm that empirically, at full
  strength, rather than by the support argument.

The mechanism did not buy its (zero) movement with
window damage; it simply does not reach the disease.

## 5. What this decides, and the reopening condition

**Decided:** the left-edge disease is a single-channel,
member-intrinsic, β-persistent structure — an
adapted-frame momentum flux ~50 block units at the
worst radius, ~18,000× the local energy-density entry,
carried by the member's smooth background field. It is
not dust (the fringe's genus), not BREP's writes'
doing, and not reachable by centred bump anchors of
the standing families at any amplitude. The four
left-edge radii remain non-Type-I at full strength;
BREP's standings elsewhere are untouched (EC-BREP and
both guard limbs reproduce them exactly).

**Reopening condition (what a future mechanism must
do):** couple to the (0,2) flux channel at the radius.
Quantitatively it must cancel ~98.4% of the M02 pair
(|M02| = 50.2234), or raise |M00 − M22| from 1.62 to
~100. Forms that could, in principle, do that — none
priced here:
- **Logical:** an off-centre or asymmetric write whose
  odd jet lands on the flux channel *at* the radius
  (a centred write's flux coupling at its own centre
  is what this phase measured to be zero); or a
  mechanism acting on the member's background σ
  structure at the radius, where the flux actually
  lives.
- **Wild:** an on-equation re-solve of the local field
  (the 994/1040 realisation form) with the flux
  component as an explicit target — the bump family
  cannot express the needed jet, but a field that
  satisfies the equations need not inherit the
  background's flux.

## 6. Incidents

- **I-1237-1 (EC-EDGE criterion).** The EC script
  imposed whole-sweep zero mismatches, stricter than
  the registration's EC-EDGE (the four left-edge radii;
  the 0.97 fringe behaviour). The β = 1.045 fringe
  differences are the banked repair effect that
  defines BREP (§1). The control was adjudicated on
  its registered content with the differences
  classified in full on the record; no deciding read
  was affected (the left-edge reads — the phase's
  subject — reproduce exactly).
- **I-1237-2 (guard-builder selection).** The
  mechanism script selected k = 1 on a 9e-3 difference
  in worst D3n (rel 1e-6, rounding level). The banked
  plan rule assigns k = 4 when no amplitude moves the
  read; the guard-writes record was corrected to
  k = 4 with the reason stated on its face, before
  any guard read ran.
- **I-1237-3 (guard recount restart).** The guard
  recount's first launch was killed by a service
  restart after banking rung 0.0 and 1600/1627 rows
  of rung 0.1363. It was relaunched resumable; banked
  rows were skipped, 9 screens of read-but-unbanked
  rows were re-charged (visible in the spend file:
  guard_recount 11,398 screens vs the nominal
  11,389). No read was lost and no cap was
  approached.
- **I-1237-4 (spend snapshots under concurrency).**
  Early stages ran two processes against the one
  append-only spend file; per-record `cumulative`
  snapshots can lag the true total by a few units
  under concurrent appends. The delta sums (reported
  here) are the exact totals; every axis held > 2×
  headroom at all times, so no guard decision was
  affected.
- The inherited p752 RuntimeWarning (invalid value in
  log) appears throughout, as in every phase of this
  lineage; the exact entry controls are the standing
  evidence it touches no deciding read.

## 7. Records

- Registration: `phase1237/results/p1237_registration.md`
- Entry controls: `p1237_entry_controls.json`;
  EC-EDGE sweeps: `p1237_ec_edge_beta_0.97.json`,
  `p1237_ec_edge_beta_1.045.json`; EC-BREP recount:
  `p1237_ec_recount.json`
- Anatomy: `p1237_anatomy.json`
- Mechanism: `p1237_mechanism_plan.json` (named before
  reads), `p1237_mechanism_test.json`,
  `p1237_guard_writes.json`
- Guard: `p1237_guard.json`,
  `p1237_guard_acceptance.json`,
  `p1237_guard_recount.json`
- Verdict: `p1237_verdict.json`
- Spend (append-only): `p1237_spend.jsonl` — final
  {14 audits / 22,787 screens / 2,002 refined} vs caps
  {40 / 120,000 / 6,000}.
