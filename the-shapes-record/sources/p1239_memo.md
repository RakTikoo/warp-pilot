# Phase 1239 memo — YANG-MILLS SUPPLY, STAGE-0 KILL-TEST (SUPPLY LINE, SCOPING)

**VERDICT: K2 FAIL.** At every test address the Yang-Mills
stress cone is contained in the live supplies' cone for every
pattern that speaks to the address's failing leg: the needed
pattern at each address is realised by both cones, and the
producing Yang-Mills sector passes its own energy-condition
read at the address. The sector closes at scoping depth with
the cone record banked; the supply list stands as it is.
Spend {10 audits / 39,830 screens / 30 refined} vs caps
{20 / 40,000 / 4,000} — inside on every axis; the cap guard
fired once, on my own charge-formula error, and was never
softened (I-1239-2). No pickle. Ledger not touched.

## Entry controls — ALL PASS (p1239_entry_controls.json)

- **EC-STACK**: sympy 1.14.0, mpmath 1.3.0, numpy 2.5.5.
- **EC-SUPPLY**: the four-supply class's component reads on
  990's banked mp decomposition record at the anchor radius
  (24.2156185899) read back at their banked values (ξ
  T_maxabs 4.981536471103805e-06 as banked; minscalar,
  Proca 0.0, Dirac 0.0, χ, σ as banked); the record's
  resid_maxabs_check agrees with its banked_exact_floor
  (rel diff 0.0 at float conversion). Two form checks:
  837's f(R) preimage algebra reproduces an integer test
  tensor with resid **exactly 0.0** (2.2e-16 on a random
  float tensor — the float floor); and the record's own
  Proca slot form at A = 0 reproduces my Maxwell stress at
  max abs diff 3.3e-16, with the lineage's F-slot convention
  discovered and recorded (F_0i = +E_i, F_ij = +ε_ijk B_k) —
  the Yang-Mills building block is validated against the
  record's own algebra before any cone work.
- **EC-ADDR**: all three banked failing reads reproduced
  before any cone work. (i) 1179's CTRL row at r = 24.245,
  β = 1.0: D3n = 2.5476146630040813e-11 and min_margin =
  7.92131633171768e-05, exact. (ii) 1152's table at
  r = 24.2066185899, β = 1.045: 26/26 directions
  non-Type-I, worst D3n = −10086.924453416821, exact; the
  derived identity D3n = D3/s⁴ recomputed at dir 0 to
  1e-12 relative. (iii) 1226/1227's offset address
  (β = 1.02, r = 24.2061185899): min margin
  −2875.4834020553644 with n_bad_dirs = 26 at every
  banked control read, exact.

## The cone facts (p1239_symbolic.json, p1239_jacobians.json, p1239_patterns.json, p1239_solves2.json)

**Yang-Mills cone.** The SU(2) stress is the sum over three
colours of Maxwell stresses of free pointwise (E^a, B^a).
Its trace vanishes identically (sympy, general (E, B), one
colour). Single-colour eigen-pattern: (ρ; −ρ, ρ, ρ) —
tension along the field, pressure transverse, DEC-saturated.
Sampled (1,200 tensors, 1–3 colours, scales 1e-3/1/1e2):
exactly three Type-I pattern classes, all trace-0 — the
single-colour class and its sums, and the isotropic class
(ρ; ρ/3, ρ/3, ρ/3); every sampled tensor EC-clean or
DEC-saturating. (2/1200 near-null samples read as
no-timelike-eigenvector at the 1e-9 deadband; the same class
appears in live samples; it is not a separation.)

**Live cone.** The deciding fact: the ξ-NMC sector alone —
633's registered form, EOM-trace-constrained Hessian, the
record's own solve form — has pointwise Jacobian rank
**10/10 at generic points for both ξ = 1/6 and ξ = 1**: its
image is locally surjective onto the space of symmetric
tensors. The Dirac free-jet form and the Proca slot form
also rank 10/10; the minimal scalar ranks 5/5 (its own
image). Variable-projection solves (h solved exactly by
least squares at fixed (φ, u)) then realise, at ξ = 1,
**every target attempted**: the canonical Yang-Mills
patterns (single-colour, (1,1,−1), isotropic — rel resid
≤ 3.5e-16), a generic random 2-colour Yang-Mills tensor
(rel 2.7e-16, p1239_solve_generic.json), dust and stiff
patterns (1e-16), and all three address addition patterns
below (≤ 1.1e-13). At ξ = 1/6 the dust, single-colour and
isotropic targets are realised (≤ 3.7e-13) but the stiff
pattern stalls at rel exactly 0.500 — a sector-form note
matching 990's record (ξ = 1/6 stalls where ξ = 1 reaches);
the family as the record defines it (ξ ∈ {1/6, 1}) covers
every target. A sampling caveat, stated plainly: the raw
sample-pattern difference (Yang-Mills patterns absent from
2,200 random live samples) is a measure-zero artefact — the
live cone reaches the trace-0 slice exactly (Proca at A = 0
IS a Maxwell stress; the ξ solves hit trace-0 targets at
1e-16), while random live samples land on the slice with
frequency 0 at the 1e-8 deadband. The deciding instruments
are the solves and the Jacobian ranks, not the sample
difference.

