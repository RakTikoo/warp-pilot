# Phase 994 — THE GLOBAL REALISATION

Charge: ledger entry 2052 (Intake 54). Registration:
`work/p994_registration.md` (filed before fitting).
Verdict: **G3 INCOMPLETE** — no obstruction found;
the remainder is coverage, one joining clause, and
three residue radii, all priced. Machine-readable
verdict: `p994_verdict.json`. Realised field record:
`p994_field_record.json`. NO ledger append (the
parent writes the entry from this memo).

## 1. The question

990 (S1, entries 2049/2051) proved 982's member's
rest-frame SET is in the Tier-M ordinary-supply
image POINTWISE at 26 radii, with free spacetime
jets. 994 asks the formation question: does ONE
global ordinary field configuration — four radial
C² profiles (φ, ψ, χ, σ) over the whole profile,
ξ = 1/6, m_φ = 0.5, V_ψ ≡ 0, Proca/Dirac in
reserve and never used — reproduce the member's
SET at β = 0, in 916's discipline (deviation bar
3.0e-05 registered before fitting; full realised
audit on the realised field), WITH the supplies'
own field equations and stress-energy conservation
checked on the realised configuration — the clauses
990's scope excluded.

## 2. Entry controls and stage 0 (all PASS)

EC-994-1 (doorway ξ-alone floor
3.3306690738754696e-16) and EC-994-2 (band_left
joint floor 1.965384777667667e-14) reproduced at
diff 0.0 same-path; EC-994-3 (R_NUC mp achiever)
reproduced exactly at 5.991928253378772e-39;
EC-994-4 (jet-instrument identities) passed.
D1: T_req is exactly spherical at β = 0 (16
probes), so the radial reduction is exact.

Two stage-0 findings outgrew the phase:

(a) **The CONS control failed and was repaired.**
The registered conservation instrument read 0.458
on T_req against a 1e-6 control bar. Root cause in
three parts: the correct law is the general
spherical reduction C = p_r′ + (A′/2A)(ρ + p_r) +
2(R′/R)(p_r − p_t) with R′/R = 1/r + C′/(2C) (the
member is not areal in the deep zone); the f64 FD
floor at dust radii is ~1e-1 relative (mp control
validates the formula there); and at the steep
deep radius a real 12.8 discrepancy in exact
arithmetic traced to a FRAME FACTOR — that_mp987's
T_11 equals C × the p980-route p_r, C =
g_tangential at the point (T_00/T_22/T_33 ratios
1.000000000; C = 1 at doorway/band_left/R_NUC).
No banked verdict moves (990's radii have C = 1 or
fat margins; the certificate radii have C = 1).

(b) **The frame factor is the on-axis face of
I-993-1** (amendment A1, entry 2055): the lineage
adapted frames are orthonormal only where γ's
tangential eigenvalue is 1. Applied throughout —
see §6.

## 3. Stage 1 — the fit, and what the failures were

Solves are per-radius (11 radial jets; DEV 3 rows
+ EOM rows), continuation-chained, in the
registered class. The solver history matters
because the early failures looked like physics:

- Frozen-Jacobian and forward-FD solvers (v1–v4)
  produced dev_rel up to 2.7e2 at band_left and
  R_NUC and ~1e-4 plateaus at fat radii. A
  controlled diagnostic (990's achiever χ/σ jets
  frozen, scalars only) returned a 0.70 floor at
  band_left, briefly suggesting a span limit.
- The 990-pattern solve (full 11-jet space, FRESH
  CENTRAL-FD Jacobians at every iteration, 990's
  x_scale) plus a polish call reached, at the
  doorway / band_left / deep radius: dev_rel
  8.4e-14 / 1.6e-14 / 9.5e-14 with every EOM
  ≤ 6.6e-12. **The span was never the obstruction;
  the failures were Jacobian staleness.** The
  production solver (v5: exact φ/ψ eliminations +
  fresh central-FD χ/σ Jacobian; strong tier =
  the 990-pattern solve) followed from this.
