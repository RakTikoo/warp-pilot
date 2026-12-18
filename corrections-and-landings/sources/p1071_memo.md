# Phase 1071 — THE BRANCH SCAN: memo
## Verdict: B1 — near-singular branch structure found at the anomaly addresses (see p1071_verdict.md)

## 1. The pose

The charge's two anomalies live at β = 1.0 in covering-jet space
(1053's validity collapse at ZONE-D / ZONE-G; 1056 A2's veering
at ZONE-G), and the covering writes exist only on 982's β = 1
member — so the scan was posed on the family that contains the
addresses (registration §2): the ZONE-G ray x(t) = t·X_BEST
(14 t values), the off-ray states X_TERM and X_1065, and ZONE-D
at jets-0 and X_BEST_D. The operator is the analytic Jacobian
of the smooth (un-hinged) residual map F of 1056's construction
system (leg rows + point rows; D3n rows for non-Type-I points;
guard rows and the hinge excluded, registration §3), computed
by 1056's AD chain — FD nowhere in the scan.

## 2. Stage 0 — controls and verification

- EC-A (production maxima): PASS, diff 0.0.
- EC-B (true read at X_BEST): PASS — floor_proper −inf,
  4 undefined legs, floor_D_finite −4.854131058357666e-10,
  floor_m_finite −0.7271690664541441.
- EC-C (true read at jets-0, ZONE-G): PASS — 10 undefined
  legs, floor_D_finite −1.139584316949514e-21.
- EC-D (true read at jets-0, ZONE-D): PASS — floor_proper
  −1.4559023672740583, 0 undefined, floor_m_finite
  −0.37299550473583537.
- EC-F (true read at X_1065; ran, headroom 357 ≥ 300): PASS —
  0 undefined, floor_proper −1.1818589409791715,
  floor_D_finite −9.016580530224403e-09.
- EC-E (spend plumbing): PASS — all five foreign spend files
  (1053/1056/1061/1064/1065) are md5-identical to their
  stage-0-close state after every later stage; run 1's charges
  demonstrably landed in this phase's own file (the
  183-refined increments). The one arithmetic curiosity on
  1056's file (cur 18,941 vs its last mirror 16,134) is
  exactly I-1061-2's historical 2,807, not this phase.
  EC-B..EC-F stand under Amendment A1's split-run form
  (below): logged pass + metered totals, detail dicts not
  persisted — the weakness is on the face of the stage-0
  record.
- V-0: X_BEST_D extracted from the banked spec; exact rebuild
  equality (diff 0.0).
- V-1: this phase's assembly reproduces 1056's baseline floor
  summary at diff 0.0 (both zones); against the independent
  surrogate route the D floors agree to rel 2.5e-13 (ZONE-G)
  / 7.6e-16 (ZONE-D) — V-AD-1-grade.
- V-2 (generic states x_gen = 0.3·u, seed 1071): the AD
  Jacobian verifies against Richardson FD of F's values at
  ZONE-G — 60 live entries, max rel diff 2.93e-05, 100%
  within 1e-3, 0 dead, 0 invalid. The σ_min cross-check is
  reported but is NOT decisive: σ_min(J_AD) = 4.02e8 vs
  σ_min(J_FD) = 1.52e11 — at this conditioning the weak
  direction is below FD's resolution (FD noise on the
  ~1e26-scale entries lifts its apparent σ_min); the
  entrywise check is the verification, as in 1056's V-AD-2.
  Baselines: ZONE-G κ_gen = 1.219e18, σmin_gen = 4.0195e8;
  ZONE-D κ_gen = 5.467e6, σmin_gen = 1537.6.

## 3. The scan profile (σ_min / κ / veering; full spectra in p1071_scan.json)

ZONE-G ray: at every t ≥ 4.88e-04 the operator has rank 12,
σ_max ≈ 4.37e13 (constant), σ_min rising monotonically
545 → 12,459 and κ falling 8.0e10 → 3.5e9 as t goes
4.88e-04 → 2. X_1065 sits on the ray's trend (σ_min 10,801,
κ 2.40e9). X_TERM is the best-conditioned state scanned
(σ_min 4.20e13; veer 4) — 1064/1065's two regions differ at
operator level exactly as they differ in classification.
The generic states veer 0. ZONE-D: jets-0 σ_min 68.70,
σ_max 1.533e11, κ 2.231e9 (408× its generic baseline);
X_BEST_D σ_min 448.9, κ 2.417e8 (44×).

The single exact singularity on the whole scan is the ray's
endpoint: **t = 0 (ZONE-G jets-0), σ_min = 0.0, κ = ∞.**

## 4. The jets-0 anatomy (the deciding reads)

Diagnostics (charged, mirrored; p1071_diag*.json):

- rank(J) = 9 of 12 at ZONE-G jets-0. The null space is
  EXACTLY columns {0, 1, 2} — the σ covering-jet triplet:
  every one of the 187 rows has identically zero gradient
  w.r.t. all three σ jets. No zero rows. Block σ_min:
  leg 6.0e-18, mm 0.0, D3n 0.0. At t = 1 the same operator
  has rank 12, no zero columns (leg block σ_min 1.16e-07 —
  the certificate block stays near-degenerate even there;
  mm block σ_min 4,663).
