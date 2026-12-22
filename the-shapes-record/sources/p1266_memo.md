# Phase 1266 — The angularly-shaped wall (stage-0 kill-test)

**Verdict: K2 FAIL.** No shaped variant materially changes the
pointwise picture. At β = 1.0 on the full 2D grid (120 radii × 9
polar angles = 1,080 points per configuration), the unshaped
control and all three shaped variants read **0/1,080 Type-I and
0/1,080 passes**. The failure follows the shape around: local
relief is real where the shaping aims, but the grid's worst point
relocates, and the gap-vs-flux balance that decides Type-I is
invariant under every shaping tried (best cure ratio 0.0410 in
all four configurations). Angular shaping closes at kill-test
depth.

## Novelty control — PASS

No phase has imposed an angle-dependent wall profile (width,
amplitude, or centre varying with the polar angle θ) on any host
or member. The basis is structural: every carrier in every
phase's code is `eval_mp(r, mp)` — the lineage builder interface
takes r alone, and the deciding assembly
(`p987_lib._tcov_mp987`, in force since Phase 987) evaluates all
four carriers at r = |pt|. There is no θ channel in any host or
member on record: the PPoly knot carriers, the write bumps, and
the analytic modes of 1252/1253/1264 all supply functions of r
alone. Ledger greps: "angle-dependent" 0 hits, "w(theta" 0,
"theta-varying" 0, "angle profile" 0. Near hits inspected and
distinguished (full census in `p1266_plan.json`): Phase 74
(wormhole leg, Teo-class throat angular data — different leg and
ansatz, an anatomy of a theorem's scope); Phase 104 (the worst
*audit* angle migrating — a property of a read); Phase 244's
asymmetric (a, b) wall-shape family and Phase 706's asymmetric /
shouldered / pocketed forms (wall shapes in **r** — slope,
position, join asymmetry — not in θ); Phase 1220 Arm D, 1252's
direction controls, and the certificate's θ columns (θ as a
reader). Sampling θ is not shaping by θ. Gate-68 rotation
(Phase 1144) is a frame-drag structure, not a polar-angle
modulation of the wall profile; it is Phase 1267's own novelty
question.

## The instrument: a generalised assembly, validated at diff 0.0

The lineage route cannot read a shaped host at all (its carriers
take r only), so this phase built `tcov_shaped`
(`phase1266/work/p1266_lib.py`): a transcription of
`_tcov_mp987` with the scalar-field derivative operators
generalised from F(r) to F(r, c), c = cos θ = n_x, μ_a =
δ_{a,x} − c·n_a:

- d_a F = F_r·n_a + F_c·μ_a/r
- d_a d_b F = F_rr·n_a n_b + (F_r/r)(δ_ab − n_a n_b)
  + (F_rc/r)(n_a μ_b + μ_a n_b) + (F_cc/r²)·μ_a μ_b
  − (F_c/r²)(μ_a n_b + n_a μ_b + c(δ_ab − n_a n_b))

— regular at the poles (μ → 0; no 1/sin θ anywhere), with the
ψ-sector and σ-sector generalised in the same pattern. Every
generalised expression is written as the original terms, in the
original order and association, followed by corrections each
carrying a factor F_c, F_rc or F_cc — exact mp zeros at zero
shaping — so the unshaped limit is the lineage route's own
arithmetic. Entry controls, all charged and banked before the
grid ran:

