# Phase 1327 — the narrow pair: does a tighter geometry escape the shell?

**Verdict: BETWEEN BARS, reported as measured — and K2's letter is
simultaneously satisfied.** No stated width/dose is clean, so K1p fails.
But the landing is not a bare failure: the race 1325 named is decided on
both horns, at different widths. At half-width 5e-5 the combined cover
passes all 8 deciding addresses — the only all-8 configuration of the
twenty — but its shoulders reappear on the far ring and break seven
B0-passing addresses, including the far half-step control. At half-width
2.5e-5 the shoulders are gone (zero breaks in seven of ten
configurations, including both combined covers) but the delivery has
fallen with the width: the best narrow cover, W25CK16 at 36/39, leaves
the cluster top short and actively deepens the far minus-span address.
There is no width in the stated ladder where sufficient delivery and
contracted shoulders coincide. Per K2's letter, the shell is a property
of the pair family across widths, characterised below, and the face's
remainder rests pending a re-spaced tiling (a larger construction, not
charged here).

## Entry controls (all reproductions at diff 0.0)

- **EC-STACK:** python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 / mpmath
  1.3.0 / sympy 1.14.0 — exact match with the lineage record.
- **EC-1325:** 1325's B0 baseline 33-address record and the S5 and C4
  configurations (99 rows) reproduced through 1325's own code path
  (`p1325_lib.covered_host` + `audit_face_w`), max abs diff **0.0** on
  every compared field.
- **EC-1310:** the test centre's 6 tiling rows of `p1310_reads.json`
  re-read through 1310's tiling exactly as built, max abs diff **0.0**.

## The pose (as stated in the plan, before building)

At 1310's tiling around 1325's test centre (w = 0.0019, pair 82's
plus-centre), add aimed pairs exactly as 1325 did — aim at a convicted
address, group spec verbatim, jets scaled by k_add — but with the pair's
centres at aim ± hw for **hw ∈ {5e-5, 2.5e-5}** in place of 1325's 1e-4.
Doses **k_add ∈ {4, 16}** (1325's ladder verbatim; the resident tiling
never re-dosed). Twenty configurations: per (width, dose), four singles
(one narrow pair per convicted aim: 0.00188, 0.001875, 0.00187,
0.001825) plus the combined all-four-pairs cover. Every configuration
was read at **39 addresses** — 1325's 33 plus a 6-address guard
extension from the plan's stated rule (the narrow pairs' centres and
their ±2.5e-5 shoulders not already in the 33: 0.00182, 0.00183,
0.001845, 0.001855, 0.001895, 0.001905; recomputed programmatically in
the pose driver and asserted equal to the stated list before any pose
charge). Each configuration's no-charge static spec check passed before
its charge. A control is broken if any B0-passing address (of the 39)
fails.

## The baseline grew: the shell is 10 of 39, not 8 of 33

The guard reads under the bare tiling (B0G) found two more failing
addresses: **0.00182 (−113.47) and 0.00183 (−33.16)**, both DEC-bound,
Type-I. The failing set at this centre on the 39-address sample is a
contiguous span 0.00177–0.00188 around pair 82's minus-centre and aim,
plus the 0.001725 outlier (0.001725, 0.00177, 0.001775, 0.00178,
0.00182, 0.001825, 0.00183, 0.00187, 0.001875, 0.00188). The other four
guard addresses pass under B0 (+13.53 to +38.53). The deciding set for
the bars remains the registered 8; the two extensions are reported on
the verdict's face, and a configuration leaving one failing is not
clean under the plan's pre-stated rule.

## The race, measured on both horns

**The delivery falls with the width.** A single k = 16 pair's margin at
its own aim (aims in the order 0.00188 / 0.001875 / 0.00187 / 0.001825):

| hw | own-aim margins, single pair, k = 16 |
|---|---|
| 1e-4 (1325) | +50.41 / +67.73 / +98.40 / +76.00 — all pass |
| 5e-5 | −80.57 / −49.89 / +1.54 / −39.04 — one bare pass |
| 2.5e-5 | −115.81 / −85.13 / −30.86 / −74.28 — none pass |

The pair's aim delivery is formed by its two groups' separation; as the
separation narrows the pair tends to the centred form whose centre
delivery 1299 measured exactly null. At k = 4 the same monotone fall
holds (no single pair passes its own aim at either narrow width).
Only in combination do the narrow pairs deliver: at 5e-5 the four
pairs' fields overlap enough that the combined k = 16 cover passes
the whole cluster; at 2.5e-5 even the combination falls short at the
top.

