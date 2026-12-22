# Phase 1229 — the next-centres extension (theorem line)

**Verdict: K1p POSITIVE.** The extension completes on two of the
four new slices (both L17 slices: component structure verified,
joint condition assembled and verified with separation stated
exactly, all 16 boxes decided). On the two L14 slices the
component structure is settled and all 16 boxes are decided, but
the joint condition does not separate, for a named reason (below).
K1p's first limb (completion on ≥ 2 of 4, the rest carried
exactly) and its second limb (structure settled on 4/4, joint
condition verified on 2/4) both hold. K1 is not met: L14's joint
condition separates nothing on its pool.

Scope, as registered: everything here is a solver-strength
statement about the joint polynomial system on the named slices
— not a proof, not a spectral-margin statement, and it defends
no member. BREP's continuum refusal stands exactly as before.
The decided map now covers thirteen slice-instances (nine from
1222/1224/1228, four here).

## The centres

Named on the construction record before any read. The banked
centre ladder is 1191's: LATTICE = [24.2141185899 + 0.0015k],
VALLEYS between them; L15 = 24.2171185899 and L16 =
24.2186185899 are the lattice anchors bracketing VALLEYS[2].
The adjacent centres are **L14 := 24.2156185899** (the lattice
anchor below L15, pair partner L15 around VALLEYS[1] =
24.2163685899; also the needle-window guard radius and a BREP
write centre) and **L17 := 24.2201185899** (the lattice anchor
above L16, pair partner L16 around VALLEYS[3] = 24.2193685899;
a BREP write centre and a 1191 SPLIT write centre). Both
neighbours exist in the banked ladder — no substitution.
Slices (all angle π/2): L14 and L17, each at β ∈ {1.0, 0.1363}.

## Entry controls — all pass

- EC-STACK: cvxpy 1.10.0 / SCS 3.4.0 / Clarabel 0.11.1 import
  in the phase venv; the native-route interfaces
  (p1224_sdp's native solvers, p1224_carve_lib's verification)
  import-tested; SDPB absent.
- EC-JOINT: 1222's joint condition re-verified on the original
  44 states at exact rational coefficients: 10 pass / 34 fail,
  non-vacuous, separating, P_sec violated at 34/34, zero
  mismatches.
- EC-CARVE: the banked L15 box-5 β=1.0 Gram-28 exclusion
  reproduced with an independently verified certificate; the
  fresh centre read through this phase's read route reproduces
  the banked FAIL at diff 0.0 on min margin
  (−3.607697039802651) and D3n (0.441993085648).
- NATIVE-CONTROL: the same exclusion reproduced through both
  native solvers at Gram 28 with verified certificates — the
  Gram-45 route validated before any attempt (never needed).

## Construction of the new centres' data (record: p1229_construction.json)

The banked per-centre construction data exist only for
L15/L16, so S2/RAY/E at L14/L17 were rebuilt by the same
constructions, priced on the record before running:

- Counter-jet groups (1194 Arm C form): the M2-1 pair taken at
  each centre's OWN valley (VALLEYS[1] for L14, VALLEYS[3] for
  L17 — the choice that coincides with the banked construction
  on the original centres). Cancellation verified at max abs
  residual 1.4e-14 against the 1e-9 bar. 40 f64 screens.
- Arm J (1196 form, incl. the p1196_armJ2.py completion): the
  endpoint rule is the ray point **RAY = 2.0 × S2**,
  re-verified on the pair builder: verified slack
  **+0.32860564441339674 (L14)** and **+0.32868962791771644
  (L17)** — feasible at both centres, and deeper than the
  original centres' +0.0822.
- Arm J2 (1197 form): endpoints E at best verified
  t = **−825.7400846143736 (L14)** and **−550.1415922657427
  (L17)**. The centre side of the endpoints is healthy
  (min margins +3.77, D3n +0.0148 at L14); the reduced-cell
  side refuses deeply — the new sub-rows (24.215–24.2165 and
  24.2195–24.221) contain the valleys where the resident M2
  pairs sit, and the cells price the pairs' own sharpness at
  their home rows, far deeper than at L15/L16's rows. This is
  the construction's measured output at these centres, carried
  into the slices exactly as the original construction carried
  its (also negative-t) endpoints.

Construction incidents are on the record (I-1229-1…4): a
per-centre write-count correction in the counter-jet check
(4 → 3 writes per channel; pricing corrected 48 → 40 screens
before any CJ charge); a first Arm J replication that diverged
from p1196_armJ.py in parametrisation and ran away along the
dm j0 jet (best slack ~5.9e29 at jets ~3e30 — with the
corrected verbatim form the solves still run away at the new
centres, a measured property of the solve landscape there:
the new centres sit outside the resident pair's centre-damage
zone, S0 ≈ +1e-9 against −2.357 at L15/L16, and the dm j0
direction improves without bound; the endpoint rule does not
consume solve iterates, exactly as at the original centres);
the omitted ray-completion stage, restored from
p1196_armJ2.py; and a spend-lib correction (I-1229-4: the
inherited sub-cap test compared the total cumulative, which
only coincides with stage-0 spend when stage 0 runs first;
the sub-cap is now accounted over stage-0-flagged lines, phase
caps still tested on the total on every call; no cap changed).
Aborted-run charges stand in the spend file and are included
in the totals below.

