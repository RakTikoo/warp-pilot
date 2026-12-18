# PHASE 1006 — THE CENTRELINE PROBLEM — MEMO

Charge: ledger entry 2064 (Intake 57). Zone: ANCHOR,
extended span [23.5936, 25.2626] (zone span
[23.6936, 25.1626]); ladder {0, 0.1363, 0.25, 0.5,
0.75, 0.9, 1.0, 1.0625, 1.125, 1.25}; claim rungs
{1.0, 1.0625, 1.25}; floor F = 1e-08, design target
F_T = 5e-08. All deciding reads through 993's TRUE
adapted frame (p998_lib the reference instrument).
NO ledger append (absolute). DESK: NO DATA CONTACT.

## VERDICT: C2 — THE CENTRELINE EXITS

The centreline problem is well-posed and its
governing equations are derived below (the phase's
candidate formula). Its VALUE at the anchor is
negative: the max-min depth over the consistency
manifold is t* <= -1.000 (best achieved, verified),
while the pointwise (off-manifold) Chebyshev radius
is rho(r) >= +0.582 at EVERY radius of the span.
The centreline therefore exits the island: the sets
I_t ∩ M are empty at every level t >= -0.99 that
five solver forms and six initialisations can
reach, and the optimised path touches the
non-Type-I floor from the span's left edge onward
(first floor pair r = 23.5936 at beta = 0.25;
403 of 910 (radius, beta) pairs at the floor;
81 of 91 verified radii depth-negative). The pinch
is not local: it is the manifold constraint itself,
and its size is now a number — rho_min - t* >=
0.582 + 1.000 = 1.582 of normalised depth is what
consistency costs at the anchor. This strengthens
997's D2 from a solver-stall statement to a
statement about the centreline problem's value, at
the same scope: anchor zone only, Level-1 scope
(W''' hinge bounds, the E-997-2g-widened pert box,
the E-997-2c taper rows), the HD build family on
982's member as host, K = 46 discretisation.
Phase 1001's native K = 91 march is the
complementary live attack and was not disturbed.

## 1. THE FORMULATION AND THE GOVERNING EQUATIONS

Definitions (registration §2, restated). A jet is
x ∈ R^11, x = (da0, da1, da2, dm0, dm1, dm2, ds1,
ds2, dsg0, dsg1, dsg2), an offset from 982's member
at one radius. The normalised depth at (r, x) is
c(r, x) = min over beta in the ladder, d in the 26
directions, of min(em_{beta,d}(r, x), d3n_{beta,d}
(r, x)) — em the deciding EC margin (the margin if
the SET is Type-I at (beta, d), else -1), d3n the
dimensionless normalised discriminant D3/s^4, both
through the true adapted frame. This is the
programme's own joint normalisation (997 set
m_target = d_target). The island at level t is
I_t(r) = {x : c(r, x) >= t}; c >= F_T implies
registered feasibility (F_T >> F). The consistency
manifold M is the set of knot-jet tables
gamma ∈ R^{46x11} that are the jets of a function:
parameterised exactly by theta ∈ R^191 (per profile
a/m/sigma: (V0, V1) at knot 0 and V2 at all 46
knots; for S: dS1 at knot 0 and dS2 at all knots),
gamma = L theta by trapezoid integration —
consistency identical at 5.6e-16 (997's
construction, imported unchanged). Side conditions
inherited from 997 Level-1: W''' hinge bounds
(|Delta V2|/h <= 1e3 for a/m/sigma, 1e4 for S), the
widened pert box, and the taper rows (outermost
knots weight 3.0 toward the 991 pool taper jets,
next-to-end 0.5 toward pool PL rows). The
centreline problem: gamma* = argmax over M of
min_k c(r_k, gamma_k); t* its value; rho(r) =
max_x c(r, x) the pointwise Chebyshev radius.

GOVERNING EQUATIONS (registration §3, the
derivation). At an interior optimum with t* > -inf,
let A(theta) be the active set {(k, beta, d, kind):
constraint value = t*}.

(i) KKT / centring. There exist weights w_i >= 0
on A, sum_i w_i = 1, with

    sum_{i in A} w_i grad_theta c_i(gamma*) = 0,

the gradient pulled back through gamma = L theta.
The centreline is the path at which the active
constraints' pulls on the manifold cancel exactly;
generically the active set at a knot is small
(2-4 constraints), so gamma* is locally determined
by finitely many scalar conditions — the object is
a derivation, not a search, wherever it exists.

(ii) Arc form (constant active set A(r)). On any
arc where A(r) is constant, gamma*(r) obeys the
index-1 DAE:
  (a) consistency: V0' = V1, V1' = V2 for a/m/sigma;
      S1' = S2;
  (b) equidistance: c_j(r, gamma*(r)) = t*(r) for
      all j in A(r), hence d/dr c_j = dt*/dr along
      the arc;
  (c) centring: P_{T_M}[ sum_{j in A} w_j(r)
      grad_x c_j ] = 0 with w_j >= 0, sum w_j = 1,
      which with (a)-(b) determines gamma*' and t*';
  (d) arc boundaries are active-set events: a new
      constraint entering A (c_j reaching t* from
      above), or a weight w_j reaching 0.
Boundary conditions are the taper rows. This
ODE/BVP is the phase's candidate "formula for the
curve": a legal configuration, where one exists,
is the integral curve of (a)-(d) with t* > 0.

(iii) The pinch. If t* <= 0 the centreline exits:
gamma* itself crosses the island boundary, and
the pinch address (argmin of c along gamma*) with
its active set is a property of I ∩ M, not of any
solver. The gap rho(r) - (on-manifold depth) is
the quantitative form of 997's knife edge.

## 2. ENTRY CONTROLS (stage 0 / 0b)

EC-2 REPRODUCED. 991's two control perts read in
the true frame: at anchor:24.2156185899 feasible
with worst margin 0.549417, worst D3n 1.11607; at
anchor:24.500973929 worst margin 0.93329, worst D3n
0.701538 — 997's banked 0.549/0.933 and 1.116/0.702
to the digits carried.

THE CENTRE AT R_NUC, beta = 1. Direct solve (four
inits): depth 1.00161, attained from the
24.500973929 pert init, with min em = 1.00169 and
min D3n = 1.00161 — the two constraint families
equalised, the Chebyshev signature. P*'s own
beta = 1 depth is 0.5526. TUBE CHECK, WITH A
CORRECTION (incident I-1006-2): the centre lies
OUTSIDE 993's axis-aligned tube box on the ds2-
(-84.78 vs 23.5) and dsg2- (-9.28 vs 6.2) faces,
but it is verified INSIDE 993's island itself at
depth 1.00161 over 993's full beta grid (to
beta = 2.0) — the tube is an axis box around P*,
not the island; 993's own random-direction map
(extents to 3.5 scaled) contains diagonal arms the
box does not. The control's substance — the centre
is a genuine, deep island point — PASSES; the box
form of the check fails and is recorded as such.
The beta = 1 centre differs qualitatively from P*:
dm2 = -2.82 (P*: +63.01), ds2 = +39.61 (P*: +124.39)
— the deep island is not centred on the spike jet.

