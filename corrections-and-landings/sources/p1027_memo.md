# Phase 1027 — THE JET-REACHING FAMILY — MEMO

Charge: ledger entry 2093 (phase 1025's named
successor condition). Registration:
work/p1027_registration.md (registered before any
entry control, reachability computation or design
optimisation). NO ledger append was made by this
phase.

## VERDICT: J3 — THE FAMILY DOES NOT REACH

The enriched family's jet sets at r = 4.0 and
r = 5.6156185899 do NOT contain points within the
registered distance (d <= 0.05 of the probe-box
half-ranges, every channel, both addresses) of
1025's probe witnesses. Six of the eight
channel-addresses fail, at verified distances
0.166–0.746 — 3.3x to 15x the bar. Per
registration section 4 the phase STOPPED before
any polish: no campaign ran, no design was
optimised, the acceptance never triggered, NO
MEMBER BANKS. The two channels that do reach
(a and S at r = 4.0) reach EXACTLY (d ~ 1e-16).
What is still missing is named in section 6 from
the fits' own evidence: VALUE–DERIVATIVE
DECOUPLING — the witnesses spend derivatives that
are large relative to the profile value they sit
on, and within the Psi2/Sig2 genus at the width
floor (W >= 0.5) a component's derivative content
at a radius is tied to its value there by the
basis shape; two same-genus components enlarge
the attainable set (measured, section 3) but
inherit the tie.

## 1. The family (registration section 1)

Build form `p1027-jetreach`: 1020's compact-support
family verbatim (Psi2 bump / Sig2 step basis;
profiles a, m, S, chi; SIGMA-FREE) with the
parameterisation changed to 28 variables: the
physical carrier block (1020's 16, R_w widened to
[3, 24] so the family contains 1025's banked
candidates exactly as its corrector-zero subspace)
PLUS one additive Psi2 CORRECTOR bump per channel
(own amplitude/centre/width). The width clause
binds every component (W >= 0.5). The chi cone is
a hard gate on the built sum (registration 1b's
note). Hard constraints per registration section 2
(realised S_max >= 0.1 measured; both step
orderings hard; cone; no-trapping; centres in
range) — they bind the campaign that never ran;
the reachability read is pointwise (section 4's
scope, annex in section 5).

## 2. Entry controls (stage 0) — ALL PASS, exact

- EC-A (982 doorway): D3 sign 26/26, Type-I
  agreement, margin max diff 0.0 vs the banked
  true-frame route.
- EC-B (no-tails on the enriched basis):
  zero-amplitude jets exactly 0.0 and reads equal
  to literal-zero at diff 0.0; nonzero theta's
  jets exactly 0.0 outside the hull of ALL
  supports (carriers and correctors); S plateau
  exactly constant with correctors off; SET
  outside the hull max |rho| = 0.0.