## Per-slice outcomes

Component structure (stage 0): **all ten That components
exactly quadratic in θ on all four slices** — worst relative
residuals 6.89e-12 (L14, both betas) and 3.05e-12 (L17, both
betas), the same float-jet rounding floor as every prior
slice; the out-of-plane column is identically zero. The
basis-order gate (I-1228-1 control) passed on all four slices
at the same residual scale — no permutation signature anywhere.

Joint condition (stage 1): P_D in closed form per slice
(degree 12, 91 terms, exact rational coefficients); margin
side quadratic. Frame/spectrum gaps: 2.32e-6 / 4.27e-8 (L14 at
β=1.0 / 0.1363), 2.93e-6 / 5.38e-8 (L17) — at or below the
original slices' worst case (3.13e-5).

- **L14 (both betas): pool 10 PASS / 1 FAIL; separation:
  does-not-separate.** The single fail is the (0,0) point —
  the state with no group at the centre — and it violates no
  joint polynomial condition. Its failure is the D3n-vs-F
  hairline (D3n ≈ 1.35e-9 < F = 1e-8 at dust scale, margins
  non-negative), which sits inside the D condition's
  polynomial sandwich gap — the 1217 AMP8 situation, named in
  the lineage: the polynomial system cannot see a dust-scale
  D3n shortfall. The joint condition is non-vacuous (every
  pass satisfies every P_i) but separates nothing on this
  pool. Carve: **all 16 boxes NOT EXCLUDED, each with a named
  true-pass obstruction** (banked pool passes across the
  region; grid-confirmed true passes at (2.5, 0.5),
  (2.0, 0.75), (2.5, 0.75), (2.0, 1.0)) — at L14 the entire
  box region is pass-obstructed at both betas; there is no
  excluded ground. This is the mirror image of L15/L16, where
  12–13 of 16 boxes were excluded.
- **L17 (both betas): pool 7 PASS / 4 FAIL; separation:
  separates-weakly (1222 letter)** — 3 of 4 fails violate at
  least one condition, P_sec at 3/4; the non-violating fail is
  again the (0,0) dust hairline. Carve: **box 13 (λ ∈
  [0.5, 1.0] × μ ∈ [0.75, 1.0]) EXCLUDED at both betas** with
  Gram-28 certificates verified independently (Gram min
  eigenvalue −5.3e-10 / −3.2e-10 against −1e-5; identity
  relative residual 1.28e-9 / 1.30e-9 against 1e-4; τ_D
  normalised 2.146 / 2.144) and centre read-backs at
  θ = (0.75, 0.875) reading back true FAIL (min margin
  −0.6157, SEC-binding, both betas). The other 15 boxes are
  NOT EXCLUDED, each with a named pass obstruction (pool
  passes, plus grid-confirmed passes at (2.5, 0.40625),
  (2.0, 0.59375), (2.5, 0.625), (1.5, 0.75), (2.0, 0.8125)).

The map's shape across the ladder is now measured: the
excluded ground is concentrated at the original pair
(L15/L16: boxes 5–16 / the Gram-28 L16 set), thins to a
single deep-segment corner box one step out on the L17 side,
and vanishes entirely one step out on the L14 side — the
slices at the adjacent centres are pass-rich because the
states there are feasible at seed level (the centres sit
outside the resident pair's damage zone), while the joint
condition's separating power at L14 is limited by the
dust-scale D3n hairline at the pool's only fail.

## Spend

Phase: **{0 audits / 240 screens / 4,429 refined}** against
caps {20 / 60,000 / 8,000}. Stage-0 sub-cap: {0 / 240 /
45} against {6 / 20,000 / 2,000} (240 screens are the
counter-jet charges across relaunches; 45 refined = EC-CARVE
1 + pool reads 44). Construction: CJ 40 screens (final run),
Arm J 796 refined, Arm J2 2,064 refined; the aborted runs'
charges (CJ re-charges and the first Arm J's 752 refined) are
included in the phase total. Carve solver CPU was small
throughout (obstruction routes decided 62 of 64 boxes; the
two exclusions were Gram-28 native solves).

## What remains

- The carve map now covers five centres' slices at β ∈
  {1.0, 0.1363} (L15/L16 at two angles in part) plus the
  β ∈ {0.5, 0.75} extension slices at L15/L16. Priced
  remainders, uncharged: the same 4-slice pattern at further
  centres (L13/L18) or further betas at the new centres
  (44 refined + solver CPU per set at the measured rates);
  the frame/spectrum gap (closure, or carrying it as a
  tolerance in the condition — the L14 outcome shows the gap
  is now the binding limitation on separation at
  pass-rich centres, through the D-sandwich hairline rather
  than the margin side); SDPB remains moot for these slices.
- The cert-side weight question (entry 2375) stays closed:
  this phase banks slice exclusion certificates and slice
  point passes, neither of which is a certificate-side pass
  of any state — the parent's standing call, unchanged.
- Nothing here defends a member; Gate-70's trigger is
  untouched.
