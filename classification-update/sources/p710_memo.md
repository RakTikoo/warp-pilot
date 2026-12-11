# PHASE 710 — THE DECOUPLING READ (Intake 20's L-20-4)

**Three goals, carried on every phase:** (1) a working FTL drive, (2) a
functional wormhole, (3) the best subluminal record. This phase serves
goal (1)'s successor line: it tests whether the Type-I hazard that has
pinned every moderated-return candidate at the source's balance point
r_m disperses when r_m is moved off the shift's return-slope peak.

**DESK: NO DATA CONTACT**

Machine-readable verdict: `p710_verdict.json`. Registration (written and
filed BEFORE any Step-1 read): `../work/p710_registration.md`
(judgements J-710-1..8). Host evidence: phase687 memo (the waterbed),
phase684 (the segregated shift), phase686 SS5.3 (the F-extremum algebra),
phase683 (DC-1..4).

## VERDICT: (3) DOES NOT DECOUPLE

No offset in the ladder δ ∈ {−2, −1, +1, +2} at Δ = 5.0 meets the
pre-registered bar (J-710-4). Step 2 (the lineage-gate campaign and the
β = 1 edge read) therefore never fired. Where the hazard went, per
offset:

- **δ = −1 — the hazard FOLLOWS r_m.** 65 of its 104 points sit in the
  moved balance point's zone (the slope peak tracks r_m identically, so
  the peak zone reads the same 65); 32 points remain at the old address
  and 36 sit at the return's outer end.
