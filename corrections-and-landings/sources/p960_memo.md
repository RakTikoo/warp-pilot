# PHASE 960 — THE 952 ALLOWANCE RE-READ

## VERDICT: V1 — 952 STANDS

DESK: NO DATA CONTACT

952's W2 survives the re-read: with TRUE BISECTED
allowance crossings at every radius the LP touches,
NO step of the terminal member reaches the
criterion floor. Every corrected LP ratio is < 1,
no step is LP-feasible, and the capacity-aware
constant floor therefore still does not exist for
any step. The split class (decided by inclusion in
the LP) and the variational floors (pure geometry,
allowance-independent) are untouched in form.

But the correction is material, and it is on this
verdict's face: 952's per-step shortfalls were
overstated by one to thirteen orders of magnitude.
The interpolation did not merely blur the bands —
at the dust-scale radii it invented them (D3(0) ~
1e-50 read through linear interpolation on a
0.01-spaced grid). On true crossings the closest
step is cluster-L, whose best criterion-clean
profile carries 95.6% of its step — a shortfall of
1.046x, not 952's 189x. The bound at cluster-L is
a 4.4% margin. Any future quote of 952's W2 must
carry this corrected table; 952's per-step
shortfall figures (and its "best step cf-L, 182x"
headline) are superseded, not merely flagged.

## THE CORRECTED TABLE

LP ratio = the largest fraction of the step's ΔS
that any criterion-clean S'' profile carries over
the maximal span (952's LP formulation, unchanged;
only the allowance bands' provenance changed).

| step | ΔS | 952 banked ratio | corrected ratio | 952 shortfall | corrected shortfall |
|---|---|---|---|---|---|
| doorway-L | −0.047394 | 6.54e-19 | 7.2340e-05 | 1.5e18 | 1.3824e4 |
| doorway-R | −0.078989 | 5.49e-04 | 0.29060 | 1.8e3 | 3.441 |
| band_left-L | −0.471356 | 1.04e-04 | 0.049675 | 9.6e3 | 20.13 |
| band_left-R | −0.439859 | 3.33e-04 | 0.032995 | 3.0e3 | 30.31 |
| band_right-L | +0.092585 | 1.68e-03 | 0.16522 | 6.0e2 | 6.053 |
| band_right-R | +0.068417 | 5.33e-03 | 0.056555 | 1.9e2 | 17.68 |
| cf-L | −0.061703 | 5.51e-03 | 0.062168 | 1.8e2 | 16.09 |
| cf-R | −0.032712 | 3.44e-03 | 0.55269 | 2.9e2 | 1.809 |
| cluster-L | −0.018071 | 5.28e-03 | 0.95571 | 1.9e2 | 1.046 |
| cluster-R | −0.010918 | 4.13e-11 | 0.0096280 | 2.4e10 | 103.9 |

No step's corrected ratio reaches ≥ 1, so no
construction question re-opens (the V2 condition
is not met at any step, cluster-L included — at
0.9557 it is close, and the registered verdict
form is binary at ≥ 1; nothing is built here).
952's cf-L construction stands as built (it was
constructed from the interpolated LP optimum and
its read is a read of that object), but it is no
longer the best-ratio step's construction, and its
"the LP profile carries 0.55%" figure is
superseded for cf-L by 6.2%.

## WHAT THE INTERPOLATION CONCEALED

952's anatomy said the allowed S'' band at the
radii where curvature must act is ~1e-6 wide
(r = 13.0: (−2.9e-6, +2.4e-6)) and that such a
band accumulates at most ~0.55% of any step. The
true band at r = 13.0 is (−4.18e-3, +4.24e-3) —
about 1,450x wider (954's I-954-1 figure,
reproduced here exactly). The mechanism: D3(S'')
is a sextic that bulges between the coarse grid
samples; where D3(0) itself is dust-scale
(6.03e-25 at r = 13.0), linear interpolation
between 0 and the ±0.01 samples places the
crossing at ~1e-6 regardless of the bulge. The
corrected anatomy: the bands are wide enough to
carry most of several steps (doorway-R 29%,
cf-R 55%, cluster-L 96%) — the LP still falls
short at every step because the bands' widths,
weighted by the LP's lever arms and the
Σ S''·h = 0 return condition across each maximal
span, do not sum to any full step. The binding
constraint remains the criterion's allowance, as
952 concluded — but as a span-integrated
shortfall of 4.4% at the closest step, not a
uniform ~1e-6 choke. 952's sentence "the flat
jet sits essentially ON the Type-I boundary in
discriminant measure" survives only in the
D3(0) ~ 1e-25 sense; the allowance AROUND that
jet is ~1e-3 wide, not ~1e-6.

