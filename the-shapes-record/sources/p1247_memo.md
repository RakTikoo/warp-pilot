# Phase 1247 memo — METHODS / SCREENING: THE QUADRATIC SURROGATE SCREEN

**VERDICT: K1p POSITIVE.** The quadratic surrogate
validates as a screening engine for the
continuum-valley carrier family, at the registered
tolerance, and the screen completes at population
scale. On a slice, every That component is exactly
quadratic in θ = (λ, μ) (1219/1222); this phase
fits the per-component quadratic response surfaces
for all twelve slices of the family (centres
L13–L18 × β ∈ {1.0, 0.1363}, angle π/2) and tests
the closed form against truth at points it never
saw. **Validation: 96 held-out variants read truly
at deciding strength; the worst component
prediction error anywhere is 1.62169e-9, against a
registered tolerance of 1e-8; zero sign
disagreements on any margin component, under both
the registered reading and the stricter per-margin
variant; the predicted joint-pass label agrees
with the true label at 96/96 points.** The screen
then evaluates **1,560 variants in closed form at
zero charge**, predicts **682 joint passes**, and
a registered random confirmation sample of 40
predicted passes reads truly as **40/40 PASS —
confirmation rate 1.0**. The surrogate is
therefore a standing screening instrument for
this family: variants in this family can now be
screened at arithmetic cost, and only the
survivors need true reads. Spend {0 audits /
0 screens / 148 refined} vs caps {60 / 300,000 /
8,000}; no guard softened; no pickle. Ledger not
touched.

**Scope, stated plainly (the registration's
honesty clause): a surrogate pass is a
slice-strength prediction — the joint slice
conditions at the read centre's point, in closed
form. It is not a deciding read, not a defence,
and certifies nothing between samples; the
continuum wall lives between samples and no
screen outcome moves it. Any confirmed
predicted-pass is a candidate for full reads
under the standing ladder, nothing more. BREP
stands; no member's standing is touched — BREP
and 982's member remain NOT FTL-legal at every
outcome.**

## Entry controls — all pass

- **EC-QUAD PASS.** 1222's banked quadratic fit at
  the L15 (24.2171185899), β = 1.0 slice recomputed
  through the lineage route (mp LS, basis
  [1, λ, μ, λ², λμ, μ²] — 1222's explicit order,
  I-1228-1) from 1222's banked raw reads: all ten
  components' coefficients reproduce the banked fit
  (worst coefficient relative difference 2.14e-30,
  on T00) and every residual string matches; the
  worst relative residual is 5.0812e-12, the banked
  5.081e-12 level. (The charge's 7.62e-12 figure is
  1219's block fit, reproduced by 1222's own
  EC-QUAD; that banked record is carried in
  p1247_entry_controls.json.)
- **EC-STACK PASS.** python 3.12.3, numpy 2.5.5,
  scipy 1.18.1, sympy 1.14.0, mpmath 1.3.0; fits at
  mp dps 50, as the lineage.

## 1. The parameterisation and the fits

Stated on the record before fitting
(p1247_plan.json, with the charge table): per
slice, jets(θ) = λ·S2_c + μ·(E_c − S2_c) at the
read centre, the pair partner at its RAY seed,
background the BREP pair writes — the lineage's
own construction at every centre (1194/1196/1197
originals for L15/L16; 1229's construction for
L14/L17; 1232's for L18; 1233's for L13). A
variant is one (slice, λ, μ) point in the domain
λ ∈ [0, 2.5], μ ∈ [0, 1]. No new shape genus.

The fits are mp LS quadratics over the registered
11-point design grid (the 1222 design pattern),
fitted from the banked true reads at those points
(each source phase's stage-0 record). **Every
refit reproduces its source phase's banked fit
exactly** — coefficient relative difference 0.0
and residual strings matching, all twelve slices.
Worst design-fit relative residual per centre:
L13 3.05e-12, L14 6.89e-12, L15 5.08e-12,
L16 5.08e-12, L17 3.05e-12, L18 8.64e-11 — every
component of every slice quadratic at the lineage's
1e-9 adjudication bar. The same-path spot check
(one fresh read per slice at design point
(0.5, 0.5), rule stated before the reads) passes
at **diff exactly 0.0 on all 16 That entries, all
twelve slices** — the route has not drifted since
the design reads were banked, so the banked-read
fits and the fresh validation reads speak about
the same objects.

## 2. Validation — the deciding step

Eight held-out θ points (none in the design grid;
the same set on every slice) × 12 slices = 96 true
reads at deciding strength (that_mp987, mp
spectrum route), each compared against the
closed-form prediction from that slice's fitted
coefficients:

- **Max component prediction error over all 96
  points and all components: 1.62169e-9** (at L18,
  both betas — the family's roughest slice, whose
  design-fit residual floor of 8.64e-11 relative is
  the lineage's highest; the error is still 6×
  inside the 1e-8 tolerance). Next-worst slice:
  L14 at 6.01e-11.
- **Sign disagreements: 0** — under the registered
  reading (points with |true min-margin| > 1e-6)
  and under the stricter per-margin variant. The
  test was exercised at full strength: **all 96
  held-out points are Type-I and all 96 sit inside
  the screening band** (|true min-margin| > 1e-6),
  so no point escaped the sign check.
- Predicted joint-pass labels agree with true
  labels at **96/96** points (recorded; not a bar).
- Frame/spectrum gate (I-1228-1): the max
  |P_sec(frame, predicted) − (ρ + Σp)(spectral,
  true)| over the held-out points is 6.49113e-7 —
  nowhere near the 0.1 halt line, and below even
  1222's banked near-degeneracy scale (3.13e-5 at
  the S2 states). No halt; no discrepancy to
  diagnose.

