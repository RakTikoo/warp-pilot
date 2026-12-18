# Phase 968 — The Builder-Form Repair

**Verdict: B1 — THE FORM REPAIRS AND THE VARIANT
CARRIES.** On the repaired tail-on variant, the
tail's rising edge reads **decided 0 at both
scopes** — EDGE total 0, sub-R_in total 0, foot
total 0 (the unrepaired variant: 660 gate / 554
β1, 967 E2). The dust band stays collapsed (0/0).
The full recount improves on both predecessors:
**gate 255** (base member 885, unrepaired variant
915), **β1 260** (base 957, variant 814) — the
entire remaining debt is the four standing zones,
at or below the base member's zone counts
everywhere.

**The variant is NOT banked.** The carriage test
(E-966-7 verbatim) refuses on exactly two named
legs: **C3** (the analytic Tier M reads exactly
0.0 at both scopes, not > 0 as posed — the minimum
is attained at the exactly-vacuum radii; no Type-I
point anywhere reads a negative analytic margin,
and the battery-leg Tier Ms are positive) and
**C4** (the FD legality block reads identically
to the unrepaired variant — the standing FD-block
strictness over the member line's zone debt,
untouched by the repair). Every other leg passes,
including all C7 guards and C8 at both scopes.
`p968_member_carried.json` was not written; 943's
member stands.

Registration: `phase968/work/p968_registration.md`
(E-968-1..7), filed before any deciding read; the
entry bars were set from the banked scoping
anatomy (`p968_scoping.json`, jet-level,
non-deciding). Build form: `phase968/work/
p968_lib.py`. Driver: `phase968/work/
p968_driver.py`. No ledger append.
DESK: NO DATA CONTACT.

## 1. The build form (E-968-1)

**p968-deviation-slaving-mr** = build940 (the
p940 form, imported unchanged) followed by the
carrier repair on a copy of the built object; the
state is 966's variant (z[0] := 0.0) verbatim, and
_S, _rho, _ap and every other attribute are the
p940 builder's own:

- **(iii) m vanishing below R_in.** The _m PPoly
  coefficients of every interval entirely below
  R_in = 1.0 (a grid knot; 4,000 intervals) are set
  to zero. The grid data below R_in are exactly
  0.0 (verified at entry) — the undershoot 967
  convicted (m1 = −6.45e-44 at 0.9906185899) was a
  property of those intervals' polynomials, not
  of the data. Every interval above R_in is
  bit-identical to the banked carrier.
- **(i) The lapse as deviation.** The deviation
  data on the builder grid are dev(r) =
  ∫_{R_in}^r a1s, computed by integrating the
  slaving field itself — never by differencing
  the banked O(1)-offset lapse values, whose foot
  variation (~1e-17 against a(R_in) =
  −0.6305366036912128) is already absorbed below
  one ulp. The deviation is splined on the grid
  and the anchor a(R_in) folded into the PPoly
  constant coefficients: the exact-arithmetic
  spline of the offset data, computed without the
  offset solve.
- **(ii) The slaving imposed.** a1s =
  mv/(r(r−2mv)) is the slaving field of the
  *repaired* m carrier, so the carried (a1, a2)
  track the slaving pair (a1s, a2s) (967's A1
  formulas) instead of the banked spline's
  ulp-floor residuals. The lapse carrier receives
  the same below-R_in piece surgery — its
  intervals below R_in carry exactly (a_foot, 0,
  0) — so no deviation-spline undershoot survives
  one level down (the prototype without the
  surgery carried a2 ~ 2.6e-42 below R_in; with
  it, exactly 0.0).

## 2. Entry controls (E-968-2) — all pass

