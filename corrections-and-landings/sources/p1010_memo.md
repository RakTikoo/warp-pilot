# PHASE 1010 — THE DOORWAY CENTRELINE — MEMO

Charge: ledger entry 2069 (Intake 58). Method: phase
1006's centreline derivation. Target: phase 985's
binding zone, the doorway [4.2, 4.9] on the bare host
(943's terminal member; build982 with the empty
spec — 985's doorway background, bg_fp
205.11708777746577). Scopes: beta in {0, 1}. Floor
F = 1e-08, design target F_T = 5e-08 (985's
registration). NO ledger append. DESK: NO DATA
CONTACT.

## VERDICT: C2 — THE DOORWAY CENTRELINE EXITS

The best consistent write path through the doorway
zone, in 982's native-analytic parameterisation,
verifies at depth

  t* = -1.17799,

against the design target F_T = +5e-08. The pinch is
at r = 4.3750; the active constraint there is the
EC-margin leg at beta = 0 (DEC margin -1.17799 in
direction 13, the SET Type-I with D3n = +0.166; at
beta = 1 the same radius is non-Type-I in direction
0 with min d3n = -5.3e-04). The mp route adjudicates
the pinch point ILLEGAL (Type-I true; nec = wec =
sec = -1.0187, dec = -1.1780). The pointwise depth
at the pinch radius is rho(4.375) >= 134.69, so the
measured consistency cost at the doorway is

  gap >= 135.86 at the pinch (>= 101.18 zone-wide),

in 1006's form (pointwise depth minus consistent
depth). The exit is not a near miss and not a single
point: the best path's verified depth is negative at
ALL 131 evaluation radii (knots + Hermite
midpoints); most of the zone sits at the -1
non-Type-I fold at beta = 1. Three independent
solver chains and a long full-direction confirmation
solve agree on the plateau (section 4).

## 1. FORMULATION (as registered, stage 0)

A jet is x in R^11, x = (da0, da1, da2, dm0, dm1,
dm2, ds1, ds2, dsg0, dsg1, dsg2), an offset from the
bare host's jets at one radius (985's FULL_KEYS
space, posed against the analytic jets through
einstein980's pert mechanism — the evaluation 985's
march used).

The DEPTH at (r, x) is

  c(r, x) = min over beta in {0, 1}, d in the 26
  directions, of min(em_{beta,d}(r, x),
  d3n_{beta,d}(r, x)),

