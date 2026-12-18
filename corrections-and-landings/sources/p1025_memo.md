# Phase 1025 — THE SLAVED-CAPACITY DESIGN — MEMO

Charge: ledger entry 2090 (phase 1020's named
successor fork). Registration:
work/p1025_registration.md (registered before any
design optimisation). Epigraph-only throughout
(1017's NM cost law; the probe's pointwise NM arm
is 1017/1020's fixed probe form, not a design
continuation). NO ledger append was made by this
phase.

## VERDICT: D2 — THE SLAVED FAMILY IS BOUNDED
## BY ITS LANDSCAPE

The deciding depth is −1 on the dense grid for
every candidate; the acceptance (A1–A6) never
triggered; NO MEMBER BANKS. The registered deciding
comparison (design depth vs probe depth at the same
addresses) is decisive: THE GAP PERSISTS AT THE
SAME SIZE AS IN 1020 (gaps 1.48 / 31.15 / 1.29
against 1020's 1.80 / 31.15), so placement — in the
form the slaving assumes — was not the binder. What
binds in its place is named in §6, with the
two-heads separation in §7.

## 1. The family (registration §1)

Build form `p1025-slaved-compact`: 1020's
compact-support family verbatim (polynomial C2
bump/step basis; profiles a, m, S, chi; SIGMA-FREE)
with ONLY the parameterisation changed. The shift
block is (S_p, R_in, W_in, L_plat, W_S) with
R_w := R_in + W_in + L_plat + W_S — the step
ordering holds identically and the realised
S_max == S_p by construction (still measured on
every built profile). Each capacity transition is
SLAVED: centre = anchor shift-transition centre +
offset d ∈ [−2.5, 2.5], width = clip(ratio ρ ∈
[0.6, 2.5] × anchor width, [0.5, 4]). Anchors: a,
chi, m-up to S_in; m-down to S_wall. 16 design
variables; the offsets/ratios are the variables —
no capacity centre or width is free. Hard
constraints per registration §2 (realised S_max ≥
0.1 measured; m ordering, cone, no-trapping as a
feasibility GATE; only feasible designs banked).

## 2. Entry controls (stage 0) — ALL PASS, exact

- EC-A (982 doorway): D3 sign 26/26, Type-I
  agreement, margin max diff 0.0 vs the banked
  true-frame route.
- EC-B (no-tails on the slaved basis): zero-
  amplitude jets exactly 0.0 and reads equal to
  literal-zero at diff 0.0; nonzero theta's jets
  exactly 0.0 outside the derived supports' hull;
  S plateau exactly constant; SET outside the hull
  max |rho| = 0.0. THE SLAVING MAP: derived
  physical parameters at the test theta equal the
  registered rule's values at diff 0.0; ord_S =
  −L_plat exactly; the realised S_max measured on
  a 4,001-point grid equals S_p EXACTLY.
- EC-C (1020's dense deciding point, reproduction):
  1020's stage-3 candidate's jets at
  r = 5.8406185899 read through this route at
  β = 1: min D3n = −4.115022607991317e-07 vs the
  banked −4.115022607e-07 (abs diff 9.9e-17, bar
  1e-12); 17/26 Type-I, matching the banked 9
  non-Type-I.
- EC-D (copy faithfulness): composed derivs vs
  p1020_lib's at diff 0.0 (g, dg, d2).

## 3. Stage 1 — four seeds, coarse polish

Seeds: S1 hand co-location; S2 = 1020's hand seed
mapped into the slaved variables; S3 = 1020's
honest live-shift arm (hand_S0.5 final) mapped;
S4 a strong-capacity hand seed. (The maps are
lossy — offsets clip at ±2.5 — and are recorded in
the stage-1 script; S3's source design violated
the S ordering outright and is not representable.)
All four seeds feasible at the seed read (after
I-1025-2's repairs). Coarse epigraph polishes,
700 charged evals each; final optimiser depths:

- S1: −1.001311 → −1.000026 (worst D3n −2.6e-5)
- S2: −1.005939 → −1.000011 (worst D3n −1.1e-5)
- S3: −1.000015 → −1.000015 (IMMOBILE — 1020's
  honest-arm stall reproduced to all printed
  digits: worst at r = 4.0, D3n = −1.524e-5, the
  S transition's jets alone active, exactly as in
  1020 §5; its mapped capacity sits at offsets
  +1.51/+1.85 and r = 4.0 falls just outside both
  capacity supports — and the polish never moved
  any of it)
- S4: −1.002277 → −1.000097

Stage 2 continuations (+700 evals each for S1, S2,
S4): ALL IMMOBILE at their stage-1 values. The
plateaus are the instrument's fixed points in this
family at this scale, not budget artefacts.

The landscape's pressure on the shift is still
visible, now bounded by the hard floor: the
polishes drove S_p to 0.30 (S1, at the bound),
0.32 (S2), 0.39 (S4) — the realised S_max measured
0.300 / 0.316 / 0.390, all ≥ 0.1, all banked
feasible. 1020's two removal channels (amplitude
collapse, step misalignment) are CLOSED in this
family: the amplitude is floored on the realised
value and the ordering holds by construction
(ord_S = −L_plat ≤ 0 on every banked row).

## 4. Stage 2a anatomy (coarse) — three binding
## configurations

- S2's β=1 worst (r = 3.158) and S3's (r = 4.0):
  the S inner transition's jets ALONE (1020's
  head-(i) form) — in S2's case the polish had
  moved the capacity supports off this radius.
- S1's β=1 worst (r = 11.44): inside the WALL
  transition and the m down-step, S + m jets only —
  head (i)'s form at the second transition (no
  binding point sat at the wall in 1020; here
  S1's geometry puts one there).
- S4's β=1 worst (r = 5.0): ALL jets active and
  material (SET scale 0.169; a2 = 13.9, chi2 =
  13.8) — capacity fully co-located, still
  non-Type-I in all 26 directions (D3n −9.7e-5).
- β=0 worst points (all four): EC-margin deficits
  −0.25…−0.49 in the a/chi-overlap genus — head
  (ii) present from the start.

## 5. Stage 3 — dense verification (2,335 radii)

Every candidate's deciding depth is −1. Dense
optimiser depths: S2 −1.000027 (the family's
best), S3 −1.000196, S1 −1.000208, S4 −1.004552.
THE DENSE ANATOMY IS THE SLAVING'S SIGNATURE:
every candidate's β=1 worst point now sits INSIDE
the inner shift transition WITH capacity annuli
overlapping it —

- S2 @ 5.6156185899 (D3n −2.73e-5): inside S_in,
  a, chi, m_up annuli; active jets a (−0.53,
  −1.85, −2.94), S (0.257, 0.106, −0.084), chi
  (1.75, 1.25, −0.18) — capacity present and
  material, the point still non-Type-I.
- S3 @ 5.8656185899 (D3n −1.96e-4): inside S_in,
  a, chi; a/chi jets active.
- S1 @ 3.1906185899 (D3n −2.08e-4): inside S_in
  and chi; chi jets strong (chi1 = 3.57).
- S4 @ 5.1329 (D3n −4.55e-3): inside everything;
  a2 = 11.0, chi1 = 6.1 active.

β=0 dense worsts: −0.2789 (S2), −0.2715 (S3),
−0.6707 (S1), −0.7228 (S4) — head (ii) at dense
resolution, in every basin, at 1020's magnitude
or worse.

## 6. Stage 4 — the probe: THE DECIDING COMPARISON

1017/1020's fixed form, 1020's box, both solvers
(NM maxiter 150; epigraph 2,200 calls) — the two
arms agree at all three addresses:

| address | design | probe | gap |
|---|---|---|---|
| S2 @ 5.6156185899 | −1.0 (D3n −2.7e-5) | +0.4816 | 1.48 |
| S3 @ 4.0 | −1.0 (D3n −1.52e-5) | +30.1488 | 31.15 |
| S3 @ 5.8656185899 | −1.0 (D3n −2.0e-4) | +0.2879 | 1.29 |

The r = 4.0 row is apples-to-apples with 1020's:
the same design stall (D3n −1.52e-5, S jets alone)
and the probe reproduces 1020's +30.14881 to all
printed digits. THE GAP PERSISTS AT THE SAME SIZE
at all three addresses — including the two where
the slaved design has a/chi capacity co-located
and active. (d-a) pointwise capacity is acquitted
again, at material addresses, in the slaved
family's own box.

THE WITNESSES' COMMON FEATURE: they buy their
depth with jet combinations OFF the family's
curves — at 5.6156: a2 = +59.9 with a1 = +0.52,
chi2 = −78.1 (box edge) with chi1 = +5.30,
m1 = +17.3 with m = 1.53, S1 = −4.63; at 5.8656:
chi2 = −53.1, m1 = +6.5, m2 = +10.7; at 4.0:
chi2 = −73.1 with chi1 = +7.03, m1 = +8.0. A
bump's (value, d1, d2) triple at a radius is a
one-parameter curve (the basis shape at that x);
a step's likewise. The witnesses' triples —
extreme second derivatives paired with moderate
values and first derivatives, independently in
several profiles at once — are not on those
curves at the addresses where the design needs
them, and the single global profiles cannot
approximate them there while also carrying the
rest of the design (the same profiles must
produce the static shelf, whose deficit is
simultaneously −0.27 or worse).

## 7. The D2 statement

THE FAMILY'S MEASURED BEST: deciding depth −1
(dense) for every candidate; best optimiser depth
−1.000027 (S2, dense; worst D3n −2.73e-5 at
r = 5.6156185899, β = 1).

THE BINDER: the global landscape (d-d), trajectory
grade, in its POST-PLACEMENT form:

(i) AT THE β=1 TRANSITION ADDRESSES: THE
    REALISABLE-JET SET. 1020's diagnosis — capacity
    not co-located — is cured as a placement fact
    by the slaving (§5: capacity annuli overlap the
    inner transition at every shaped design's
    deciding point, with material jets), and the
    points fail anyway. What the probe's witnesses
    spend there is sharp co-located curvature in
    independent combinations that the family's
    per-profile jet curves cannot realise at those
    radii. Placement was the binder's shadow, not
    the binder: the binder is the rigidity of the
    profile shapes themselves (one bump, one step
    pair per profile, widths ≥ 0.5).
(ii) THE STATIC HEAD IS UNTOUCHED: the (a, m, chi)
    maximin deficit (−0.23844 in 1020) persists at
    −0.27…−0.72 (dense) in all four slaved basins.
    Slaving capacity placement to the shift does
    nothing for the static landscape, which is a
    property of the same profile shapes at β = 0.

TWO-HEADS SEPARATION (the registered deliverable):
head (i) — CURED IN ITS PLACEMENT FORM, NOT IN
OUTCOME (the transition addresses now fail WITH
capacity present; the pure no-capacity form
recurs only in S3, the mapped design the polish
never moved). Head (ii) — NOT CURED in either
form.

WHAT THE SLAVING BOUGHT (the charge's question,
answered): the removal channels are closed and
the diagnosis is sharpened one level — the
one-piece landscape's binder is not where the
profiles sit but what a single smooth profile can
BE at a radius: its jet triple lies on a
one-parameter curve, and the feasible jets the
probe finds lie off every such curve the family
offers at the failing addresses. Scope: this
family (§1) at the registered offset/ratio
ranges, widths and bounds, sigma-free, live-shift
per §2 — not the separation classes in general.

SUCCESSOR CONDITION (posed, not charged): both
heads now name the same fork in sharper form —
capacity whose JET CURVE at the transition can
reach the witnesses' combinations (a second,
independently-placed capacity feature per profile
would change the curve, but re-opens the width
clause / narrow-feature question the one-piece
line was built to avoid), or 1020's other fork: a
host whose static deficit does not sit in the
a/chi overlap (the near-trapping host scoping,
still posed). A successor that merely re-polishes
this family, or widens the offset ranges, is a
revisit without a new mechanism and is not priced
here.