- EC-C (1020's dense deciding point, reproduction):
  min D3n = -4.115022607991317e-07 at
  r = 5.8406185899, beta = 1, reproduced at diff
  0.0 (bar 1e-12) TWICE — with 1020's own jets fed
  through this route, and with this phase's
  enriched jets (correctors zero); 17/26 Type-I,
  matching the banked 9 non-Type-I.
- EC-D (copy faithfulness): composed derivs vs
  p1020_lib at diff 0.0 (g, dg, d2).
- EC-E (enrichment faithfulness): corrector-zero
  jets == p1020_lib at diff 0.0 on a grid, all
  finite; corrector jets vs finite differences of
  the built values: max abs diff 6.69e-05 (bar
  5e-4, h = 2e-3).
- EC-F (the witnesses read back): 1025's three
  epigraph witness jet vectors fed through this
  phase's pointwise depth route reproduce their
  banked depths at diff 0.0 (bar 1e-9):
  0.48162524917869615 (r = 5.6156185899),
  30.148809567228994 (r = 4.0),
  0.28794279921156596 (r = 5.8656185899). The
  reachability targets are tied to the deciding
  route before any distance is computed.

(Stage 0's first run was poisoned by an
out-of-bounds test theta and a NaN-swallowing
max() — incident I-1027-1; the record above is
the repaired re-run. No banked number rests on
the first run.)

## 3. The reachability read (stage 1)

Metric and bar are registration section 4's:
per channel, d = min over the channel's
parameters of max_j |(triple_j - witness_j)/s_j|,
s the probe-box half-ranges at the address;
d_old over the one-component family (1025's
attainable sets — the premise check), d_new over
the two-component family. PASS requires d_new
<= 0.05 for every channel at both addresses AND
the assembled reached jets reading depth > 0.

| address | channel | witness (v, d1, d2) | d_old | d_new (stage 1) |
|---|---|---|---|---|
| 5.6156185899 | a | (2.835, 0.515, 59.902) | 0.735 | 0.594 |
| 5.6156185899 | m | (1.532, 17.300, -10.122) | 0.307 | 0.300 |
| 5.6156185899 | S | (0.0216, -4.634, 6.902) | 0.288 | 0.285 |
| 5.6156185899 | chi | (1.080, 5.301, -78.076) | 0.891 | 0.840 |
| 4.0 | a | (0.666, 5.791, 1.128) | 0.036 | 8.9e-16 |
| 4.0 | m | (0.1008, 8.009, -11.613) | 0.262 | 0.165 |
| 4.0 | S | (0.0591, 0.990, -1.395) | 0.035 | 9.4e-17 |
| 4.0 | chi | (-0.950, 7.026, -73.065) | 0.711 | 0.711 |

The premise is confirmed and quantified: the
witnesses ARE off the one-component sets
(d_old 0.26–0.89 at the failing addresses; the
two r = 4.0 exceptions, a and S, were already
within the bar with one component — their
witnesses are modest). The enrichment moves
every failing distance down but closes none of
the six.

ASSEMBLED READS (the four channels' best fits
assembled at the address, read through the probe
route): at r = 5.6156185899 the enriched fits
assemble to depth +0.00042 — the family's own
best-fit jets are barely pointwise feasible
there, but they are NOT the witness jets (the
witness reads +0.4816 at that address; the
one-component assembly reads -1.0). At r = 4.0
the enriched assembly reads -0.2218 (witness
+30.1488; one-component assembly -0.4313). The
registered PASS condition fails on the distance
clause at both addresses (and on the depth
clause at r = 4.0).

## 4. The verification (stage 1b) — the distances
## the verdict rests on

Stage 1's minimiser (multi-start least_squares)
is weak on the step channels' multimodal
landscapes — an independent hand fit for S at
r = 5.6156185899 reaches scaled distance 0.145
against stage 1's 0.285 — so before a bound was
banked, the six failing distances were recomputed
with differential evolution + reweighted polish
on a fast scalar triple evaluator (CONTROL: the
fast evaluator reproduces profile_jets at diff
0.0 on 240 random parameter draws). The verified
distance per channel is the MINIMUM of the two
searches (both are valid attainments):

| address | channel | d (stage 1) | d (DE) | d VERIFIED |
|---|---|---|---|---|
| 5.6156185899 | a | 0.594 | 0.536 | 0.536 |
| 5.6156185899 | m | 0.300 | 0.250 | 0.250 |
| 5.6156185899 | S | 0.285 | 0.223 | 0.223 |
| 5.6156185899 | chi | 0.840 | 0.746 | 0.746 |
| 4.0 | m | 0.165 | 0.189 | 0.165 |
| 4.0 | chi | 0.711 | 0.546 | 0.546 |

The two searches agree in magnitude on every
channel; the smallest failing distance (m at
r = 4.0, 0.165) is 3.3x the bar and the largest
(chi at r = 5.6156185899, 0.746) is 15x. The
verdict is insensitive to the residual minimiser
uncertainty.

## 5. The anatomy — what the best fits spend,
## and what they cannot

The DE fits are balanced (the scaled errors
equalise across the three coordinates — the
signature of a point on the attainable set's
frontier, not of a search failure), and in every
failing channel they sit ON the family's bounds:

- a @ 5.6156185899 (d 0.536): the balanced fit
  (1.227, -5.837, +15.52) against the witness
  (2.835, +0.515, +59.90), BOTH amplitudes at the
  cap (A_a = A_aq = 3.0). a2 attains +15.5 of
  +59.9. Stage 1's frontier diagnostic (the one
  that completed): with a and a1 held within the
  bar of the witness, a2 ranges only
  [-2.58, +3.57]. The witness's curvature at its
  value is outside the two-bump frontier by an
  order of magnitude.