em the deciding EC margin (the wa min EC margin if
the SET is Type-I at (beta, d), else -1), d3n the
normalised discriminant D3/s^4 of the in-plane
block — both through 993's TRUE adapted frame
(p997_lib.read_true_f64; the frame banked as
p998_lib's reference construction). The optimiser
form is em_opt = em if Type-I, else
-1 + min(d3n, 0) (997/1006's form). The island at
level t is I_t(r) = {x : c(r, x) >= t}; rho(r) =
max_x c(r, x) is the pointwise (free) Chebyshev
radius.

Knots: the union of 985's two march radius sets
(C1: 21 radii over [4.2645, 4.3145]; C2: 16 radii
over [4.6645, 4.702]) and a coarse grid 4.2 + 0.025k
to 4.9: K = 66 knots. Verification adds the Hermite
midpoints of every knot interval (131 evaluation
radii).

THE PARAMETERISATION. The analytic write family
(980/982's form) realises a jet table at centres
exactly, and its jet map is exactly affine in the
write coefficients (985's stage-0 identity). A
knot-jet table is therefore the jet field of the
writes' sum iff it is THE JET FIELD OF A FUNCTION:
for each profile p in {a, m, sigma} the triples
(V0, V1, V2), and for S the pair (V1, V2), satisfy
the trapezoid identities

  V1[k+1] - V1[k] = (h_k/2)(V2[k] + V2[k+1]),
  V0[k+1] - V0[k] = (h_k/2)(V1[k] + V1[k+1]),

h_k the local (nonuniform) knot spacing. THE
CONSISTENCY MANIFOLD M is parameterised exactly
(997/1006's integrated parameterisation, nonuniform
form): per profile a/m/sigma, theta carries
(V0[0], V1[0], V2[0..K-1]); for S, (V1[0],
V2[0..K-1]); gamma = L theta by trapezoid
integration; theta in R^{4K+7} = R^271. Consistency
is identical by construction (stage-0 check:
trapezoid identities hold to 1.4e-17 on
build_gamma(theta); fit_theta inverts build_gamma
on consistent tables to 2.9e-14).

SIDE CONDITIONS (Level-1, inherited in form from
997/1006): 985's FULL_BOUNDS pert box; W''' hinges
|V2[k+1] - V2[k]| / h_k <= 1e3 (a/m/sigma), <= 1e4
(S); taper rows at the end knots (weights 3.0 /
0.5) toward the FREE CENTRES at those knots
(registration amendment, section 5: the registered
zero-pert taper target reads depth ~1e-19 at the
zone edges — below the floor — so the target was
set to a floor-feasible jet, the stage-1 free
centre, by the registration's own principle); 985's
target-jet side conditions (Phi in [0.30, 3.90];
2m/r < 0.98) as capped hinge rows.

## 2. THE GOVERNING EQUATIONS

gamma* = argmax over M of min_k c(r_k, gamma_k);
t* its value. At an interior optimum with active
set A(theta) = {(k, beta, d, kind) : value = t*}:

(i) KKT / centring. There exist weights w_i >= 0 on
A, sum_i w_i = 1, with

    sum_{i in A} w_i grad_theta c_i(gamma*) = 0,

gradients pulled back through gamma = L theta.

(ii) Arc form (constant active set A(r)). On any
arc where A(r) is constant, gamma*(r) obeys the
index-1 DAE:
  (a) consistency: V0' = V1, V1' = V2 (a/m/sigma);
      S1' = S2;
  (b) equidistance: c_j(r, gamma*(r)) = t*(r) for
      all j in A(r), hence d/dr c_j = dt*/dr along
      the arc;
  (c) centring: P_{T_M}[ sum_{j in A} w_j(r)
      grad_x c_j ] = 0, w_j >= 0, sum w_j = 1,
      which with (a)-(b) determines gamma*' and
      t*';
  (d) arc boundaries are active-set events: a new
      constraint entering A, or a weight w_j
      reaching 0.
Boundary conditions are the taper rows. This BVP is
the candidate formula for the doorway curve, as
1006's was for the anchor.

(iii) The pinch. Where t* < F_T the centreline
exits: the pinch address, its active constraint,
and the gap rho_min - t* are the verdict's
substance. Apparent pinches are solver-basin
artefacts until a transported/multi-init probe
confirms them (1006's discipline).

## 3. ENTRY CONTROLS (stage 0 — both PASS)

EC-A: 985's banked march perts read through THIS
depth function (bare host, betas {0, 1}, 26 dirs):
r = 4.287: depth 0.00428912; r = 4.297: 122.83;
r = 4.682: 129.98 — all >= F_T = 5e-08. PASS.
EC-B: 982's member at its doorway write centres
through the true frame: r = 4.2906185899: depth
0.00225017; r = 4.300973929: 0.00189563;
r = 4.6906185899: 0.00236395 — all exactly clean
(Type-I everywhere, margins >= 0). PASS.
Parameterisation sanity as in section 1.

## 4. THE RUN

STAGE 1 — the free centreline. rho(r) >= 100 (the
ladder's cap) at EVERY one of the 66 knots; the
recorded centres read deciding depth 131-136 zone-
wide. No knot is below the floor; there are no
shallow knots. The pointwise island at the doorway
is fat everywhere — by nine orders of magnitude
over the design target. (The fat centres are
extreme jets: at 4.375 the free centre is box-
pinned at da2 = +90, dsg2 = -90, dsg0 = -1.5.) The
bare host by contrast reads depth ~1e-19 (d3n leg)
at open radii and -1 to -13.6 inside the clusters.

STAGE 2 — the manifold solves. Epigraph max-min on
M (CentreProblem: hinge residuals on em_opt and
d3n at the knots, 13 directions in the residuals,
plus the box/W'''/taper/anchor/side rows; FD
Jacobian chained through L), targets ascending
from known paths, every rung verified in deciding
form (knots + Hermite midpoints, 26 dirs):
- zero chain (init: the zero path, verified
  -3936.32): -167.03 (t=-100), -3.67 (t=-1),
  -2.91 (t=-1e-3), -1.202 (t=1e-9), -1.17875
  (t=1e-8); gains then fell below the acceptance
  threshold (t=5e-08 rung: -1.17857). Best
  -1.17875, argmin r = 4.3750.
- free chain (init: the lstsq fit of the stage-1
  centreline, fit resid 1.45 scaled, verified
  -3183.07): -111.90 (t=-100); the t=-1 rung did
  not improve. Best -111.90.
- The zero path itself verifies at -3936.32: the
  host is deeply bad at inter-cluster midpoint
  radii the march never audited.

STAGE 3B — confirmation probes (run before the
anatomy, per the discipline):
- Probe A: a LONG solve at t = F_T from the best
  path, max_nfev = 60, with the full 26 deciding
  directions in the residuals: verified -1.17799.
  Gain over the plateau: 0.0008.
- Probe B: a third basin — the constant deep-pert
  path (march@4.297's vector at every knot; fit
  resid 1.368, fitted depth -694.63): -143.25
  (t=-1), no improvement at t=-1e-3. Best -143.23.
Three basins and a long full-direction solve agree:
the consistent depth plateaus at t* ~= -1.178, five
orders of magnitude and a sign below the floor's
design target. The best path on record is probe
A's (results/p1010_centreline_record.json).

STAGE 3 — the pinch anatomy. On the best path:
- pinch address r = 4.3750 (a knot, not only a
  Hermite midpoint — not an interpolation
  artefact), depth -1.17799;
- at beta = 0: binding leg em, direction 13:
  min EC margin -1.17799 with the SET Type-I
  (min d3n = +0.166 at direction 10);
- at beta = 1: the radius is non-Type-I in
  direction 0 (em folded to -1) with min d3n
  = -5.33e-04 at direction 19;
- mp adjudication at (beta = 0, r = 4.375,
  dir 13): Type-I TRUE, legal FALSE — nec = wec =
  sec = -1.01872, dec = -1.17799, D3 = +0.0544,
  D3n = +0.16624, im_over_scale = 0. A genuine EC
  violation on the path, decided by the sound
  route;
- the path's jet at the pinch (da0 -2.19, da2
  -25.7, dm2 +28.7, ds2 +14.8) is interior and
  wholly different from the free centre there —
  the manifold's compromise, not a boundary
  effect;
- the exit is zone-wide: the best path's verified
  depth is negative at all 131 evaluation radii
  (the inter-cluster span 4.32-4.45 sits at
  -0.82..-1.18; the C2 span at -1 with a least-bad
  -0.35 at 4.6573; the least-bad point of the
  whole path is -0.039 at r = 4.875).
- free depth at the pinch radius: rho(4.375) >=
  134.686 (stage-3 ladder from the transported
  centres). GAP: rho(4.375) - t* >= 135.86;
  zone-wide rho_min - t* >= 101.18 (rho_min >= 100
  is the stage-1 ladder cap; recorded centres read
  131-136, so both gaps are conservative).

## 5. INCIDENTS (on the face)

I-1010-1 (stage 1, v1): the first free-solve run
starved scipy's least_squares (max_nfev counted
the 2-point FD evaluations) and recorded two
zone-edge knots at rho ~ 0. Diagnosed as a solver
artefact by direct probe (a transported march pert
reads depth 123.7 at r = 4.2 in deciding form);
stage 1 was rewritten with a batched FD solver and
multi-init ranking, and rerun in full. No v1 number
survives.
I-1010-2 (stage 2, v2): the first manifold run
used an ascending homotopy from t = -2000; at
targets far below the achievable depth the
epigraph rows are inactive and the linear rows
dragged the path to verified depth -3145. The
homotopy was void as posed; v3 ascends in pressure
from known paths with per-rung deciding
verification and an improvement-acceptance rule.
The v2 rung is not used.
I-1010-3 (acceptance rule): the zero chain's late
rungs improved by ~2e-4 per rung; the acceptance
rule was tightened mid-phase to require gain >
max(1e-3, 1% of |current|) for a chain to continue.
Banked rungs were replayed under the new rule on
resume; the stage-2 best is unaffected at the
quoted precision.
I-1010-4 (taper targets): registered amendment —
the taper target at the end knots is the free
centre, not the zero pert (section 1). Reason on
the registration's own principle: a taper target
must itself be a floor-feasible jet; the zero pert
at the zone edges reads depth ~1e-19 < F_T.
I-1010-5 (service restarts): the VM restarted
twice during stages 2/3b; all work is banked per
rung and resumed cleanly; no solve was double-
counted and no banked record was lost.

## 6. WHAT THE BOUND IS, AND IS NOT

The bound is for the registered object: consistent
paths in 982's native-analytic parameterisation of
the doorway write family, on the 66-knot
discretisation of [4.2, 4.9], under the Level-1
side conditions, at scopes beta in {0, 1}, depth
in 1006's joint form. It says: in this form, the
doorway's fat pointwise island (rho >= 100
everywhere) has NO consistent section anywhere
near the floor — the consistency cost at the
doorway is >= ~136 depth units at the pinch, the
largest joining gap the programme has measured
(1006's anchor gap was >= 1.582). The failure is
in the joining layer again, but harder than 985's:
985's bump family could not WRITE the feasible
field (cancelling coefficients); here the field's
own jet field cannot be threaded at all — the
manifold's best section is below zero at every
evaluation radius, not merely below the floor.

It is not a bound on 999's jet-carrying form, on
1009's field-first collocation, or on any enlarged
parameterisation (per-knot width degrees of
freedom, a second S family, denser knots in the
inter-cluster span). Those are the live parallel
attacks; a carry in any of them supersedes this
result for the doorway's design question while
leaving this bound standing for the analytic form.

REOPENING CONDITIONS (any one): (a) 999 or 1009
carries the doorway — the centreline question is
then re-posed in the carrying form; (b) an
enlarged analytic parameterisation (widths as
per-knot unknowns) is registered — priced at
formulation + ~2x the stage-2 spend of this phase
(~160k screens at this phase's rates, over the
150k cap: a cap raise or a reduced knot set is
part of that registration); (c) a KKT/active-set
solution of the section-2 BVP by a route other
than the epigraph solves, if it produces a path
verifying above -1.178.

## 7. SPEND

Final: 0 audits / 79,748 screens / 1 refined —
inside the caps (200 / 150,000 / 20,000); the
certificate governor (15,500) was never engaged
(no carry, no certificate). One append-only spend
ledger: results/p1010_spend.jsonl, mirrored after
every stage. The certificate stage (stage 4) did
not run: the verdict is C2.

## 8. RECORDS

results/p1010_stage0_controls.json — entry
controls EC-A/EC-B + parameterisation sanity.
results/p1010_stage1_free.json — the free
centreline (66 centres, rho brackets, background
depths).
results/p1010_stage2_manifold.json — all manifold
solves (both chains + probes A/B) with thetas,
gammas, verified depths.
results/p1010_stage3_pinch.json — the pinch
anatomy, the mp adjudication, the full depth
profile of the best path.
results/p1010_centreline_record.json — the
centreline record (best path + profile + free
centres + summaries).
results/p1010_spend.jsonl — the spend ledger.
work/p1010_registration.md — the stage-0
registration.
