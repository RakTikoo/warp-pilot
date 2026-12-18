# Phase 966 — The Tail-On Variant

**Verdict: T1 — THE BAND COLLAPSES.** The dust band (1.9 < r < 2.9)
of 943's terminal member, decided in 965's uniform form, reads
**0 at gate scope and 0 at β1 scope** for the tail-on variant
(base: 629 / 697). The band read is complete at both scopes.

**The variant is NOT banked.** The carriage test fails, on named
legs: the debt the switch removes from the band reappears inside
the member, on the live tail's own rising edge. 943's member
stands.

Registration: `phase966/work/p966_registration.md` (E-966-1..9),
filed before any deciding read. Driver:
`phase966/work/p966_driver.py`. No ledger append.

## 1. The construction (E-966-2)

The variant is `state_comp940()` with **z[0] := 0.0 exactly**,
everything else verbatim. z[0] is c[0], the innermost grading
coefficient of the member's GradedProcaccia16P density
φ = exp(Σ c_k B_k) over [R1, R2] = [8.265634783213315,
21.734365216786685]; banked c[0] = −273462877241.52594. At
r = R1, B_0 = 1 and every other B_k = 0, so φ(R1) = exp(c[0]):
the banked value switches the inner tail off (φ ~ 1e-119), and
c[0] = 0 makes it exactly 1 — the tail on, in the build form's
own terms, one coefficient, nothing else moved. rho0 moves
0.000463923 → 0.000463819 under the fixed-M renormalisation
(M = 6.112886 both). 951 named c[0] alone as the switch; its
(c[0], c[1]) ladder is not the variant.

## 2. Entry controls (E-966-3) — PASS, all diff 0.0

(i) tail-off state canon-equal to 943's banked member state
lists; (ii) doorway D3 (r = 4.2906185899, dir 0, β = 1) =
−3.0900938568023586e-05, 961's banked value, through 961's own
path; (iii) Tier M gate +2.1587227421150733e-07 / β1
+8.315388894943352e-08, 945's banked values, through the same
monitor path; (iv) spot adjudications: 2.6906185899 @β1 == 26
and 2.5406185899 @gate == 961's banked row, classify_mp at
900's exact instrument, true abscissae.

## 3. The band read (E-966-4) — collapses to exactly 0

Uniform decided form (E-965-2 verbatim) at both scopes over all
1,627 extended radii. The variant's band f64 sum is 0 at both
scopes; the four flagged band radii per scope (the watch-listed
2.6406185899, 2.6906185899, 2.7509739290, 2.8009739290) were
mp-adjudicated first in the registered priority order and read
decided 0 at both scopes. The band's worst f64 margin is now
positive: SEC +9.34e-10 (gate), +3.39e-10 (β1) — against the
base's decided worst of −1.05e-10 / −2.46e-11 at r = 2.5406185899.
951's attribution is confirmed exactly: the band was the
c[0]-switched-off tail's footprint.

Dose probes (Stage-P screens of the band only, f64): the
collapse is robust across the switch neighbourhood — (c0, c1) =
(0, 0), (+1, base c1), (+1, +1), (−1, base c1) all read band
0/0 at both scopes.

## 4. The recount beside 885/957 (E-966-6)

| | gate variant | gate base | β1 variant | β1 base |
|---|---|---|---|---|
| total | **915** | 885 | **814** | 957 |
| doorway | 73 | 74 | 78 | 78 |
| band_left | 78 | 78 | 78 | 78 |
| band_right | 52 | 52 | 52 | 52 |
| cf_17p4 | 52 | 52 | 52 | 52 |
| band (1.9, 2.9) | **0** | 629 | **0** | 697 |
| other beyond band | **660** | 0 | **554** | 0 |
| exposure set (6 true abscissae) | 125 | 126 | 130 | 130 |