- A second artefact: the EOM normalisation
  (sc_fix) carried a +2.0 per-unit-jet floor that
  underweighted the E_σ row by up to ~1e5 at dust
  radii, parking E_σ at ~0.5 of scale at many
  radii. A solution-scale polish pass fixed 8 of
  12 affected records outright (anchor family to
  ≤ 2.7e-15, doorway lat to 2.5e-11, 19.878 and
  22.0 to ≤ 1.7e-8).
- The polish pass's first acceptance rule (max|E|
  only) degraded 3 dust records (DEV 1e-14 →
  1.8e-3…2.9e-1); detected on the log, restored by
  deterministic re-solve (bit-identical values),
  re-polish gated on DEV-at-bar AND E-improvement.
  Banked state is clean. (Incident, on the record.)

**Coverage.** 93 knots banked: the contiguous
prefix r = 0.866…2.016 (70 radii, ascending
production) and the 26 registered radii of 990
(23 further distinct knots: deep, dust band,
doorway ×3, 7.0, 10.25, band_left ×2, 13.75,
15.94, 16.04, cf ×2, 19.878, 22.0, anchor ×3,
30.0). The remaining 1,534 knots were NOT fitted:
measured per-radius costs (v5 1.3k–5.8k screens;
strong tier 12k–21k) exceed the registration's
cost model (~250/radius) by >10×, and full
completion prices at ~4.0M–7.7M screens against
the 400,000 cap. The ascending production stopped
on its own cap-projection guard at 70 radii;
spend was re-aimed at zone-complete coverage (the
26) first. This cost incident — not any physics —
is the binding constraint behind the verdict.

## 4. Stage 2 — deciding reads on the joined profile

Quintic Hermite join of the 93 knots (registered
construction; ψ values gauge 0); all clauses
re-read through the library assembly, independent
of the solver's internal eval:

- **DEV ≤ 3.47e-06 at all 93 knots** (bar 3e-5;
  worst at 30.0; doorway 1.4e-07).
- **EOM-φ, EOM-ψ at bar at all 93.**
- **EOM-σ at bar at 90/93** — §5.
- **CONS fails at 32/93 knots** (ratios
  0.008–1.0). Sector decomposition at the doorway:
  C_total +3.7e3, of which the ξ sector contributes
  +3.9e3 through the interpolant's third-derivative
  roughness (the quintic's p_r′ between steep
  neighbouring knots), χ −1.6e2, σ +1.0, ψ ~0. At
  band_left: total −6.2e-3, ξ −5.7e-3, χ −4.1e-4.
  At each knot every supply's own divergence
  vanishes with its EOM residual (EOMs ~0 at
  knots); the defect lives in the C² join of
  independently chosen branches — a **joining
  problem**, with the registered Picard remedy
  (re-solves carrying the conservation row, priced
  ~160k–480k screens for the 32 knots) unaffordable
  in the remaining cap. At vacuum-edge knots the
  relative normalisation also degenerates (scale_C
  vanishes at the knot while the slope probes the
  neighbourhood) — the stage-0 instrument lesson;
  absolute residuals are in p994_stage2.json.

## 5. Amendment A2 — 996's T2 and the E2 clause

996 (entry 2056) found the MEMBER is not an
equilibrium of the Einstein-dilaton system: its
σ profile violates □σ = 0 at O(1) normalised size
(the narrow writes' σ″, peak 252,089.96 at
r = 4.29135; dispersal ~1e-3 vs transit 31). The
parent directed that 994's realisation must
either impose E2 in the fit or exhibit the live
response carrying R_σ.