## 3. The screen

1,560 variants (130 per slice: a 13 × 10
(λ, μ) grid registered in the plan, disjoint from
the design and validation points) evaluated in
closed form — arithmetic on the fitted
coefficients, **0 charge**. Predicted joint passes
(the 1222 label rule on the predicted That:
Type-I, all four spectral margins ≥ 0, and 1238's
exact-D conjunction disc − F·m_ij⁴ ≥ 0 on all nine
block entries): **682 of 1,560**, distributed
L13 71, L14 129, L15 10, L16 36, L17 95, L18 0
per beta (identical counts at both betas — the
pass geography is β-insensitive at this
resolution, as the theorem line's censuses already
showed). The geography recovers the banked map in
fine grain: pass-rich L14 (129/130), totally
failing L18 (0/130), sparse L15 (10/130, the ray
neighbourhood). All 682 predicted passes are
listed with their predicted margins and D3n in
p1247_screen.json.

Confirmation (rule and seed registered in the
plan before the screen ran: all predicted passes
if ≤ 40, else random.Random(1247).sample of the
sorted list, 40): **40 read truly at deciding
strength, 40 PASS — confirmation rate 1.0.** The
40 confirmed variants are banked with their true
reads in p1247_screen.json; they are named
candidates for full reads under the standing
ladder, at slice strength only.

## 4. Verdict basis

K1p's letter: validation passes at the registered
tolerance (component errors ≤ 1e-8 — measured
1.62e-9; no sign disagreements in the band —
measured zero, both readings) AND the screen
completes (≥ 1,000 variants — 1,560; confirmation
sample read — 40; rate banked — 1.0). **Verdict:
K1p POSITIVE.** K2's conditions (non-quadratic
response at the tolerance, or in-band sign
disagreements) are decided false by the numbers
above. The surrogate becomes a standing screening
instrument for this family.

## 5. What remains

- **The instrument's range is this family**: the
  twelve (centre, β) slices at π/2, θ in the
  registered box, one centre varied at a time
  with its partner at RAY. A joint multi-centre θ
  (centres varied simultaneously), other angles
  (π/4 instances exist as slices in the record),
  or other families each need their own fit +
  validation cycle at this phase's rates (132
  design reads if banked reads do not already
  exist, ~96 validation reads, then free screens).
  Unpriced.
- **The 682 predicted passes** (40 confirmed at
  slice strength) are a screened population, not
  candidates adopted: any one of them still faces
  the full ladder (true reads at acceptance
  strength, mp adjudication, the certificate)
  before it means anything beyond the slice point.
  Charging full reads on any subset is the
  parent's call.
- Nothing here touches the continuum defence,
  Gate-69 clause (3), or any standing: the screen
  prices slice points, and the wall lives between
  them.

## Incidents

- I-1247-1: the inherited p752 RuntimeWarning
  (invalid value in log) appears in the read-route
  logs — the lineage's standing inherited warning
  (banked by 1186; 1222's I-1222-2). No deciding
  read affected: every spot-check read reproduced
  its banked value at diff exactly 0.0, and every
  validation/confirmation read passed through the
  same route that produced those reproductions.

## Records

p1247_plan.json (parameterisation, charge table,
validation and screen designs — stated before any
charged read) · p1247_entry_controls.json
(EC-QUAD, EC-STACK) · p1247_fits.json (twelve
slices' coefficients, fit residuals, verification
against the banked fits, spot checks) ·
p1247_validation.json (96 held-out rows: component
errors, predicted/true margins, labels, the
frame/spectrum diagnostic) · p1247_screen.json
(1,560-variant screen, the 682 predicted passes,
the 40 confirmation rows and rate) ·
p1247_spend.jsonl · p1247_verdict.json.