## 8. Incidents

- I-1025-1 (restart): a VM/service restart killed
  stage 1's first launch during S3's first polish
  segment. No rows were banked and no spend was
  mirrored from the lost segment; the spend file
  is the cumulative record and stands as written.
  Stage 1 was relaunched in full.
- I-1025-2 (seed feasibility): the first launch's
  S1/S2 hand seeds read INFEASIBLE (u_max 0.9706 /
  0.9839 > 0.95 — the no-trapping gate binds
  mid-rise of the m up-step, not only on the
  plateau). Repaired before any polish of them ran
  (S1: d_m1 0.5 → 1.5; S2: rho_m1 2.0 → 2.5); the
  repaired seeds read feasible (u_max 0.8038 /
  0.9421). The stage-1 script records both forms.

## 9. What did not run

The acceptance (A1–A6) — no arm carried; the
certificate governor is untouched and no member
record exists. The medium-grid polish — no
candidate approached the shelf break (best dense
worst D3n −2.7e-5 with a −0.28 static deficit
behind it); the coarse plateaus, dense verifies
and the probe decide the registered fork without
it. Sigma arms: posed nowhere and run nowhere
(the charge's sigma-free condition; 1019's
measurement stands).

## 10. Spend

Caps: 200 audits / 200,000 screens / 20,000
refined + certificate governor 15,500.
Final: audits 0, screens 134,264, refined 0,
cert_refined 0. Stage 0: 0 (control reads
uncharged, per the 1020 convention). Stage 1:
71,650 (four coarse polishes). Stage 2
continuations + anatomy: +53,763. Stage 3 dense
verifies: +4,857. Stage 4 probes: +3,994. The cap
guard never fired.