- Is the zero an AD defect? Ruled out by the value route.
  The full-norm response (diag2) is cusp-dominated in every
  direction and discriminates nothing (recorded as such).
  Block-restricted (diag3): the LEG rows respond
  quadratically in both tested directions (σ-j2 and da-j2);
  the MM rows respond LINEARLY one-sided in both.
  Signed ±h (diag4): along σ-j2 at the attaining mm row
  (r = 2.655, θ = π/2), Δq(+1e-4) = −1.5128e7 and
  Δq(−1e-4) = −7.5626e6 — BOTH NEGATIVE, arms in exact
  2:1 ratio (the same at ±1e-5); da-j2 shows the same even
  form (−1.1119e8 / −5.5575e7). The min-margin function has
  a downward CUSP at jets-0 along both directions: jets-0
  is a kink maximum of the min margin, where the attaining
  eigenvalue branch exchanges. A smooth function with these
  one-sided slopes cannot have derivative zero; a cusped
  min-of-branches function has no derivative at the point —
  and the AD chain returns its branch-symmetric value,
  exactly 0 for the σ triplet (the splitting cluster's
  projected block is traceless in that direction). The
  zero column is the analytic signature of the branch
  exchange sitting AT the base state — the operator-level
  form of 1056 A2's veering (whose worked example is the
  same phenomenon one point over: branch derivative
  +11554.73 against a secant of −8.4e-05).
- Consequence, stated plainly: at the gap address the
  successful covering direction (1056's banked state is
  σ-j2-led; 1049's probe corner was σ-led) is EXACTLY the
  direction the linearised coupled operator cannot see at
  jets-0. Every linearised solve at the gap starts blind in
  the direction that works — the measured content behind
  1053's "the best state is jets-0" and 1049's blind
  objective (I-1049-3). The coupling turns on at second
  order / immediately off the origin (rank 12 already at
  t = 4.88e-04).
- ZONE-D jets-0 (the covered address): rank 12, no null
  direction; the anomaly's operator form is the opposite
  one — HYPERSENSITIVITY: σ_max = 1.533e11 (κ 2.231e9,
  grey band at 408× baseline, nearer the B1 bar by the
  registered log-distance rule), the same order and the
  same address as 1053's B-response of ~1e12 per unit.
  30 mm rows at r = 4.62 carry exactly zero gradient (the
  write's support edge |r − c| = width: those points'
  margins are jet-blind to first order); they do not touch
  σ_min (the mm block sets it, 68.70).

## 5. The veering census, honestly

Veering does NOT peak at the singular point: 105 at jets-0
(1056 A2's number, reproduced) against 177 at every ray
state t > 0 and at X_1065, 226/224 at ZONE-D, 4 at X_TERM,
0 at both generic states. The census tracks the Type-I
population near near-vacuum points (111 Type-I at jets-0,
183 along the ray) — it is neighbourhood evidence that the
whole near-member region lives among branch exchanges, not
the mechanism of the t = 0 zero. The verdict does not rest
on it.

## 6. Verdict application (registration §6 bars)

- B1's bar — at an anomaly state, κ ≥ 1e3·κ_gen OR
  σ_min ≤ 1e-3·σmin_gen — is met at ZONE-G jets-0 in its
  strongest possible form: σ_min = 0 exactly (ratio 0),
  κ = ∞, an exact rank deficiency with an identified
  3-dimensional null space, at the address both anomalies
  name. The anti-uniformity clause does not apply: the
  ray's σ_min rises monotonically away from t = 0, which
  is the profile's unique extremum and the registered
  anomaly state. (The ray-wide σ_min ratios against the
  far-off generic baseline, 1e-6…3e-5, are baseline-
  dominated and are NOT part of the verdict's basis.)
- ZONE-D jets-0 corroborates in the grey band (κ prong,
  nearer B1; σ_min prong B2-side at ratio 0.0447) with the
  hypersensitivity form.
- B2 is excluded by the t = 0 rank deficiency. B3 is not
  engaged: the scan and its controls completed.

**B1 stands.** The bifurcation reading of the record's two
anomalies is confirmed at operator level, in two distinct
forms at the two address genera: exact branch degeneracy at
the gap (a branch point of the coupled system at jets-0),
hypersensitivity at the covered address.

## 7. The priced successor (not charged here)

A continuation/bifurcation phase, stage-0 form:
pseudo-arclength branch-following of the coupled solve
system through the jets-0 branch point along the σ-jet
axis — ~6 continuation states from t = 1 through t = −0.5,
J spectrum and branch-resolved margin reads at each, true
certificate reads at 5 states. Deciding question: whether
the construction's solution branch turns or exchanges at
jets-0, and whether the second branch carries covering
states the first cannot reach. Priced at this phase's
measured rates: ≈ 10,000 screens + ≈ 1,200 refined. The
ZONE-D leg is ordinary continuation (no singularity there)
and prices inside the same envelope.

## 8. Incidents

- I-1071-1: run 0 died at import on the X_1065 record key
  (the banked vector lives in p1065_solve.json's
  true_reads, not candidates). Fixed before any charged
  call; no spend.
- I-1071-2: stage-0 run 1 passed EC-A..EC-F, V-0 and V-1,
  then died inside V-2's FD helper on a row-unpack defect
  in this phase's eval_F_fixed, before the stage-0 record
  was dumped (metered at the crash: 392 screens, 826
  refined). Repaired by registration Amendment A1's
  split-run form: the ECs were not re-spent (re-spending
  would have breached the refined cap to re-prove metered
  reproductions); V-1 was re-run for its stored detail.
  The surviving weakness — EC detail dicts unpersisted —
  is disclosed on the stage-0 record's face.
- Methods note: diag2's full-norm response was
  cusp-dominated and discriminated nothing; it was
  superseded by diag3/diag4's block-restricted signed
  reads before any use in the verdict. No deciding read
  rests on diag2.

## 9. Spend

4,236 screens at the scan mirror; final totals
**6,402 / 10,000 screens, 826 / 1,000 refined** — within
caps. One append-only spend log in this phase's own
directory, mirrored after every stage (stage0_run2, scan,
diagnostic, diagnostic2, diagnostic3, diagnostic4).