## 3. THE FREE CENTRELINE (stage 1 + probes)

Pointwise Chebyshev centres computed at all 46
knots (batched stacked-FD Gauss-Newton, full
ladder, deciding-form depths). The depth profile
rho(r): 1.266, 1.269, 1.272 at the three left
extension knots (after probe correction, §4),
0.582 at the zone's left edge (r = 23.7049), then
rising monotonically through 1.294 at R_NUC's
neighbourhood to 1.957 at the right edge.
rho_min = 0.58183 at r = 23.7049. THE ISLAND IS
DEEP AT EVERY RADIUS OF THE SPAN: rho >= 0.58
throughout, against a floor of 1e-08.

The free centreline's scaled trapezoid-consistency
residual: max 10.82, RMS 4.26 (the pool path's:
max 8.35). The centres are individually deep and
collectively not a jet field — 997's mechanism,
now measured against the true centres rather than
the pool samples: the centre curve moves through
jet space on scales the trapezoid identities
forbid a function to follow.

## 4. TWO APPARENT POINTWISE PINCHES, BOTH OVERTURNED

During stage 1 the pool path's depth read ~0 over
the right half of the span (knots 26-45, ~1e-16)
and the first centre march read ~7.5e-12 at the
two left extension knots. Both were solver-basin
artefacts of the pool initialisation, and both
were overturned by transported/multi-init solves
(probes p1006_probe_r/r2/l):
- knot 30 (r = 24.7063): pool init depth
  1.69e-17; zeros init 1.69e-17; knot-22-centre
  init 1.35461; the resumed march's centre 1.5649.