- **EC-HOST** (1253's redux): diff 0.0.
- **EC-FLUX** (1252's anatomy point): diff 0.0, block mp-exact.
- **EC-ROUTE**: the generalised route on the adapter host
  (1253's carriers, c-jets identically zero) reproduces the
  lineage route at **diff 0.0 at all 6 off-plane points**
  (θ = π/5, 3π/5, 4π/5 × r = 24.20025, 24.21775) — block
  strings, D3n, s, Type-I.
- **EC-GRID**: the CTRL configuration's π/2 row at β = 1.0
  reproduces 1253's banked row at **diff 0.0 at all 120 radii**
  (D3n, min_margin, s, Type-I, all block entries).
- **Jet FD**: the shaped _S's analytic (r, c) jets validated
  against central FD at dps 50 (see I-1266-1 below).

## Grid and shapes (stated in the plan before running)

Radii: 1252's grid verbatim, r_k = 24.205 + (k + ½)·0.0005,
k = −60..59. Angles: θ ∈ {π/10, π/5, 3π/10, 2π/5, π/2,
3π/5 (= π/2 + π/10, the certificate's worst sector), 7π/10,
4π/5, 9π/10}, points (r cos θ, r sin θ, 0). The host is 1253's
with S(r, θ) = S0·A(c)·(1 − tanh((r − R)/(w0·W(c))))/2:

- **CTRL**: W = 1, A = 1 (the unshaped host, generalised route).
- **V1**: W(c) = 1 + 0.5·exp(−((c − cos(3π/5))/0.35)²) — width
  up to 1.5× at the certificate's worst sector.
- **V2**: A(c) = 1 − 0.5c² — shift amplitude halved at the poles.
- **V3**: W(c) = 0.6 + 0.4c² — wall pinched to 0.6× at the equator.

_a/_m are 1253's Taylor modes verbatim; _σ ≡ 0. Reads at
β = 1.0 on the full grid; β = 0.1363 on the π/2 row and each
configuration's worst-D3n row. One generalised evaluation per
point (1 refined, stated in the plan).

## Reads against the control (β = 1.0, 1,080 points each)

| config | Type-I | pass | worst D3n | worst point | best cure ratio |
|---|---|---|---|---|---|
| CTRL | 0 | 0 | −31.17 | r = 24.20975, θ = π/2 | 0.04103 |
| V1 | 0 | 0 | −25.83 | r = 24.21025, θ = 2π/5 | 0.04100 |
| V2 | 0 | 0 | −31.17 | r = 24.20975, θ = π/2 | 0.04103 |
| V3 | 0 | 0 | −238.95 | r = 24.20775, θ = π/2 | 0.04109 |

The control itself fails at **every angle**, not just on the
equatorial plane: min D3n per row runs −2.98 at π/10 through
−31.17 at π/2, mirror-symmetric about π/2. At its worst point
the block is a pure flux pair (flux02 −2.7918 = s,
im_over_scale 0.9999, cure ratio 0.00906) — 1253's mechanism,
now mapped over the whole sphere of directions.

**V1 — the relief is real, and it relocates.** At the widened
sector (θ = 3π/5) the worst D3n improves −28.20 → −5.58 (5.1×);
that point's flux falls 2.655 → 1.182 and its cure ratio rises
0.0086 → 0.0307. The π/2 row improves −31.17 → −13.67. But the
grid's worst point moves to the un-widened shoulder row
θ = 2π/5 (−25.83): the net grid-worst gain is 1.21×, and no
point anywhere reaches Type-I.

**V2 — the poles are relieved, the equator is untouched.** The
polar rows improve (π/10: −2.98 → −0.89; π/5: −10.77 → −4.88),
and the equatorial worst point is bit-identical to the control
(A(π/2) = 1 by construction).

**V3 — dose-reversal.** Pinching the equatorial wall to 0.6×
raises |S′| and the flux pair with it: worst D3n −238.95
(flux02 −7.73), worse at every equatorial row. The flux
mechanism's dose direction, confirmed in reverse.

**The invariant.** The grid's best cure ratio
|gap02|/(2|flux02|) is 0.0410 in **all four** configurations.
Angular shaping redistributes the flux pair around the bubble;
it does not change the gap-vs-flux balance anywhere, because
that balance is set by the shift profile's radial jet structure
at each angle, and modulating w or S0 by angle rescales that
structure without re-shaping it. At β = 0.1363 the character is
identical (0 Type-I everywhere; worst D3n −0.580 CTRL/V2,
−0.480 V1, −4.443 V3).

## Bars

- Limb 1 (≥ 12 pass points where the control has none): **fails**
  — every variant produces zero pass points.
- Limb 2 (worst margin improves ≥ 10×): **cannot fire** — no
  configuration has a Type-I point, so no margin exists on
  either side (the plan's operationalisation, stated before
  running).
- **K2 FAIL**, on the registered letter, with the anatomy above:
  the failure follows the shape around.

## Spend and incidents

Spend {0 audits / 3 screens / 4,934 refined} vs caps
{40 / 200,000 / 6,000} (plan projection 5,294 refined; the
β = 0.1363 stage read 600 points instead of 960 because three
configurations' worst rows coincided with the π/2 row). One
append-only spend file, guard inside every charge path; no
guard fired.

**I-1266-1** — the first jet-FD battery (inside `p1266_ec.py`)
carried two index errors in the *check script* (dcc estimated
from the drr slot instead of the dc slot; drc_from_dc
likewise) and failed uniformly at rel 1.00 on its own
arithmetic. The library jets were not implicated (EC-ROUTE had
already passed at diff 0.0). A corrected battery was banked
(`p1266_jet_fd.json`): 8 of 9 points pass outright; the one
out-of-tolerance estimate (V3, drc by r-direction FD, rel
8.65e-06 vs the 5e-6 machinery tolerance) was shown by
step-halving (`p1266_jet_fd_halving.json`) to be FD truncation
— the discrepancy shrinks 4.0× per halving (8.65e-06 →
2.16e-06 → 5.41e-07), crossing the tolerance at hr = 2.5e-6,
and the independent c-direction FD of the same jet agreed at
2.9e-08. The tolerance was not loosened. Two extra screens
charged and disclosed. No deciding read affected. (The
inherited p752 RuntimeWarning also appeared in driver runs;
standing, no deciding read affected.)

## Scope

A kill-test of one design degree of freedom on the smooth host
genus. The generalised (r, c) assembly is a permanent instrument
gain — the programme can now read angle-shaped hosts at
deciding strength — but it decided against the degree of
freedom it was built to test: on this genus the wall's failure
is carried by the shift profile's radial jets at every angle,
and angular redistribution moves the failure without reducing
its deciding balance. BREP and 982's member remain NOT
FTL-legal; no standing moved. No successor is charged by this
phase.