Reproductions (same path, diff 0.0): (i) the
tail-off state is canon-equal to 943's banked
member state; (ii) the doorway D3 through 961's
path = −3.0900938568023586e-05 at diff 0.0; (iii)
945's Tier M through 933's monitor =
+2.1587227421150733e-07 / +8.315388894943352e-08
at diff 0.0; (iv) 966's two spot adjudications
reproduce 961's banked rows; (v) the base
variant's f64 TIER1 rows through build940
reproduce 966's banked scan exactly.

(vi) COMPARISON (the repair is representation-
only): jets of build968 vs build940 on the
variant at the 1,398 comparison radii
(r ≥ 1.5156185899 — above R_in, outside both
defect regimes): |Δav| = 2.51e-11 (bar 1e-9),
|Δa1| = 1.15e-11 (bar 2e-10), |Δa2| = 8.93e-9
(bar 1e-7) — at the banked form's own bulk
slaving-residual scale (1.14e-11 / 8.87e-9,
measured in the scoping anatomy); Δ(mv, m1, m2,
sv, s1, s2) = 0.0 exactly (reproduction legs).

(vii) SELF-CONSISTENCY: carried vs slaving jets
of the repaired m — foot radii |a1 − a1s| ≤
4.05e-21 (bar 1e-19), |a2 − a2s| ≤ 9.65e-17 (bar
1e-15), max δp_t/ρ = 0.0162 (bar 0.05); edge
radii |a2 − a2s| ≤ 1.12e-16 (bar 1e-14).
SUB-R_in EXACTNESS: at all eight sub-R_in sample
radii, a1 = a2 = mv = m1 = m2 = 0.0 exactly and
av equals the banked av at diff 0.0.

## 3. The edge read (E-968-4) — clears

Decided in 965's uniform form at both scopes
(44 flagged radii mp-adjudicated, none in the
edge range; carried flagged: none):

| | gate | β1 |
|---|---|---|
| EDGE decided | **0** | **0** |
| sub-R_in decided | **0** | **0** |
| foot (r ≥ R_in) decided | **0** | **0** |
| unrepaired variant EDGE | 660 | 554 |

Both of 967's binding channels are closed by
their named cures: the lapse channel (regimes
(α) and (β)) by the deviation carrier with the
slaving imposed — the carried a2 now tracks the
slaving a2 to ≤ 1e-16 across the edge, against
the banked spline's 4.2e-9 residual — and centre
regularity by the m piece surgery (the sub-R_in
jets are exactly zero, where the banked carrier
read 182/182 bad directions in every one of 967's
26 candidates). 967's bound is confirmed at its
stated scope — it was a bound on the p940 form's
representation, and the geometry was never
bounded: the surgery's prediction (the same radii
pass at both speeds with slaving jets) is now the
decided read of a built form.

## 4. The recount beside 885/957 (E-968-4)

| | gate repaired | gate base | β1 repaired | β1 base |
|---|---|---|---|---|
| total | **255** | 885 | **260** | 957 |
| doorway | 73 | 74 | 78 | 78 |
| band_left | 78 | 78 | 78 | 78 |
| band_right | 52 | 52 | 52 | 52 |
| cf_17p4 | 52 | 52 | 52 | 52 |
| band (1.9, 2.9) | **0** | 629 | **0** | 697 |
| other beyond band | **0** | 0 | **0** | 0 |
| exposure set | 125 | 126 | 130 | 130 |

Against the unrepaired variant (915 / 814): the
edge's 660 / 554 are gone and nothing moved
anywhere else — zones reproduce or improve on
both predecessors at every zone and scope, the
exposure set holds (125 ≤ 126, 130 ≤ 130), and
no radius outside band ∪ zones worsened against
961's banked base rows (guard C7(a)).

## 5. The battery (E-966-6 form) — re-read in
full, nothing carried over

- floors924 **holds** at spent [] (C1 ✓).
- SET legs exactly clean (β1 set fractions 1.0 at
  both spacings, gate_count 0); refined legs
  exactly 1.0 both scopes (C2 ✓). FD step legs
  0.9978118161925602 both scopes.
