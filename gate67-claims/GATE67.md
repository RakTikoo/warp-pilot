# GATE-67 REPORT — the formal gate on Phase 668's defended candidate

Charge: ledger entry 1665. Registration:
work/p669_registration.md (SS0–SS11, filed
before deciding computation; judgement calls
J-669-1/2/3 and amendments A-669-1..8 on its
face).

## VERDICT: GATE-67 PASSES

Phase 668's defended candidate — the F2 STEP
family's s = 1 wide-pose object (banked at
phase668/results/p668_defended_candidate.json,
sha256 77fe178fff435332dbe81d1b7f528214b8cf
62e4b7253cb2ac5edebe6bcbc117, polish bank
idx 98; pose (1.0, 29.0, 8.265634783213315,
21.734365216786685); beta = 0.1363) — passes
the formal gate on the extended audit set with
the repaired classifier, a fresh anatomy-seeded
gap map, and the full red-team package. The
v1.57.0 bundle is assembled at
results/bundle_v1.57.0/ for parent
verification. NOTHING IS PUSHED.

## THE DECIDING FIGURES

Gate-scope read (SS2; 690 radii x DIRS162 =
111,780 points per spacing; the five extended
spans + inner [1.0, 4.8) + outer (24.8, 30.0]
bands + anatomy radii):

- Gate-scope worst (float64 arm): **DEC
  +2.09996550204299403e-07 at r =
  27.104878048780503** (h = 0.0375);
  +2.11341650117149277e-07 at h = 0.01875,
  same point. All four channels bind at the
  same radius (NEC/WEC/SEC +2.78269983e-07).
- Legality (661-clause form) at BOTH
  spacings: pass. worst/floor = **960.72**
  (h = 0.0375; floor 2.1858308091013877e-10,
  n_nonsig 21,384) and **3422.09**
  (h = 0.01875) against the bar 3.0; Type-I
  fraction 1.0 over the significant set
  (90,396 points); shell sampled NEC min
  +1.2889114500132577e-07.
- Second path (audit4): worst +2.11732994e-07
  (DEC), Type-I fraction over significant
  points 1.0, sign agreement with wa.
- The extension spans held no deeper bottom:
  span_R2 min +7.1088e-05 (SEC), span_R4 DEC
  +4.1341e-05, span_highr DEC +4.7305e-06,
  span_node6 SEC +5.3772e-06, span_node20
  +7.4254e-05. 663's warning (its test object
  hid its deepest bottom in R2) does not
  bite this candidate.
- Dense continuum read (EC-669-1, 668's own
  path): Tier M +1.983661020217134e-07,
  classification CONTINUUM-LEGAL, reproduced
  at diff 0.0.

Gap map (SS3; 38 starts — every band x
channel Type-I argmin + the anatomy seeds at
r = 27.0 / 29.0 / 3.0 / 2.5 / 3.25 and the
dense-worst point): the deepest SIGNIFICANT
Type-I polished bottom is **+6.896234812960969e-05**
(the span_node20 starts, r = 16.156) — no
deeper basin anywhere. Every vacuum start
bottomed at nonsignificant noise (recorded
with scales; deepest −9.12e-10, outer tail).

Red team R1 (SS6; LHS 1,000 + 80 polishes,
14,366 evaluations of the 35,000 cap):
**breaks 0; confirmed significant
non-Type-I points 0.** Every objective's
deepest endpoint sits at the ~1e-10
tail-vacuum scale. The hunt's deepest
endpoint, re-read symbolically at 50 digits
(panel MP8), has DEC +1.780089e-10 — the
float64 −9.3e-10 there was FD noise.

## THE 50-DIGIT PANEL (SS4)

Symbolic That (SS5(ii) formulas) evaluated
in mpmath at 50 digits, margins ONLY by the
repaired classifier:

- MP1 = MP2 (SS2 DEC/SEC argmin point,
  r = 27.104878048780503): mp DEC
  **+2.117861e-07**, NEC/WEC/SEC
  +2.805145e-07 family, Type-I — CONCURS
  (pair discrepancy 2.297e-09, wa's FD
  truncation; the margin exceeds it 92x).
- MP4 (dense-worst point, r = 27.136): mp
  DEC **+1.984295e-07** — the candidate's
  tightest margin, confirmed positive at
  50 digits. CONCURS.
- MP3 (gap-map bottom, r = 16.156): mp DEC
  +6.895991e-05. CONCURS.
- MP7 (r = 3.0, the floor-pricing shell's
  median direction): mp DEC +1.139250e-08.
  CONCURS.
- MP5 (r = 29.0 x DIRS162[68]): the
  repaired classifier RAISED
  (ZeroDivisionError — an exactly-degenerate
  root pair inside a larger near-degenerate
  cluster defeats its per-root projector;
  an instrument hole, recorded in R4).
  Coverage point; its float64 reads stand.