**The f(R) route (recorded, not counted).** Under 837's
exact algebra the f(R) germ reproduces any symmetric tensor
pointwise (EC-SUPPLY: resid exactly 0.0 on the integer
test). That is a second, independent containment route,
recorded under 990's reserve discipline — f(R)-only
realisations are named, never counted as ordinary-source
passes. The deciding comparison above runs on the ordinary
supplies (990's Tier-M discipline), exactly as the plan
record stated before any read.

## Per-address outcomes (p1239_addr_i/ii/iii.json)

**(i) The D-dust radius** (BREP, r = 24.245, β = 1.0):
margins pass (+7.92e-05); the D leg fails (D3n = 2.55e-11
< F = 1e-8, D3n ∝ s² at fixed gap structure). Needed: an
addition at ≥ ~20× the resident scale with relative gaps
≥ 0.1 and own margins ≥ 0. Yang-Mills exhibit: an exact
3-colour construction (B = 0, E along the axes, densities
(0.25, 1.25, 0.5)e-3) hitting the target (2e-3; 1.5e-3,
−0.5e-3, 1.0e-3) to float precision, own margins all
≥ 5e-4 — EC-clean. Live exhibit: the same target through
the ξ sector at ξ = 1, rel resid 1.1e-13. **Contained.**

**(ii) The left-edge radius** (BREP, r = 24.2066185899,
β = 1.045): Type-I itself fails — a complex pair in every
(t, n) block, |flux_n| > (ρ + p_n)/2 in every plane
(im_over_scale ≈ 0.9999, s ≈ 48). Needed: a flux-free
addition with ρ + p_n ≥ 2e2 in every plane at scale ~1e2.
Yang-Mills exhibit: the exact isotropic 3-axis-colour
construction at ρ = 150 — flux-free, ρ + p_n = 200 in
every plane, own margins (nec 200, dec 100, sec 300) all
positive. Live exhibit: the stiff pattern (100; 100, 100,
100), flux-free, ρ + p_n = 200, through ξ = 1 at rel
2.8e-16. **Contained.** One quantitative note, not a sign
separation: per unit ρ the Yang-Mills isotropic pattern
carries ρ + p_n = 4ρ/3 against the stiff pattern's 2ρ — a
scale factor ≤ 1.5, not a pattern the live cone lacks.

**(iii) The pose offset address** (β = 1.02,
r = 24.2061185899): the TD min EC margin is −2875.48 with
all 26 directions bad. Needed: an addition with
worst-direction margin ≥ +2875 at scale ~1e4, flux-free.
Yang-Mills exhibit: the isotropic construction at
ρ = 1e4 — worst-direction (DEC) margin 6666.67 ≥ 2875,
flux-free, EC-clean. Live exhibit: the dust pattern
(1e4; 0, 0, 0) through ξ at both ξ values (rel ~1e-16) —
all-direction margins 1e4. **Contained.** The dust pattern
itself is live-only (Yang-Mills tracelessness forbids
p = 0 at ρ > 0), but dust is not the needed pattern — the
need is the margin floor, which the Yang-Mills isotropic
pattern meets. A live-side surplus is not a Yang-Mills
separation.

## Bars

- K1p requires, at ≥ 1 address, a Yang-Mills pattern the
  live supplies cannot realise, speaking to the failing
  leg, with the producing sector passing its own EC read.
  No such pattern exists at any of the three addresses:
  every needed pattern is in both cones, and the ξ sector's
  rank-10 pointwise surjectivity plus the solved battery
  (canonical patterns, a generic Yang-Mills tensor, all
  three address patterns) leave no sampled or targeted
  Yang-Mills pattern outside the live cone. **K1p does
  not fire.**
- **K2 FAIL fires** on its first clause: at every test
  address the Yang-Mills cone is contained in the live
  supplies' cone (for every pattern relevant to the
  address, and — by the rank and battery evidence — as
  pointwise pattern sets at stage-0 depth).

