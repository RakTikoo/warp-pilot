# Phase 981 — THE REPRESENTATION HYGIENE SURVEY

## THE VERDICT: H1 — THE STANDINGS ARE REPRESENTATION-CLEAN

All three standing objects — 943's terminal member, 969's
banked variant (the standing member), and the composed state
— are class (a), REPRESENTATION-NATIVE, on builder-code
evidence: their states are defined by grid constructions
from banked parameter lists, there is no closed-form profile
spec anywhere in their build ancestry for a spline to
mis-render, and the deciding reads read the carried state's
own derivatives — the same objects the design campaigns
optimised against. 980's disease (a closed-form bump spec
whose analytic derivatives the builder computed and
discarded, build962) is absent from the lineage: a grep for
the sampling pattern (`writes_eval` / `_bump(`) over all
twelve lineage work directories returns nothing.

The fresh spot controls confirm it at both levels. At the
jets level, an independent evaluation route (global-
coordinate binomial expansion of the carriers' PPoly
coefficients in mpmath at dps=80 — a different polynomial
basis from both scipy's and p900's local Horner) reproduces
all nine jets at every sampled radius of every object to a
worst scaled diff of 3.8e-16 (bars were 1e-11 / 1e-10 /
1e-8). At the decision level, an independent pipeline (own
chain-rule and Einstein transcription, margins from mp
eigenvalues) reproduces the banked decided counts at 38 of
42 sampled (radius, scope) pairs exactly, and at the
remaining 4 — two dust-band radii of 943's member — the
registered arbitration (same-path mp adjudication) agrees
with the BANKED counts in all four, and the differences are
fully accounted for as the sign of an exactly-cancelling
SEC combination, route residue at 15 orders below the local
eigenvalue scale (Section 5, named direction-by-direction
in the banked record p981_diag3.json). No banked deciding
read moves.

One standing caveat, stated plainly in Section 5: the
dust-band direction counts at those two radii are decided
by margins that vanish in exact arithmetic; the banked
counts are the deciding route's residues, stable under the
governing convention (965's uniform form through the
deciding route, reproduced exactly at every control) but
not invariant under an independent evaluation route. The
totals 885 / 957 stand as banked — they are, by the
programme's own registered form, properties of the state
read through that convention.

Registration: work/p981_registration.md (E-981-1..7).
Spend: 0 audits / 3,380 screens / 1,642 refined — inside
caps (30 / 30,000 / 3,000). NO ledger append.

## 1. The class determinations (E-981-1), from builder code

Class (b)'s reference instance, for contrast: in
phase962/work/p962_lib.py, `write_eval` returns the closed
form's (value, d1, d2) of P(x)·B̃(x/w); `build962` calls
`writes_eval(...)` and uses ONLY the values
(`dv, _1, _2 = writes_eval(...)`), then sets the carriers
to CubicSplines of grid values. The spec exists
independently; its derivatives are discarded; the reads
read the interpolant. That is the disease. None of the
three standing objects has this structure:

O1 — 943's terminal member (build form
p940-terminal-composition-pb). The foundation is
phase752/work/p752_family.py + p752_lib.py: `build_host(y)`
builds GradedProcaccia16P on a builder grid (dr = 2.5e-4;
construction grid 2.5e-5 with inserted knots); the family
header states the registered numerical scheme IS the family
definition. The mass profile is built by spline
antiderivative + cumulative-trapezoid/Hermite stages on
grid values, with ρ0 set by the grid-integrated mass; every
carrier (_rho_constr, _m, _ap, _a, _S, _rho) is a
CubicSpline of grid data. `apply_shelf` computes the shelf
write pointwise ON the builder grid (S_new = Sg + (L*−Sg)·w
on grid points, shelf values snapped to L* exactly, presnap
deviation > 1e-12 raises) and installs it as a CubicSpline
of those grid values; `_shelf_deriv_analytic` exists only
as an integrity check and is defined recursively over the
base spline — there is no closed-form profile behind it.
The descendant applies actually executed for this state
(apply_shelf911, apply_shelf932B, apply_bothPB,
apply_both942 and the 942 zone forms) are all in the same
grid-value form (grep evidence above). The design
parameters ARE the banked record (z, pieces, shelf tuples;
p940_lib.state_comp940 / state_from_lists940), and
`build940` rebuilds deterministically from them. → (a).