- knots 0, 1, 2: pool/march depths ~7.5e-12 /
  7.9e-12 / 0.093; centre22-transported inits
  1.26644 / 1.2689 / 1.2715; centre3 inits ~0.611;
  P* inits ~0.570.
- knot 40 (r = 25.0772): pool init 4.46e-14; the
  march's centre (warm chain) 1.8254.
Discipline note: a depth-0 read from a single init
is a statement about the init's basin, not about
the island. The island does not pinch pointwise
anywhere on the span.

## 5. THE MANIFOLD CENTRELINE (stage 2)

Epigraph max-min solves in the integrated
parameterisation (CentreProblem: hinge residuals
at level t over knots, dirs = even 13, full
ladder; W'''/taper/box rows as in 997), verified
in the deciding form (path_stats997, knots +
Hermite midpoints, 26 dirs, full ladder).

Candidates (knots-only deciding depth):
theta_free (lstsq fit of the free centreline — the
centreline init 997 never used): -1.75816;
997 spec_A theta: -1.89986 (997 banked -1.900 —
route cross-check); 997 specA_rich: -11.9688
(= 997's banked min-D3n figure); 997 thread2 C:
-1.53375; pool fit: -2.50255.

Solves (warm-chained): t = 0.05 -> -1.53096
(cost 651.8); t = 0.02 -> -1.53096 (cost 639.3);
t = 0.00 -> -1.00000 (cost 598.4); final
knots+midpoints solve at t = -0.99 -> depth_eval
-1.00000. BEST PATH (the t = 0.00 solve), full
verification: depth_min = -1.000, worst_margin
-1.000 (the deciding form's non-Type-I floor),
worst_D3n = -0.0386403, feasible: False.

The centreline-guided campaign produced the best
consistent path on record (joint depth -1.000 vs
997's -1.534/-1.574/-1.900 in the same form), and
it still exits by a full unit. The improvement
curve flattens exactly at the floor: the last two
targets (0.00, -0.99) both terminate at -1.000.

## 6. THE PINCH (stage 3, NaN-aware correction 3b)

The best path's verified depth profile is negative
at 81 of 91 radii (knots + midpoints); only 10
radii verify >= 0, scattered. 403 of the 910
(radius, beta) pairs sit at the -1 non-Type-I
floor (anatomy count, all-Hermite evaluation).
First floor pair: r = 23.5936 (the span's left
edge knot), beta = 0.25. Single-point read at the
first attaining midpoint (r = 23.612144444444443,
beta = 0.25, dir 0): non-Type-I, D3n =
-3.6684373468785027e-07. THE ACTIVE CONSTRAINT AT
THE PINCH IS THE TYPE-I CONDITION ITSELF (at a
non-Type-I point the wa-form EC margins are
undefined — NaN — so no EC key binds; stage 3's
first-pass "nec" key was min-over-NaN and is
RETRACTED on this memo's face). Worst D3n of the
best path: -0.0386403 at r = 25.2441, beta = 1.25.

Reading: there is no single wall point to attack.
The optimised consistent path is outside the
island almost everywhere; the centreline of
I ∩ M does not exist at any positive level
because I ∩ M is empty at every level the
combined evidence reaches (t >= -0.99).

## 7. WHAT THE DERIVATION ESTABLISHES

997 (entry 2060) bounded the threading by solver
stall across four forms. 1006 adds the object
997's result implied: the centreline problem
itself, posed exactly, with its governing
equations (§1) and its value bracketed:
- pointwise value rho(r) >= +0.582 everywhere
  (the island is a deep volume at every radius,
  centres computed, not sampled);
- manifold value t* <= -1.000 (five solver forms
  in total across 997+1006, six inits in this
  phase incl. the derived centreline's own fit);
- the gap >= 1.582 is the measured size of the
  consistency obstruction at the anchor — the
  knife edge as a number.
Within the registered scope this is a structural
statement about I ∩ M, not a solver stall: the
max-min path — the best any consistent path can
do — exits at the floor from the span's left
edge. The BVP of §1(ii) has no solution with
t* > 0 at the anchor in this family; where a
future class makes I ∩ M nonempty at positive
level, the same BVP is the derivation that
produces the legal curve, and the centreline
machinery built here (free-centre march +
epigraph solves in the integrated
parameterisation) is the instrument that decides
it. Step 2 of the charge (the remaining zones in
997's order) does not arise: it was conditioned
on the anchor carrying.

REOPENING: unchanged from 997's — a build form or
host in which the island's deep jets are
ODE-consistent (the deep centre at R_NUC already
shows the non-spike character required: dm2 ~ -3,
not +63), or 1001's native K = 91 march landing a
carrying path (which would falsify the K = 46
scope of this bound and re-pose it).

## 8. SPEND AND INCIDENTS

Spend (one append-only file p1006_spend.jsonl,
mirrored after every stage; cap guard read the
cumulative files before every stage): audits
0/200; screens 27,609/150,000; refined 0/20,000;
certificate governor 0/15,500 (the certificate
never ran — no path carried, so its registered
trigger never fired). All within caps.

I-1006-1: the first stage-0b direct centre solve
on 993's beta grid timed out at 20 min (spend
1,934 screens, nothing banked from that attempt);
replaced by a batched segment form, then
superseded by the full centre march.
I-1006-2: the tube check (§2) — the beta = 1
centre lies outside 993's axis box but inside
993's island at depth 1.00161 over the full grid;
the control's substance passes, its box form
fails, recorded openly.
I-1006-3: stage 1 was stopped at 23/46 knots on
wall-clock (shared cell; the march is
restart-safe and banked in order), completed in
reduced form by stage 1c, then resumed and
completed in full (stages 1d/1f) after the probes
showed the right-half pool depths were basin
artefacts.
I-1006-4: stage 2's target list was reduced
mid-run (0.05/0.02 run; 0.0 run; -0.02/-0.05
dropped) after the first two solves moved the
best depth by +0.003 at cost ~650 — the registered
bracket is unaffected (the boundary target 0.0
and the -0.99 final ran).
I-1006-5: stage 3's binding-key line ("nec") was
min-over-NaN at a non-Type-I point and is
retracted; the corrected pinch record is stage
3b (§6).
Restarts: the stage-2 process was killed once by
a service restart after banking two candidates;
resumed from its own records with no loss
(delegated-recovery discipline).

## FILES

work/p1006_registration.md (formulation, governing
equations, caps); work/p1006_lib.py,
p1006_problem.py; stage scripts 0/0b/1/1c/1f/2/3/
3b, probes r/r2/l; results/p1006_centreline.json
(the centreline record: free centres + depth
profile, best manifold path theta/gamma +
verification, pinch), results/p1006_stage0.json,
p1006_stage0b.json, p1006_stage1.json,
p1006_stage2.json, p1006_stage3.json,
p1006_probe_r.json, p1006_probe_l.json,
p1006_spend.jsonl + per-stage spend files.

VERDICT: C2 — THE CENTRELINE EXITS. The pinch:
span-wide on the manifold, first floor address
r = 23.5936 at beta = 0.25, active constraint the
Type-I condition (D3n concurring at -3.67e-07 at
the first attaining midpoint); the manifold gap
rho_min - t* >= 1.582. No member banks; no gate
arises; step 2 does not arise.