- Tier M, battery-leg form (933's monitor path):
  **positive at both scopes** — gate
  +2.111252044607689e-07, β1
  +9.687538965487379e-08.
- Tier M, analytic form (961's path): **exactly
  0.0 at both scopes** (set and dense alike, the
  minimum on the NEC margin). The variant's
  negative interior reading (−1.379e-10 gate /
  −2.594e-11 β1) is gone — no Type-I point reads
  a negative analytic margin anywhere; the
  minimum is attained at the exactly-vacuum radii
  (the zero tensor: Type-I, every margin exactly
  0), which the strict C3 bar (tier_M > 0) does
  not admit. C3 fails on that leg alone (§6).
- β=1 legality block, FD second path: **reads
  identically to the unrepaired variant** —
  typeI_frac_sig 0.9700097370983447 (h = 0.01875)
  / 0.9978118161925602 (h = 0.009375), margin
  minima NaN (non-Type-I points inside the
  significant set). The block's significant set
  does not sample the edge's decided structure;
  its reading is the standing zone debt of the
  member line in FD form, unchanged to all
  printed digits by a repair whose metric-value
  inputs move by ≤ 2.5e-11. C4 fails on that leg
  (§6). Shell clause **clears** (NEC eig min
  +1.0022666925251657e-07 at r = 4.0, β = 1;
  C4_shell ✓); eigenvalue clause **clears**
  (C5 ✓).
- F11 **holds** (C6 ✓): R_STAR = 4.5156185899
  strictly inside the shelf (4.3006185899,
  4.6806185899), anchor mp-clean (decided 0 at
  β1), no onset on any rung β = 1.0–2.0 — outcome
  GONE, as for the variant and the base member.

## 6. Carriage — REFUSED on C3 and C4

C1 ✓, C2 ✓, **C3 ✗** (analytic Tier M = 0.0,
§5), **C4 ✗** (FD legality block, §5), C4_shell
✓, C5 ✓, C6 ✓, **C7 ✓ in full** ((a) no
displacement, (b) zone totals ≤, (c) cluster
block 0 and R_NUC 0 at both scopes, (d) no
carried flagged at either scope, (e) totals
confirm), **C8 ✓ at both scopes** (band 0 <
629/697, zones ≤, exposure ≤, totals ≤). With
two legs failing, the repaired variant is not a
member under E-966-7 as posed. Neither failing
leg is an edge leg: C3's bar is strict positivity
against an exactly-zero vacuum minimum, and C4's
FD form reads the zone debt the repair was never
charged to move (the zones' decided debt is the
lineage's standing remainder, 255/260, identical
in kind to the base member's). Whether either
form should be re-posed is the parent's call, not
this phase's; both are recorded here at full
precision for that judgement.

## 7. Disposition

The builder-form question 967 posed is decided:
the edge bound was representation, and the
repaired form carries the variant's edge clean
at both scopes. The repaired variant stands in
this phase's records as the decided B1 object —
edge 0/0, band 0/0, totals 255/260, refused
banking on C3/C4 as named — and 943's terminal
member remains the lineage's banked best. The
programme's long-standing representation question
(cf. 874/882 on the 841 base) has its first
causally-proven cure on this line: deviation
carriage for O(1)-offset profiles, slaving
imposed in the builder, and support-edge piece
surgery for the mass.

## 8. Spend and record

Audits 8/60, screens 3,257/15,000, refined
1,196/2,500 — inside every cap; the adjudication
budget guard (2,340) was not approached (44 radii
adjudicated, all flagged radii decided, none
carried). Files: `p968_scoping.json`,
`p968_entry.json`, `p968_scan.json`,
`p968_adjudications.json`, `p968_recount.json`,
`p968_edge.json`, `p968_battery.json`,
`p968_carriage.json`, `p968_spend.json` (+
per-stack spend files), this memo,
`p968_verdict.json`. Registration, lib and
driver in `work/`. No ledger append.