- MP6 (r = 29.0, +x) and MP8 (R1's deepest
  endpoint): UNDECIDED AT GATE PRECISION
  (registered category; tail-vacuum points,
  margins ~1e-10 within the pair discrepancy;
  MP6 mp DEC −1.021542e-10, MP8 +1.780089e-10).
  Not deciding.
- Formula float64 vs mp at the panel
  points: worst 1.566e-19 (band 1e-9) —
  the two precisions of the symbolic path
  agree; every mp-vs-wa gap is wa's FD
  truncation.

## R2 — THE SYMBOLIC THIRD PATH (SS5)

(i) The margin reduction: PASS — the
charpoly of eta.That factorises as
(lambda + rho)(lambda − p1)(lambda − p2)
(lambda − p3) and the repaired
classifier's formulas are exactly the
Hawking–Ellis Type-I conditions (400
rational witnesses).
(ii) The ansatz derivation: the Einstein
tensor of the F2 ansatz computed in
Cartesian coordinates with the inverse
supplied in closed form and VERIFIED
(g . g^-1 = I symbolically); the Eulerian
That extracted as formulas in the point,
beta, and the profiles' values and
first/second r-derivatives. Float64
agreement check at 20 significant SS2
points: 19 of 20 within the registered
5e-9 band; the four channels at the
single r = 4.800 point read 5.354e-09 —
the discrimination read attributes the
gap to wa's second-order truncation at
the shell edge (formula vs audit4 =
1.774e-10; wa vs audit4 = 5.265e-09), and
amendment A-669-7's recalibrated band is
met at all 20 points (deciding points
r ~ 27 read ~1.1e-09).
(iii) The static identities: PASS —
G^t_t = −2m'/r^2 identically; G^r_r = 0
under the construction's a' relation
(the TOV relation at p_r = 0); G^theta_theta
= 8 pi r rho a'/2 — the builder's
exact_static_T spectrum {−rho, 0,
r rho a'/2, r rho a'/2} is the symbolic
one.

## R3 — OBSERVER COMPLETENESS (SS7)

(a) Type-I fraction 1.0 over the
significant gate-scope set at both
spacings, and over R1's confirmed
endpoints. (b) The repaired classifier's
repair_diag shows exactly one timelike
root and no null roots at every
classified panel point (MP5: the raise,
recorded). (c) Sampled-NEC completeness
in its corrected form (A-669-8): the
sampled sequence converges with
direction count, signs agree with the
eigenvalue margins at all 8 points, and
the ratio sampled/analytic lies in
(0, 1] — 0.463 at the deciding point
(the eigenframe boost factor where
T_0i != 0; the sampled NEC is an exact
sign test, never a value). (d) The
reduction statement is assembled in
results/p669_r3.json.

## R4 — THE APPENDIX (SS8)

results/p669_R4_appendix.md, carried into
the bundle: existence layer only
(formation, motion/stability, causality
NOT addressed); finite coverage and the
significance-set statement; the metric is
the float64 spline table; the y[0] flat
direction; no matter model exhibited;
beta = 0.1363 subluminal; the mass
parameter (M_target 6.11288573784887775;
built M 6.112885737848832); the coverage
notes (MP5 raise, MP6/MP8 undecided,
the sampled-NEC factor, the band
recalibration, the audit-set dependence
of the floor ratio).

## ENTRY CONTROLS

EC-669-1 PASS (candidate sha256 match;
668's deciding figures reproduced at
diff 0.0: dense Tier M, both audit
ratios, legal_full_common_bars True).
EC-669-2 PASS (663's unpatched-reproduction
control in its registered form: 721
fields, 0 diffs). EC-669-3 PASS (663's
CB-1..CB-5 classifier controls incl.
teeth). EC-669-4 PASS (span reader
reproduces full_audit's per-h minima at
diff 0.0, after A-669-2). EC-669-5 PASS
(dry run of the full SS2+SS3 procedure
on 664's parent object; schema complete;
that object reads legal at gate scope,
worst +2.64479636682020023e-07).

## SS9 SCORECARD

(a) controls: PASS. (b) gate-scope worst
= min(+2.09996550204299403e-07,
+6.896234812960969e-05, R1: no negative
confirmed endpoint) >= 0: PASS.
(c) defended at gate scope (legality both
spacings ^ dense CONTINUUM-LEGAL): PASS.
(d) panel concurs at every deciding point
(MP1–MP4; MP6/MP8 undecided in the
registered non-deciding category, MP5's
raise at a coverage point): PASS.
(e) R1 no confirmed break, no confirmed
significant non-Type-I point: PASS.
(f) R2 closes (arms (i)/(iii) pass;
(ii) under A-669-6/A-669-7; panel
two-precision agreement 1.566e-19) and
R3's record holds (under A-669-8): PASS.
(g) R4 appendix written: PASS.
Machine record: results/p669_verdict.json.

## JUDGEMENT CALLS, AMENDMENTS, INCIDENTS
(flagged for parent ratification)