O2 — 969's banked variant (build form
p968-deviation-slaving-mr). phase968/work/p968_lib.py:
`build968(state) = repair_builder(build940(state))` with
`state968()` = the 943 state with z[0] := 0.0. The repair
is surgery ON the built carriers: _m PPoly coefficients
zeroed on intervals entirely below R_in (intervals above
bit-identical); _a replaced by the deviation carrier — a
CubicSpline on the builder grid of dev = ∫a1s, where a1s is
the slaving field of the REPAIRED _m carrier itself. The
one analytic relation in the build (the slaving pair
(a1s, a2s), p968_lib.slaving_jets, computed from the
carried (mv, m1, m2)) was verified by 968's own controls:
the carried a2 tracks the slaving a2 to ≤ 1e-16 across the
edge, and the comparison-class entry controls landed at
Δa1 1.14e-11 / Δa2 8.87e-9 (bars 2e-10 / 1e-7). The
repaired carriers are the state; the state lists are the
banked record (p969_member_carried.json). → (a).

O3 — the composed state. phase971/work/p971_driver.py
stage_comp: builder = repair_builder(build950(lists)),
lists = 950's banked comp lists with z[0] := 0.0 (banked
as p971_composed_state.json). phase950/work/p950_lib.py is
the same lineage form (imports the p940/p942/p938/p939
libs; build950/build950_full route the zone writes through
apply_both942 / apply_bothPB verbatim); the three writes
are shelf spec tuples carried in the lists (bl_pb, br_pb,
cf_pb keys), transplanted list-to-list. No closed-form
profile is sampled anywhere in the route. → (a).

## 2. Entry controls (E-981-2, REPRODUCTION class)

Same code paths as the banked values; all pass.
(i) State identity, NaN-aware canon (943's form):
O1 state_comp940() canon-equal to p943_member_carried's
banked state — TRUE. O2 state968() canon-equal to
p969_member_carried's banked state — TRUE. O3's builder
input is the banked lists file itself.
(ii) f64 screen reproduction (X2.scan_radii, the deciding
route) at every sampled radius: O3 reproduces
p974_recount's rows EXACTLY (f64 counts and all min_*
margins at diff 0.0; the only skipped radius is
4.6856185899, the refined-lattice F8 abscissa, which is
not a recount-row radius — its banked target is 974's F8
record, used in Section 4). O2 reproduces p968_recount's
f64 counts at every sampled radius. O1 reproduces
p961_stage0b_recount's per-radius f64 counts at every bad
radius and reads 0 at every sampled clean radius — no
violations.

Standing cross-checks on file, cited per the brief:
965's entry controls at diff 0.0 (the doorway discriminant
at 4.2906185899 dir 0 β=1 reproducing 961's
−3.0900938568023586e-05 exactly; the lineage monitor Tier M
reproducing 945's +2.1587227421150733e-07 gate /
+8.315388894943352e-08 β1 exactly) and its verification of
961's recount by 22 fresh exact re-reads + 2 deep spot
reads, all matching; 945's β1 legality block PASS in the
standing form at both spacings with raw second-path sign
agreement True and Type-I fraction exactly 1.0; 943's
nineteen entry checks (E-943-2) all true with state
recovery canon-equal; 971's entry controls (state canon,
Tier M diff 0.0, scan reproduction, spot adjudications
26/26 at four radii) and its control (a) — the transplant
route reproduces build968's (m, S) jets at diff 0.0 and
(a) jets within bars; 974's entry battery reproducing the
composed state's first-radius jets vs the member at
8.894e-35. This phase's controls are consistent with all
of them and add the independent-route leg they did not
have.

## 3. C-JETS (E-981-3): the jets are path-independent