Zones reproduce or improve on the base everywhere; the exposure
set holds (125 ≤ 126, 130 ≤ 130; 2.6406185899 now decided 0).
β1's total improves by 143. Gate's total worsens by 30 — because
of §5. β1's recount carries ten flagged radii at their f64
counts under the registered budget guard (named in the verdict
JSON: the 12.55–12.62 cf-edge radii, 17.4906185899,
17.5906185899, and the four cluster radii incl. R_NUC
24.2156185899, whose f64 count is 0 as in every prior read);
gate's recount is fully adjudicated (50/50 flagged radii).

## 5. The anatomy — the debt moved to the tail's own edge

The live tail is itself a transition. Its smoothed rising edge
fills r ∈ [0.8906185899, 1.500973929] with dust-scale structure
whose boosted SET fails in the same decided form: **660
decided-bad directions over 28 radii at gate, 554 over 26 radii
at β1**, every flagged one mp-confirmed at 900's exact
instrument (26/26 at the radii nearest R_in, partial counts
through the edge). The variant's worst decided margins sit
there: SEC −1.379e-10 at r = 1.500973929 (gate), DEC −2.594e-11
at r = 1.2156185899 (β1) — the same dust scale as the band's
were. This is 944's mechanism at a new address: a near-vacuum
transition interior whose flux beats its capacity. The switch
did not fail; it relocated the transition the audit was always
going to charge for, from the tail's absence to its presence.

Named successor question (not charged here): the tail's edge
shape is the new construction address — a rise that completes
inside a flat shelf (the coverage law's form) or below the
first sample radii is the shape a successor would test.

## 6. The battery (E-966-7) — re-read in full, nothing carried over

- floors924 **holds** at spent [] (C1 ✓).
- SET legs exactly clean (β1 set fractions 1.0 at both
  spacings, gate_count 0); refined legs exactly 1.0 both
  scopes (C2 ✓). FD step legs 0.9978118161925602 both scopes.
- Tier M: battery-leg form positive at both scopes — gate
  +2.1112529481866075e-07 (base +2.1117244022261854e-07), β1
  +9.687531034588189e-08 (base +8.315388894943352e-08, improved).
  **Analytic form (945's path, the entry-control path):
  NEGATIVE at both scopes** — gate −1.3789801585164503e-10,
  β1 −2.5942840013249515e-11 — the dense analytic grid reads
  the §5 interior. C3 fails on the banked value's own path.
- β=1 legality block: does **not** pass in full (C4 ✗) — the
  decided debt form reads bad_total 26 at β1 (one in-scope
  radius, in the new interior). Shell clause **clears**
  (NEC eig min +1.0020432649211573e-07 at r = 4.0, β = 1);
  eigenvalue clause **clears** (C5 ✓).
- F11 **holds** (C6 ✓): R_STAR = 4.5156185899 strictly inside
  the shelf (4.3006185899, 4.6806185899), anchor mp-clean
  (decided 0 at β1 in the recount adjudications), no onset on
  any rung β = 1.0–2.0 — outcome GONE, as for the base member.

## 7. Carriage — REFUSED

C7 guards: (b) zone totals ✓ and (c) cluster ✓ (cluster block 0,
R_NUC 0, both scopes); **(a) fails** (the §5 radii worsened from
base 0), **(d) fails** (decided-bad outside band ∪ zones, the
same set), **(e) fails** (gate total 915 > 885). C8 fails at
gate scope (β1 passes: band 0 < 697, zones ≤, exposure ≤,
total 814 ≤ 957). With C3 and C4 also failing, the variant is
not a member. `p966_member_carried.json` was not written.
943's terminal member remains the standing best; the variant
stands fully recorded in this phase's results as the decided
T1 object: the band is the tail switch's footprint, and the
switch is not free.

## 8. Spend and record

Audits 8/60, screens 3,330/15,000, refined 2,340/2,500 (the
registered budget guard stopped β1 adjudications at instrument
refined 2,340, reserving the F11/battery headroom; F11 needed
no mp adjudications — all rungs f64-clean). Files:
`p966_entry.json`, `p966_scan.json`, `p966_adjudications.json`,
`p966_recount.json`, `p966_battery.json`, `p966_carriage.json`,
`p966_spend.json` (+ per-stack spend files), this memo,
`p966_verdict.json`. Registration and driver in `work/`.
No ledger append.