## HOW THE TRUE BANDS WERE TAKEN

At the redesigned jet (S' = 0, S'' = s2 absolute,
β = 1), through 952's own route
(analytic_derivs_flat + allowance_at3's
discriminant formula verbatim), That is affine
in s2, so D3(s2) is a polynomial of degree ≤ 6.
The sextic was built exactly from that affine
structure (M(s2) = M0 + s2·M1 from true
evaluations at s2 = 0 and s2 = 1; coefficients
by polynomial algebra on the entries), its
components read from its real roots, and the
intersected band's LP-active edges then polished
by bisection on true D3 evaluations (954's form:
expand-to-bracket, 40 iterations), under
allowance_interval3's semantics exactly
(component containing 0, else nearest; A-952-3
clip in its place; intersection over 26 dirs;
stage-1's LP post-processing unchanged).

## ENTRY CONTROLS AND CERTIFICATION

Ladders: reconstructed by p952_stage1.py's
construction verbatim; per-step n_ladder, span
and dS equal the banked stage-1 record exactly
(all 10 steps). 952-form reproduction: bands via
952's own allowance_at3 + allowance_interval3 on
the reconstructed ladders reproduce all ten
banked LP ratios at rel diff 0.0 on the 9
grid-run steps (cluster-R's grid waived, A-960-3
below). Route validations: at r = 13.0, D3(0)
min = 6.030097492884921e-25 (952's banked
6.03e-25) and the true band
(−4.178204741688897e-03, +4.244673597344406e-03)
against 954's bisected (−4.18e-3, +4.24e-3) —
binding dir 19, matching 954's per-dir crossings
to ~1e-13. At the doorway flat jet the 26-dir
true band is (−1.709601533257484e-05,
+1.5129883209463095e-05); 954's banked
(−1.74e-5, +1.54e-5) was computed over its 4
search directions (0, 5, 13, 21) only — the
4-dir restriction of this phase's bands
reproduces it at rel diff 3.3e-6 / 3.7e-6, so
the doorway control closes in explained form:
the difference is the direction set, and the
26-dir value is the A-952-2-form one. Sextic
certification: against true grid evaluations at
all 15 S2GRID points, the sextic's max relative
discrepancy per step is ≤ 1.37e-14 with ZERO
sign-pattern mismatches at non-dust points over
~34,700 (radius, dir) pairs on the 9 grid-run
steps; zero fallbacks were needed. Polish:
2,758 band edges bisected on true evaluations;
the largest correction anywhere is 1.3e-12
(doorway-R), and no corrected ratio moved by
more than ~1e-12 relative under polish — the
sextic bands are the deciding bands and the
polish is their confirmation. 12 polish failures,
all at doorway-L dust-scale edges where no sign
straddle exists at f64 resolution; the sextic
edges stand there, flagged on the step's record
(doorway-L's ratio, 7.2e-05, is decided by four
orders of magnitude, so the failures touch no
verdict). Minimum inactive slacks per step:
7.3e-05 to 4.1e-03, each ≫ the polish
corrections at its step (A-960-2's record).

## ADDENDA AND INCIDENTS (all on file)

A-960-1: the polish candidate tolerance restored
to E-960-2's registered relative form
(band-scale) after I-960-1. I-960-1: the first
Stage B run implemented that tolerance as an
absolute 1e-3, sweeping non-binding directions
into the polish at dust-band radii; it was
stopped before any corrected ratio was taken,
burning ~950 screens (including doorway-L's
grid and sextic evaluations, re-charged on the
rerun — inside the final spend below).
A-960-2: the polish scope refined to LP-active
radii, with the slack record carried per step.
I-960-2: the Stage B rerun process was killed
externally after banking 8 of 10 steps and
logging cluster-L's entry control (rel 0.0),
certification (6.91e-15, 0 mismatches) and
sextic-band ratio (0.9557133942612911); those
logged reads stand as cluster-L's record for
those items. A-960-3: the finisher recomputed
cluster-L's bands through the identical code
path — its entry control, the recomputed
sextic-band ratio reproducing the logged value
EXACTLY (and the polished ratio
0.9557133942612903) — and ran its polish in
full; for cluster-R the grid entry control and
grid certification were waived, discharged by
the 9/9 record, its deciding reads (sextic
bands, LP, polish at active radii: 274 edges,
0 failures) run in full.

## SPEND

Audits 0 / 20, screens 7,895 / 8,000, refined
0 / 500 — inside caps (the A-960-3 waiver is
what keeps the total inside, after I-960-1's
and I-960-2's burned charges). All deciding
reads float64 exact; criterion reads in 944's
exact form; no flagged address required the mp
route (the D3-form bands are the exact
criterion's f64 form, certified and polished as
above). NO ledger append.