## Incidents

- **I-1239-1 (convention sign error in my own EC harness,
  caught by the EC-SUPPLY cross-check before any cone
  work).** My first EC run built the Maxwell stress and the
  eigen-reading in the wrong overall sign relative to the
  lineage reading (mixed timelike eigenvalue = −ρ); the
  Proca-at-A = 0 cross-check exposed it (T00 exactly
  negated). The harness was corrected (the lineage reading
  is now stated on the driver's face and verified: Proca
  A = 0 = Maxwell at 3.3e-16), and the EC stage re-ran in
  full; the first run's charges (3 audits / 1 screen)
  stand. No banked record and no EC-ADDR read was affected
  (those are direct banked reads).
- **I-1239-2 (charge-formula error; cap guard fired;
  correction banked).** The first solve battery charged
  least_squares runs at nfev×15 screens, contrary to the
  banked charge table (1 screen per sector evaluation). A
  counting experiment (banked in p1239_correction.json)
  shows true evals = nfev + 14·njev (94 counted vs
  nfev = 10, njev = 6), not 15·nfev. The cap guard stopped
  the battery at a written cumulative of 39,992 — a
  conservative stop on an inflated account, never a real
  overspend. Disposition: the 49 inflated lines (26,745
  screens) were reversed in full by a correction line on
  the spend file (no cap changed; the reversal and its
  arithmetic are on the record), the aborted battery was
  superseded and not relied on, and the battery was re-run
  as variable-projection solves under exact per-call
  counting. Final spend {10 / 39,830 / 30} is exact for
  the work relied on.
- **I-1239-3 (sampling stage killed by a wrapper timeout;
  charges stand).** The first sampling run was killed at
  280 s before banking (~5,900 screens charged, standing);
  the stage was re-run at reduced counts with per-bucket
  banking and completed. The re-run's samples are the ones
  in p1239_patterns.json.
- **Solver stalls, recorded not incidents**: the direct
  (E, B) least-squares for the addr_i Yang-Mills exhibit
  stalled at rel 0.124 on a single-colour-like point; it
  was superseded by the exact 3-colour construction
  (p1239_addr_i_ym.json). The ξ = 1/6 stiff stall (rel
  0.500) is recorded with the solves.
- **Not run, named**: canon_decviolating and the six
  ym_sample varpro targets were skipped at the solve2
  battery's internal budget stop; their pattern classes
  are the canonical classes already solved, a generic
  Yang-Mills tensor was solved instead (solve3), and the
  dec-violating target is an EC-dirty span probe that is
  not a needed pattern at any address.

## What remains

The Yang-Mills sector closes at scoping depth. The cone
record (this memo + p1239_cone_summary.json + the
per-address records) is the banked anatomy: at pointwise
stage-0 depth the live supply algebra — the ξ sector
already in it — spans every stress sign pattern a
classical Yang-Mills sector can produce, at all three
addresses where the programme actually fails. What a
Yang-Mills campaign would have to show to reopen: a
mechanism that acts through the sector's DYNAMICS rather
than its pointwise stress cone — e.g. the non-abelian
self-interaction's effect on the field equations'
joining problem (the W18 wall), or a configuration
(charge-carrying, topologically nontrivial) whose stress
is not a pointwise sum of Maxwell stresses. Neither is
priced here; both are named as the reopening condition,
logical and wild respectively. The supply list stands:
Dirac, scalar, massive Proca, f(R) (reserve discipline
unchanged).

## Records

p1239_plan.json (adjudication scope, needed patterns,
charge table — banked before any read) ·
p1239_entry_controls.json · p1239_symbolic.json ·
p1239_jacobians.json · p1239_patterns.json
(+ partials) · p1239_solves_partial.json (aborted
battery, superseded) · p1239_solves2.json ·
p1239_solve_generic.json · p1239_ym_exhibits.json ·
p1239_addr_i_ym.json · p1239_addr_i.json ·
p1239_addr_ii.json · p1239_addr_iii.json ·
p1239_cone_summary.json · p1239_correction.json ·
p1239_verdict.json · p1239_spend.jsonl.