- J-669-1: Gate-67 for this candidate is
  the gate's scope and standards
  instantiated on the candidate's own
  instrument family (the 599-lineage
  confirm_gate67 cannot consume an F2
  object; its machinery is controlled in
  registered form by EC-669-2/3).
- J-669-2: "defended at gate scope" in
  F2 form = the 661-clause legality block
  on the gate-scope set at both spacings
  ^ the dense CONTINUUM-LEGAL class.
- J-669-3: gate radial coverage = the
  five extended spans + inner/outer
  completion bands + anatomy radii
  (690 radii, 111,780 points).
- A-669-1 / A-669-4: radii-count
  corrections (689 → 691 → 690; the
  anatomy radius 2.75 already lies on
  the inner grid). Set definition
  unchanged.
- A-669-2: diff-0.0 controls feed the
  reader the control set's exact point
  array in the instrument's own order
  (batched FD reads are chunk/order
  sensitive at ~1e-14). Run 1 preserved.
- A-669-3: SS3/SS6 bottoms and breaks
  count only at SIGNIFICANT endpoints
  (the instrument's own significance
  definition); nonsignificant endpoints
  recorded with their scales. Grounds:
  vacuum margins vanish identically and
  a minimising polish always finds the
  ~1e-13 FD floor there.
- A-669-5: the panel extraction control
  bound corrected (1e-25 unachievable
  against a float64 comparison; the
  control as run records the deviation
  per point — all <= 1e-13 scale).
- A-669-6: the panel's mp evaluation
  factored at the Ricci stage (the
  contracted That forms, ~1e7+ nodes,
  defeated lambdify/cse/together on
  this VM); algebraically identical.
- A-669-7: the SS5(ii)(a) band
  recalibrated per point against the
  FD paths' own disagreement
  (|formula − wa| <= max(5e-9,
  2|wa − audit4|) ^ |formula − audit4|
  <= 5e-9); original band and its
  single-point exceedance preserved.
- A-669-8: SS7(c)'s subset-property
  premise corrected (sampled = kappa x
  analytic, kappa the eigenframe boost
  factor in (0, 1]); the corrected
  completeness form (convergence + sign
  agreement + ratio in (0, 1]) holds at
  all 8 points. The sampled NEC was
  only ever used as a sign test by the
  lineage's legality clauses.
- I-669-1: service restart killed the
  first gap-map run (21/38 starts) and
  the first float64 check; logs
  preserved; both relaunched.
- I-669-2: the contracted That forms
  defeated the direct evaluation routes
  (lambdify run died silently —
  presumed OOM under fleet memory
  pressure; cse/together probes did not
  finish); the Ricci-substitution route
  (A-669-6) replaced them.
- I-669-3: service restart killed the
  substitution check at 18/20 points;
  the check was made incremental
  (per-point banking) and completed.
- I-669-4: service restart killed the
  panel eval after MP1–MP3 (banked
  incrementally; resumed at MP4). Panel
  run history also includes: run 1
  (exact Rational coordinates)
  abandoned at 16 min with no point
  (coefficient swell; replaced by
  Float(55) inputs, exact for float64
  values); run 2 died on a type bug
  (nested list passed to
  margins_mp_repaired; fixed to
  mp.matrix); the MP5 classifier raise
  (ZeroDivisionError) is recorded as an
  instrument finding, with the panel
  eval hardened to record raises rather
  than die on them.
- The SS9(d) reading: "deciding points"
  are the gate's minima (MP1–MP4);
  points the registration itself
  defines as not deciding (within the
  pair discrepancy scale) and coverage
  points do not carry the clause. MP7
  concurs in any case.

## BUDGET

Fence 48 h from EC-669-1's launch
(unix 1796519876); the gate completed
in ~5.6 h of fence wall (to unix
1796539872) including all restarts
and re-runs. Registered budgets: SS2
2 spacings x 2 paths (used); SS3 38 of
64 polishes; SS4 8 of 12 panel points;
SS5 within its 6 h sub-budget in
aggregate wall across attempts (the
derivation itself 374 s + 78 s; the
evaluation attempts and restarts are
itemised under I-669-2/3/4); SS6 14,366
of 35,000 evaluations, 80 of 400
polishes, wall 1,034 s of 3 h; full
audits 2 of 4 (EC-669-1's + the dry
run's subject read is the dry run's
own). VM only; the pool was not used.

## THREE GOALS

GOAL 1 (FTL): the programme has its
first gate-verified complete
configuration — a constructed geometry
whose total stress satisfies all four
energy conditions pointwise at gate
scope, at the wide pose, defended under
the full red-team package. This is the
ladder's layer 1 (existence) only:
formation, motion/stability and
causality are unaddressed (R4), and the
configuration is subluminal
(beta = 0.1363). No FTL claim.
GOAL 2 (wormhole): untouched by this
gate; no read taken.
GOAL 3 (subluminal record): no record
read taken; the record figure
(0.194921875c) is unchanged. This gate
used the record's step family as a
construction, at its own pose and
speed.

DESK: NO DATA CONTACT