**The shoulder contracts — but at 5e-5 it reappears one ring out.** At
hw = 5e-5 the near controls 1325's cover broke are safe in *every*
configuration: the centre and the resident aim never break, and their
margins improve (to +222.5 and +364.9 under W50CK16). Narrowing did
pull the shoulder off them, exactly as hoped. But every hw = 5e-5
configuration breaks B0-passing addresses farther out, 6.5e-5 to
2.3e-4 from the nearest aim: the **far half-step control 0.00165
breaks in all ten** (to −1430.9 under W50CK16), together with the
0.001745/0.00175/0.001755 span below the minus-centre and the
0.001955/0.001995/0.002005 addresses above the cluster; the
0.001825-aimed single instead breaks the plus-side ring
(0.00194–0.001955, including the + half-step at −499.3 at k = 16). All
64 broken rows across the phase are DEC-bound, Type-I, and grow with
dose. At hw = 2.5e-5 the contraction completes: seven of ten
configurations break nothing at all. The exception is again the
0.001825-aimed pair, which still reaches 0.00197/0.001975/0.00198
(−185.3/−377.1/−474.7 at k = 16).

## The two best configurations

- **W50CK16** (hw 5e-5, four pairs, k = 16) — the only all-8
  configuration: the deciding 8 pass at +76.5 to +296.0 (SEC-bound),
  both guard extensions cured (+168.9, +171.4), 32/39 overall. It
  fails K1p on breaks: seven B0-passing addresses fail, worst the far
  half-step control 0.00165 at −1430.9 (DEC, D3n 30796).
- **W25CK16** (hw 2.5e-5, four pairs, k = 16) — the best
  configuration overall at **36/39 with zero breaks**: both guard
  extensions cured (+66.3, +74.9), five of the 8 pass (+24.6 to
  +436.1), every named control strongly positive (centre +130.2,
  resident aim +264.8, half-steps +371.4 and +82.5). The three still
  failing: **0.001875 at −1.06** (a near-tie — D3n 0.00053, the
  address sits essentially on the boundary), **0.00188 at −19.2**, and
  **0.001725 at −956.6, actively deepened** from its B0 debt of
  −98.15: the combined narrow pairs push the far minus-span address
  down while lifting the cluster middle. At k = 4 the same cover
  (W25CK4) also breaks nothing but passes only 3 of the 8, with
  0.001725 already deepened to −312.8.

Full per-configuration results (all 8 deciding addresses, all breaks,
the controls) are in `p1327_verdict.json`; all 780 configuration rows
are Type-I, and the still-failing deciding rows are DEC-bound in all
but one row (W50S4K4 at 0.00177, SEC-bound at −1.54, itself a
near-tie).

## What this closes, and what remains

Covers on the anchor record are now **four for four negative**, each
for a measured reason: the centred third (1299, exactly null at the
centres), the two-dose chain (1311, pays at the aim doses only by
breaking its own neighbours), the aimed pair at the tiling's width
(1325, delivery sufficient, shoulder breaks the near controls), and
the narrow pair (1327: at 5e-5 the delivery suffices only in
combination and the shoulder reappears on the far ring; at 2.5e-5 the
shoulder is gone but the delivery has fallen with the width). The
shell at this centre is a property of the pair family across widths,
not of the 1e-4 width alone.

Per K2's letter, the face's remainder rests pending a **re-spaced
tiling** — a larger construction, not charged here and not priced
(successor pricing is K1p's branch). The facts a re-spaced tiling
would have to respect are banked here: the failing span at this centre
is 10 of 39 sampled addresses; a pair's aim delivery is formed at
~1e-4 separation and collapses as the separation narrows; a pair's
shoulder reaches ~8e-5 from its centres at k = 4 and farther at
k = 16, on both sides of the cluster.

Scope, as registered: a kill-test at one centre of a test disc at
β = 1.0, sampled strength. Nothing here uses or seeks negative energy
or any sector outside the live list. BREP and 982's member remain
**NOT FTL-legal** at every outcome.

## Spend and incidents

891 refined total (EC 105 = EC-1325 99 + EC-1310 6 + EC-STACK 0; pose
786 = B0G 6 + 20 configurations × 39), exactly the plan's projected
total, against caps {40 audits / 120,000 screens / 3,000 refined};
0 audits, 0 screens. One append-only spend file
(`phase1327/results/p1327_spend.jsonl`), verified as this phase's own
before the first charge; the cap guard read the cumulative file inside
`charge()` on every charge path, each charge appended before the reads
it guarded; every configuration's static spec check passed before its
charge; records banked as they completed. Both drivers ran detached
under setsid. **No incidents.** The ledger was not touched.