Registered sample (E-981-5): O1 26 radii, O2 21, O3 18 —
the near-sign-change sets from the governing records, the
thinnest-margin radii, the named radii (the corrected
exposure six, the dust five, the deep spots, the C3 foot
radius 1.0009739290, the F8 radius 4.6856185899,
12.5656185899, the doorway anatomy radius 4.2906185899),
bad-set neighbours, and a 7-point spread over the 1,627.
Independent route: global-coordinate binomial expansion,
dps=80 (work/p981_lib.py). Worst scaled diffs vs the scipy
deciding route, over all nine jets at all sampled radii:
O1 — values 1.42e-16, d1 1.29e-16, d2 1.79e-16.
O2 — values 1.47e-16, d1 5.55e-17, d2 3.72e-16.
O3 — values 1.47e-16, d1 5.55e-17, d2 0.0.
Zero breaches of the registered bars (1e-11 / 1e-10 /
1e-8) — the diffs sit at the two routes' mutual f64
rounding floor, five orders inside the tightest bar. The
carried polynomials are the same polynomials under both
evaluation paths; there is no second object for the reads
to have been about.

## 4. C-DECIDE (E-981-4): decided counts

Independent pipeline (work/p981_lib.py: own transcription
of the chain rule and Einstein algebra, adapted frame,
Type-I from the mp eigen-decomposition of η·That at
tol = scale·1e-30, margins from the mp eigenvalues),
dps=50, over DIRS26. Subsets: O1 8 radii, O2 7, O3 6 —
42 (radius, scope) pairs, 40 with banked targets.

Matches: 38 of 40. Named agreements of weight: the F8
radius 4.6856185899 on the composed state at β1 — 26,
all non-Type-I, exactly 974's F8 record; the pit-family
radius 4.6856185899 on the variant — 26 at both scopes
(a fresh consistent datum; no recount row exists at that
refined abscissa); the C3 foot radius 1.0009739290 on the
variant — 0 at both scopes; the doorway radius
4.2906185899 — 26 at both scopes on both O1 and O2; the
corrected radius 2.6406185899 — 0 at both scopes on O1
and O2; the composed state's thinnest rows (0.8656185899,
0.8906185899, 12.5656185899) — 0 everywhere; 4.6906185899
on the composed state — 21 gate / 26 β1, exactly the
recount rows. Positive controls: same-path adjudication
at the first two subset radii of each object agrees with
both routes at all 12 (radius, scope) pairs.

The 4 non-matching pairs are the subject of Section 5.
At two further pairs (O2 and O3 at 4.6856185899 gate) no
banked per-radius target exists; the independent counts
(26, 26) are banked in p981_stage2.json as fresh data.

## 5. The dust-band finding: route residue at an
##    exactly-cancelling margin (named, with mechanism)

The four non-matching pairs are all on O1 (943's member),
at two dust-band radii (r ∈ (1.9, 2.9), the 966 tail-switch
footprint band):
  r = 1.950973929: gate — independent 14, banked 11;
                   β1 — independent 18, banked 10.
  r = 2.3656185899: gate — independent 16, banked 9;
                   β1 — independent 11, banked 14.
Arbitration (registered rule): the same-path mp
adjudication (X2.adjudicate_radius, the deciding route)
reproduces the BANKED counts at all four pairs (11, 10,
9, 14). The banked reads do not move.

Mechanism, established direction-by-direction (banked:
results/p981_diag3.json — every differing direction at all
four pairs, no exceptions): both routes agree the points
are Type-I; both routes' That matrices agree to ~1e-30
absolute (eigenvalues identical to all printed digits);
NEC/WEC/DEC agree in value and sign everywhere (NEC
1.063e-229 at 1.950973929, 4.78e-16 at 2.3656185899, both
routes). The ONLY differing quantity is the SEC margin,
which at these points is an exact-cancellation residue:
the state there is a flat shelf interior to carrier
precision (a1 = a2 = 0, s1 = s2 = 0, S = 1 exactly, m a
1e-15–1e-232 residue), so SEC's trace combination
rho + p1 + p2 + p3 vanishes in exact arithmetic, and each
route's rounding lands its residue on its own side of
zero — deciding route: −3.9e-31 / −2.7e-245 scale;
independent route: +9.5e-66 / +6.3e-279; wa margins on the
f64 rounding of the independent That: +2.0e-31 (a third
landing). The residues sit ~15 orders below the local
eigenvalue scale. Flips run in both directions (at β1,
1.950973929: 16 differing directions, net +8), which is
the signature of residue, not of a systematic difference.

Classification under the registration: ROUTE ARITHMETIC
at the decision scale (E-981-4, first branch) — the
radii's entire margin content lies far inside the
registered 1e-6 envelope, and C-JETS has already
established the jets are one polynomial's jets. This is
not 980's disease and not a representation move: no
derivative differs, no spec was mis-rendered; what
differs is the sign of a quantity that is zero.

The standing caveat the parent should hold: the decided
counts at dust-band radii of 943's member (and, by
inheritance, the dust-band contributions counted inside
the 969 variant's and composed state's totals where the
same radii carry the same flat-interior structure) are
convention-bound in this precise sense — exact under
965's uniform form through the deciding route, which is
the programme's registered convention and reproduces at
every control on file, but not invariant under an
independent evaluation route at radii whose margins
cancel identically. Any future restatement of the totals
should carry the convention's name, as 965's form already
does. (The variant's and composed state's sampled
dust-band radii in this survey — their samples' bad-set
neighbours and named radii — matched exactly; the
residue sensitivity was exhibited only where it was
looked for hardest, on the member's two worst radii.)

## 6. The HD-line status list (E-981-6)

Verified against each phase's own memo:
- 954's MC areal-sector doorway jet pass (min D3(1)
  +9.83e-4, worst EC margin +0.1036, Type-I everywhere)
  and HD dilaton doorway jet pass (min D3(1) +3.559,
  worst EC margin +0.00232, Type-I everywhere):
  STAND — pointwise jet algebra; the jets are posed
  directly at the design point (host jets + the sector's
  analytic response), no spline assembly of a written
  profile intervenes. Representation status: native.