994's registration already carried EOM-σ as a
deciding clause (□ of the σ profile in the
σ-wrapped realised geometry — 989's source-free
KK dilaton equation, E2 in substance), and the
fit imposes it at every radius: **branch (a)**.
Outcome: the realised σ is a smooth on-equation
profile (jets O(0.01–0.3)) — at the doorway, the
T2 peak's own neighbourhood, E_σ/scale = 3.5e-08
(stage-2 read; absolute 3.2e-09), with the SET
carried predominantly by ξ and χ. The realisation
does not inherit T2's objection at 90 of 93
solved knots. The 3 exceptions are the residue
dust radii 2.55 / 2.6 / 2.5906185899, where E_σ
stands at 0.60 / 0.57 / 0.083 of its deciding
scale — with absolute residuals 2.7e-09 /
2.8e-10 / 7.1e-13 against a global SET scale of
~5.7. There the f64 conditioning is the named
obstruction (σ jets pinned by DEV through an
Einstein response of ~1e5–1e6 per unit jet while
□σ's local dependence on those jets is weak;
every solver family tried — tiered TRF, strong
TRF, solution-scale polish, block Newton — stalls
at the same wall, while the neighbouring residue
radius 2.655765 satisfies E_σ at 6e-16). Remedy
priced: an mp-precision joint fit at the three
radii (~2k refined each, estimated).

## 6. Amendment A1 — the frame warning (entry 2055)

Applied as directed. Stage 3's Type-I leg is
decided in the TRUE adapted frame: on-axis the
true frame is the lineage frame with tangential
legs rescaled by 1/√C, and that reduction was
verified against phase993's spectrum_mp at three
wrapped probe radii (margins agree ≤ 2.7e-15,
Type-I agrees) before deciding use; flagged radii
were adjudicated through spectrum_mp itself.
Exposed reads flagged for 998: the stage-0
margins-replica diagnostic's Type-I flags
(diagnostic only, no deciding use) and the CONS
control's that_mp987 deep-zone p_r slopes (SET
reads; C-factored as recorded). Phase 998 has
since landed T1 (entry 2057) — no deciding read
moves; the flags stand discharged.

## 7. Stage 3 — the realised audit (β = 0)

965's uniform form on the REALISED SET at the 93
knots, true frame deciding: **debt 0 at 89/93.**
The four exceptions — 2.55, 2.6, 2.655765, 30.0 —
are Type-I with one negative margin each at
residue scale (−1.05e-10, −6.9e-12, −5.6e-11,
−5.4e-12), numerically identical to the target
member's own mp-route margins at the same radii
from stage 0. The realised field inherits the
member's 981-family residues unchanged and adds
no debt of its own; the 981-style caveat (sign is
route-carrying at exact-cancellation radii)
applies verbatim.

## 8. Verdict and remainder

**G3 INCOMPLETE.** The formation question is
answered affirmatively at every radius it was
asked: the four-supply radial class reaches the
member's SET essentially exactly, with the field
equations imposed — E2 included — at 90/93, and
the realised audit is clean outside the member's
own residue family. It is not G1: the fit covers
93 of 1,627 knots, and the conservation clause
fails on the joined profile at 32 of those 93.
It is not G2: no span obstruction and no equation
obstruction exists at any solved radius; both
named hard addresses of the recent record (the
doorway of 996's T2 peak, band_left of 984's
windows) realise cleanly.

Priced remainder (detail in p994_verdict.json):
full knot fit ~4.0M–7.7M screens (cap raise or a
batched assembly — per-eval cost is
builder-overhead-dominated); Picard CONS polish
~160k–480k screens; dust E_σ mp fit ~6k refined
(estimated); stages 2–3 completion ~86k screens +
~600 refined.

Spend (final, within caps): 69/250 audits,
314,740/400,000 screens, 108/20,000 refined.
One spend line (stage1-26, 153,723 screens) was
reconstructed from the killed driver's log after
a VM restart and is labelled as such in
p994_spend.jsonl.

Files: p994_stage0.json (controls + instrument
anatomies), p994_stage1_partial.json (knot jets),
p994_stage2.json (deciding clause reads),
p994_stage3.json (realised audit),
p994_field_record.json (packaged field record),
p994_verdict.json, p994_amendments.md,
p994_spend.jsonl; code under work/ (p994_lib,
p994_stage1/1b, p994_stage1_26, p994_polish,
p994_restore3, p994_hermite, p994_stage2,
p994_stage3).