- m @ 5.6156185899 (d 0.250): balanced fit
  (1.866, +10.82, +21.99) against
  (1.532, +17.30, -10.12); M at the cap (6.0),
  W_m1 at the floor (0.5). m1 attains 10.8 of
  17.3 — the step's slope-to-height ratio at
  W >= 0.5 plus one bump's slope (<= 10.3) cannot
  stack to 17.3 at m ~ 1.5 with m2 anywhere near
  -10.1.
- S @ 5.6156185899 (d 0.223): balanced fit
  (0.244, -2.711, +16.43) against
  (0.0216, -4.634, +6.902); S_p at the cap (2.0),
  W_S at the floor (0.5). The witness wants the
  shift's slope at a radius where the shift
  itself has essentially vanished (|S1|/S ~ 215);
  a step's slope is bought with its height, and
  the corrector bump's slope at near-zero value
  is bounded by psi'/psi along its shape.
- chi @ 5.6156185899 (d 0.746): balanced fit
  (2.553, +0.808, -16.34) against
  (1.080, +5.301, -78.08); A_chi at its -0.95
  floor, the corrector (A = 2.65) centred exactly
  on the address. chi2 attains -16.3 of -78.1:
  a centred bump's chi2 = -6A/W^2 is paid for
  with chi value = A at the same radius, and the
  fit's chosen W = 1.116 (not the 0.5 floor) is
  the tie in action — at W = 0.5 the curvature
  doubles but so does the value debt.
- m @ 4.0 (d 0.165): best fit m1 = 3.73 of 8.01
  (stage 1) — the same slope budget at smaller
  scale.
- chi @ 4.0 (d 0.546): balanced fit
  (-0.093, +2.156, -27.84) against
  (-0.950, +7.026, -73.06); BOTH components at
  the width floor (W = 0.5), A_chi at its -0.95
  floor, the corrector co-centred. chi2 attains
  -27.8 of -73.1, and even that spend costs the
  value (-0.09 against the cone-edge -0.95) and
  the slope (2.16 of 7.03). The witness sits at
  the cone edge AND at 88% of the probe box's
  chi2 edge simultaneously; no two-bump profile
  at W >= 0.5 holds its value at the edge while
  spending that curvature.