- 972's mechanism results — the σ0 similarity law (EC
  margins scale by exactly e^{−2Δσ0}; measured ratio
  0.3812045893182714 vs expected 0.3812045893182711),
  the Tier A0 strict-form obstruction, the Tier A2
  σ-alone insufficiency, the drift anatomy: STAND —
  jet-map algebra, statements about the map evaluated on
  posed jets. Representation status: native.
- 972's Tier B zone read (doorway zone decided 0 at β1
  on the full-jet assembly): SUPERSEDED per entry 2037 —
  the assembly was build962's spline form; 980's analytic
  recount of the verbatim-ported spec reads the doorway
  at 78/78, the host's own settled debt.
- 962's D2 verdict: stands as a verdict ON the spline
  construction it built (its sample-exact banked spec
  reads 0/0 on its own sample grid through that form);
  it is not a read of the closed-form spec, and 976/978/
  979's sequels are recorded on their own terms.
- 973's "doorway carries at member level" and 977's
  "every zone carries": WITHDRAWN (entry 2037) as
  spline-rendering artefacts. 977's instrument repair
  (the mp.polyroots maxsteps call-site constant) stands
  as an instrument fact, not a state read.
- 980's analytic form itself: validated (EC-A route
  faithfulness diff 0.0; it cured the hairline guard
  radius 2.6406185899, which reads 0 bad at both scopes
  on its true analytic jet — consistent with this
  phase's independent read of 0 at that radius on both
  standing objects that carry it). The HD class is not
  bounded; the bound is on the 973 spec in spline form.
  The native-analytic redesign is Phase 982's charge and
  is untouched by this survey.

## 7. What this verdict does and does not say

H1 is a statement about representation, decided by a spot
control, not a recount: the standing objects are what
their deciding reads are about, the reads reproduce
through the deciding route exactly, and an independent
route to the same polynomials agrees at the jets level
everywhere and at the decision level everywhere except
the named exact-cancellation residues of Section 5. It
does not re-derive the totals (885 / 957; 255 / 260;
73 / 78), does not touch 982's charge, and does not
relax any standing caveat on those totals — in
particular the Section 5 convention note now attaches to
the dust-band content of the member's totals. No
standing read moves; nothing is owed a correction.

Deliverables: results/p981_memo.md (this file),
results/p981_verdict.json; working records
results/p981_stage1.json, results/p981_stage2.json,
results/p981_diag3.json, results/p981_spend.json.
Registration: work/p981_registration.md. NO ledger
append (absolute) — this verdict reaches the ledger only
through the parent.