- **δ = −2 — the hazard STAYS SPLIT.** It thins at the moved r_m (22
  points, against the host's 91) but the largest single residue stays at
  the OLD address (40), with 38 at the outer end and 11 appearing at the
  inner flank.
- **δ = +1 — the hazard TRANSFERS to the return's outer end.** r_m and
  the old address are both vacated (5 points each), but 76 of 81 points
  (94%) reconcentrate at the outer end. The total count, 81, is the
  ladder's lowest — still 62% of the host's 130, bought with a halved
  Tier M and a deeper shell-NEC failure.
- **δ = +2 — the hazard TRANSFERS ENTIRELY to the outer end.** All 146
  points sit there; the count is worse than the host's 130 and Type-I
  completeness is the ladder's worst (0.8752).

The coincidence hypothesis L-20-4 carried — the hazard concentrates at
r_m BECAUSE the balance point sits on the slope peak, so decoupling the
two disperses it — is **not sustained**, on two grounds. First, inside
this builder the pair cannot be separated at all: at every offset the
|S′| peak stays within 0.017–0.021 of r_m, F's maximum stays at r_m
(+0.00012, and exactly 0.0 at δ = +2), and F's 99% saturation radius
stays ~0.06 inside r_m — the peak is slaved to the balance point
identically (J-710-2, the 686 SS5.3 algebra), and no polish at any
offset produced an early-saturating F. What the offset actually moves is
the (balance point + slope peak) PAIR relative to the fixed static
structure. Second, moving the pair does not disperse the hazard: it
relocates — inward it follows the pair and/or splits against the old
static address; outward it abandons both addresses and piles up at the
return's outer end. The waterbed 687 mapped along Δ extends along δ:
the hazard is a property of the return profile as posed, not of the
pair's coincidence with the density plateau or the grading knots — on
the outward offsets the old address empties completely (Z_old 5, then
0), which clears the static structure of carrying it.

## STEP 0 — THE POSE AND THE ENTRY CONTROLS

The construction (J-710-1): r_m := r_m0 + δ with
r_m0 = 16.799630615858348; the return span's outer end translates with
r_m (span_hi = r_m + Δ), Δ held at 5.0; the builder is 687's,
byte-identical (sha256 28c723dadb65d272c88a77cf88cd5dbbbef3284b6fc17a5e
6b49f23d3ede6450); the density plateau, grading knots, dead zone,
pose, and S's total drop are held at the host's values. The polish
vector excludes the posed coordinates {r_m, Δ} (J-710-3); seeds are the
host rung's banked best vector with z[29] displaced (J-710-7).

Entry block (`p710_entry_block.json`, wall 357.7 s) — ALL PASS:

- **EC-710-1** (δ = 0 reproduces the host rung): PASS, 57 fields
  compared, max diff 0.0. Tier M +1.1151793827367165e-07, Type-I
  0.8888888888888888, count 130, legality block clause-for-clause at
  both spacings; diagnostic exactly: n_sig 1170, bands and bad-radii
  list identical to 687's banked diagnostic.
- **EC-710-2a** (668 anchor): PASS, +1.983661020217134e-07, 42 fields,
  diff 0.0. **EC-710-2b** (678 edge): PASS, −5.701033168801524e-04,
  diff 0.0 against both the charge and 678's banked quote.
  **EC-710-2c** (special case contains the old family): PASS,
  chain/S/anchor diffs all 0.0.

## STEP 1 — THE OFFSET LADDER (Δ = 5.0, 687's Arm R1 discipline)

Each offset: a Type-I-first Powell campaign (150 evaluations/round,
registered stop rules — defended round / plateau / 5 rounds / 6 h),
best candidate by deciding Tier M, quoted at both spacings in both
defended forms, with the J-710-5 zone diagnostic. All four campaigns
closed on PLATEAU. Host (δ = 0) for comparison: Tier M
+1.1151793827367165e-07, Type-I 0.8889, count 130 (Z_rm 91, Z_old 91,
Z_outer 34, Z_flank 0), shell NEC min −3.698985033047748e-05.

| δ | best | Tier M | Type-I | count | Z_rm | Z_old | Z_outer | Z_flank | shell NEC min |
|---|------|--------|--------|-------|------|-------|---------|---------|---------------|
| −2 | dm2r1 | +3.686816684530283e-07 | 0.9145 | 100 | 22 | 40 | 38 | 11 | −3.8821033018094904e-05 |
| −1 | dm1r1 | +2.9915836917198284e-07 | 0.9149 | 104 | 65 | 32 | 36 | 19 | −7.267598610085558e-05 |
| +1 | dp1r1 | +4.9620152092825665e-08 | 0.9308 | 81 | 5 | 5 | 76 | 0 | −1.1426568930637177e-04 |
| +2 | dp2r1 | +6.073872421584298e-08 | 0.8752 | 146 | 0 | 0 | 146 | 0 | −2.9730213481447155e-05 |

(Z_peak = Z_rm at every offset — the peak never leaves r_m. Counts and
Type-I at h = 0.0375; shell NEC minima agree across spacings to the
digits that matter; full per-offset records in `p710_verdict.json`, the
campaign files, and the diag files.)

**The bar (J-710-4), judged per offset:** (a) count ≤ 65 — FAILED by
every offset (100, 104, 81, 146). (b) Tier M ≥ host — passed by the two
inward offsets only (+3.69e-07 and +2.99e-07, i.e. 3.3× and 2.7× the
host's margin: margins and Type-I-ness remain separate currencies,
686's K1, confirmed again), failed by both outward offsets. (c) Z_rm
≤ 45 with no single-zone reconcentration — passed only at δ = −2
(22; largest zone share 38%); failed at δ = −1 (Z_rm 65), δ = +1
(Z_outer 94%), δ = +2 (Z_outer 100%). No offset meets the bar.

**Failing clauses** (SET legality block, both spacings, every best
candidate; read from the banked quote records): Type-I completeness
(typeI_frac_eq_1) and shell sampled NEC (shell_sampled_nec_min_gt_0);
dp1r1 additionally fails worst_over_floor_ge_3 at both spacings. No
candidate at any offset is defended in either form.

**Profile reads (J-710-2):** peak − r_m = −0.0209 / −0.0189 / −0.0169 /
−0.0164 for δ = −2 / −1 / +1 / +2 (host −0.0231); F-peak − r_m =
+0.00012 at the host and at δ = −2, −1, +1, and exactly 0.0 at δ = +2;
r_99 sits ~0.06 inside r_m at every offset; |S′|(r_m) is within 0.2% of
|S′|_max at every offset. The pair moved as one, every time.

## WHAT THIS CLOSES AND WHAT IT LEAVES

L-20-4 is decided at its registered scope: decoupling the balance point
from the static structure does not disperse the Type-I hazard, and the
(balance point + slope peak) pair is not separable inside this builder.
The read sharpens 686's K2 rather than overturning it: the hazard zone
is wherever the return's own landmarks are — its balance point when the
return sits inward, its outer end when the return is pushed outward —
and the count's floor over the whole (Δ, δ) surface read so far is 81,
never near discharge except at 687's widest-Δ control, which paid with
a negative SEC margin at the inner flank. Per 687's landing the
registered successor in this line is L-20-3 THE SPLIT RETURN (which
carries a poseability debt: a builder probe must show the staged-F pose
reachable before its campaign is charged); 710's read is direct
evidence for its premise — a single-span return carries its hazard with
it wherever it is placed. No Step-2 spend was made; the β = 1 question
for this family is untouched by this phase.

## CAPS, INCIDENTS, FLAGGED ITEMS

Caps: first launch 2026-12-08T14:38:39.794033Z; Step 1 complete
2026-12-09T03:54:40Z (~37.3 h of the 96 h fence). Full audits spent:
18 quote records (cap 200). Screens spent: 2,100 polish evaluations
(cap 25,000). Campaign walls: dm2 13,701 s; dm1 9,505 s; dp1 3,314 s;
dp2 17,446 s — each inside its 6 h cap.

Incidents, for parent ratification: **I-710-1..5** — five VM reboots
(2026-12-08 16:02, 17:44, 19:53, 22:06 UTC; 2026-12-09 01:53 UTC) each
killed the supervisor tree; it was relaunched each time, campaigns
resumed from banked rounds, and zero banked evaluations were lost
(dp1 round 1's quote was delayed by one relaunch; no data lost).
**I-710-6** — the campaign records' `failing_clauses` field is null (my
campaign driver read that field from an empty path in the rung
summary); the authoritative failing clauses are banked in the quote
records' legality blocks and are quoted above from there. No read is
affected.

Judgement calls flagged for ratification: J-710-1..8, all registered in
`../work/p710_registration.md` before the first Step-1 read — chiefly
J-710-1 (the construction: the source placement moves, Δ and the static
side held), J-710-2 (the algebra stated plainly, with the profile reads
banked per offset so the pair's motion is measured), J-710-4 (the bar),
and J-710-6 (the stop rules under which all four campaigns closed on
plateau).

No ledger append was made (the parent enters verdicts). No other phase
was disturbed; all contact with running phases' records was read-only.