ADMISSIBILITY ANNEX (registration section 4 —
reported, not gating; the attaining profiles are
pointwise fits, not designs): the attaining chi
profile at 5.6156185899 is cone-admissible as a
channel (min 1 + chi = 0.064); at r = 4.0 it sits
exactly at the cone edge (0.0501). The attaining
m profile at 5.6156185899 would trap on its own
(max 2m/r = 1.139 channel-only) and the attaining
S profile peaks at S = 3.06 (carrier + corrector
stacked past either's cap) — the pointwise fits
spend combinations no feasible global design
could bank even where they reach, which they do
not.

## 6. The J3 statement

THE ENRICHED FAMILY'S MEASURED REACH: exact at
a and S at r = 4.0 (d ~ 1e-16, the corrector
supplying the witnesses' triples to machine
precision); distances 0.165–0.746 at the other
six channel-addresses, against the registered
bar 0.05.

THE BINDER, ONE LEVEL DEEPER THAN 1025's: 1025
named the realisable-jet set of the
ONE-component family. The two-component family's
jet set is strictly larger (every failing
distance fell, two channels became exact) and
still bounded away from the witnesses. What the
witnesses spend, in every failing channel, is a
derivative that is large RELATIVE TO THE VALUE
IT SITS ON: a2 = +59.9 on a = 2.84 with a1 ~ 0;
chi2 = -78.1 on chi = 1.08; chi2 = -73.1 on
chi = -0.95 (the cone edge); m1 = +17.3 on
m = 1.53; S1 = -4.63 on S = 0.022. Within the
Psi2/Sig2 genus at W >= 0.5, a component's
(value, d1, d2) at a radius lie on the basis
shape's frontier — |d2| per unit value is
maximal at a bump's centre, where d1 = 0 and the
value is the full amplitude; a step's slope is
proportional to its height. Summing two
same-genus components moves the frontier out
(measured) but does not break the proportionality:
the balanced best fits exhaust the amplitude caps
and width floors and still fall short by
3.3–15x the bar.

THE DIMENSION STILL MISSING (named from that
evidence): VALUE–DERIVATIVE DECOUPLING — a
profile genus whose derivative content at a
point is independent of its value there. Two
forms would supply it, neither in this family:
(i) SUB-FLOOR WIDTHS (W < 0.5): at fixed value,
d1 scales as 1/W and d2 as 1/W^2, so a narrow
component spends derivatives its value does not
have to carry — the narrow-feature direction,
excluded by the one-piece line's width clause
since 1015; or (ii) A DERIVATIVE-SHAPED
COMPONENT: a doublet / Mexican-hat genus whose
value vanishes where its curvature peaks, making
value and curvature independent parameters at a
point. For the step channels the same statement
reads: a slope-carrying component that is not a
step of the same height.

A SCOPE NOTE, on the face: the probe box itself
is built at PAD 1.15 over ONE-component suprema,
so the witnesses' extreme coordinates are free
jets that no one-component family could realise
either (d_old = 0.71–0.89 for chi at both
addresses — 1025's finding). The enrichment
closed part of that gap — the part attributable
to component count — and the remainder is the
genus's value–derivative tie, not the count.
The profile-class question closes AT THIS
ENRICHMENT with that anatomy.

SUCCESSOR CONDITION (posed, not charged): a
family with a derivative-shaped component genus
(form (ii)) is a new mechanism and would re-pose
the reachability read unchanged; form (i)
re-opens the width clause the one-piece line was
built to hold — a parent decision, not priced
here. 1020's other fork (a host whose static
deficit does not sit in the a/chi overlap) is
unchanged and still posed.

## 7. What did not run

The campaign (registration section 5) and the
acceptance (section 6) — stopped by the
registered rule on the reachability failure. The
witness seeds were constructed by the read
(section 4's by-product, banked in the
reachability record) but never polished. No
design was optimised in this phase; no member
record exists; the certificate governor is
untouched.

## 8. Incidents

- I-1027-1 (stage 0, first run): the
  corrector-zero test thetas were built with zero
  corrector WIDTHS — outside the family's bounds
  (W >= 0.5) — which NaN-poisoned EC-C(b)'s read,
  and EC-E(i)'s Python max() silently swallowed
  the NaN and printed a false diff of 0.0.
  Repaired (zero thetas carry valid corrector
  geometry (A, R, W) = (0, 10, 1); the EC-E diff
  is NaN-aware with an explicit all-finite clause
  in the pass condition) and stage 0 re-run to
  ALL PASS exact. No banked record rests on the
  first run.
- I-1027-2 (stage 1's minimiser): stage 1's
  multi-start least_squares proved weak on the
  step channels (an independent hand fit beat its
  S best, 0.145 vs 0.285). The six failing
  distances were therefore verified with a global
  optimiser before the bound was banked
  (section 4); the verified record is the min of
  the two searches per channel.
- I-1027-3 (frontier diagnostics): the
  within-bar frontier interval completed only for
  a2 at r = 5.6156185899 (stage 1:
  [-2.58, +3.57]); the stage-1b penalty form
  found no within-bar point for any of the six
  failing channels (the constrained sets are
  empty or narrower than the penalty form
  resolves) and stage 1's extent search returned
  empty for chi at both addresses and m at
  r = 4.0 on the same constraint. Reported as a
  diagnostic limitation: the naming in section 6
  rests on the verified distances and the
  balanced fits' active bounds, not on the
  frontier intervals.

## 9. Spend

Caps: 200 audits / 200,000 screens / 20,000
refined + certificate governor 15,500.
Final: audits 0, screens 4, refined 0,
cert_refined 0. (The reachability computation is
basis algebra and charges no screens; the only
charged reads are EC-F's and the assembled
pointwise depth reads.) The cap guard never
fired.
