# Phase 1299 — covering the centres: is the disc's side band tileable? (stage-0 kill-test)

**Verdict: K2 FAIL.** Both covers fail on the registered
mode — the centres resist both at k = 1 — and the
obstruction is named and priced below. Cover A (OVERLAP)
converts the + centre at both peak surfaces and its whole
w0 strip, but leaves the − centre of each peak surface at
exactly one offset dose, which is not enough; cover B
(CENTRED THIRD) leaves every centre reading bit-for-bit
as the pair-alone centre — a centred group delivers
nothing that moves the read at its own centre, at any
surface or amplitude. The interference census is empty:
neither cover breaks a single pair-alone pass at either
k. A stage-0 tiling test at sampled strength, at one
side-band neighbourhood on a test host. A tileable side
band would not have been a legal shape; this outcome is
not one either. BREP and 982's member remain NOT
FTL-legal.

## Entry controls (all pass, diff 0.0)

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy
  1.18.1 / mpmath 1.3.0 / sympy 1.14.0 — exact match.
- **EC-1296**: all 12 angle-table rows of
  `p1296_reads.json` reproduced through
  `p1296_lib.audit_cfg` with 1296's exact input strings,
  max abs diff **0.0**.
- **EC-1298**: 1298's port and aim rows reproduced.
  Static spec check equal; cross-route identity re-run
  at the aim ξ and the +5e-5 probe ξ, max abs diff
  **0.0** at both (banked 0.0); FD chain Tcov strings
  equal; FD re-run max abs diffs **2.2164234261849136e-05**
  (h = 2e-6) and **2.211227594658682e-09** (h = 2e-7) —
  exactly the banked floats; all 30 aim rows (6 unwritten
  probes + 24 written rows, k ∈ {1, 4, 16}) re-read at
  max abs diff **0.0**, including the failing centre
  probes at δ = ±1e-4.

## The covers as built

Per surface (ξ of the +peak, −peak and w = 0 surfaces of
1296's χ = 90 configuration; centres formed as
R_C = float(ξ), C± = R_C ∓/± 1e-4 in float arithmetic,
1279/1298's formation), all composed through 1279's
`groups_at` and 1277's `_WrittenCarrier`/`_Host` — 1298's
code path, the centre list the only changed parameter.
Static spec checks (no charge) pass for all 9
(surface × config) combinations: specs equal 1279's group
modulo the centre fields, centres seen with multiplicity
exactly as stated.

- **Pair** (baseline): centres {C−, C+}; 8 writes.
- **Cover A — OVERLAP**: centres {C−, C+, C− + 1e-4,
  C+ + 1e-4} — a second pair formed by adding float
  0.0001 to each pair centre. Its first group sits at
  ~R_C (the aim) and delivers its ±1e-4 offsets onto
  both pair centres; its second group sits at ~R_C +
  2e-4 and delivers a second offset dose onto C+ only.
  16 writes.
- **Cover B — CENTRED THIRD**: centres {C−, C+, C−, C+}
  — one additional banked group centred at each failing
  centre, added to the pair's list (1295's placement (a)
  transplanted: a group centred at the failing address
  itself). 16 writes.

Reads: 1 refined per `audit_cfg` read, β = 1.0, dps 50;
pass = audit_cfg's field (Type-I, min margin ≥ 0,
D3n ≥ F = 1e-8).

## The pair-alone baselines at the new surfaces

1298 read the pair only at the +peak. The −peak pair is
its mirror (flux02 sign flips; the aim converts at
k = 1, margin +5.530, D3n +3.57; centres fail at both k,
D3n −31.2). The **w = 0 pair** (placed at the mid-surface,
the placement 1298's writes never reached) converts the
mid-surface residual at its aim: k = 1 margin **+7.812**,
D3n +2.82 (unwritten aim: s = 0.0374, non-Type-I,
D3n −1.9e-11), and passes ±5e-5, ±1.5e-4 and ±2e-4 at
k = 1 — but its centres fail at both k, reading exactly
as the unwritten host at those addresses (flux02
+0.098/−0.095, im/s 0.91/0.82, s 0.098/0.095,
D3n −0.039/−0.036). The centre hole is surface-blind:
it is the same hole at the surface where the deficit is
~30× smaller.

## Cover A — OVERLAP (k = 1, the deciding amplitude)

| surface | δ | flux02 | im/s | s | Type-I | min margin | D3n | pass |
|---|---|---|---|---|---|---|---|---|
| +peak | −2e-4 | −2.800 | 0.372 | 5.855 | no | — | −1.18 | no |
| +peak | −1.5e-4 | −2.805 | 0.000 | 8.563 | yes | +2.988 | +1.49 | **yes** |
| +peak | −1e-4 (centre) | −2.803 | 0.373 | 5.856 | no | — | −1.19 | no |
| +peak | −5e-5 | −2.804 | 0.000 | 9.787 | yes | +4.301 | +2.22 | **yes** |
| +peak | 0 (aim) | −2.796 | 0.000 | 11.681 | yes | +6.067 | +3.23 | **yes** |
| +peak | +5e-5 | −2.796 | 0.000 | 17.073 | yes | +10.220 | +6.57 | **yes** |
| +peak | +1e-4 (centre) | −2.795 | 0.000 | 11.682 | yes | +6.064 | +3.23 | **yes** |
| +peak | +1.5e-4 | −2.786 | 0.000 | 9.735 | yes | +4.401 | +2.15 | **yes** |
| +peak | +2e-4 (pair-2 centre) | −2.785 | 0.368 | 5.809 | no | — | −1.08 | no |
| +peak | +2.5e-4 | −2.779 | 0.000 | 8.493 | yes | +3.138 | +1.45 | **yes** |
| +peak | +3e-4 | −2.780 | 0.366 | 5.810 | no | — | −1.06 | no |
| −peak | −2e-4 | +2.784 | 0.398 | 5.855 | no | — | −1.78 | no |
| −peak | −1.5e-4 | +2.783 | 0.000 | 8.562 | yes | +2.399 | +1.51 | **yes** |
| −peak | −1e-4 (centre) | +2.787 | 0.399 | 5.855 | no | — | −1.80 | no |
| −peak | −5e-5 | +2.788 | 0.000 | 9.785 | yes | +3.755 | +2.38 | **yes** |
| −peak | 0 (aim) | +2.796 | 0.000 | 11.677 | yes | +5.530 | +3.57 | **yes** |
| −peak | +5e-5 | +2.795 | 0.000 | 17.066 | yes | +9.711 | +7.25 | **yes** |
| −peak | +1e-4 (centre) | +2.795 | 0.000 | 11.677 | yes | +5.536 | +3.57 | **yes** |
| −peak | +1.5e-4 | +2.801 | 0.000 | 9.730 | yes | +3.812 | +2.31 | **yes** |
| −peak | +2e-4 (pair-2 centre) | +2.799 | 0.408 | 5.805 | no | — | −1.81 | no |
| −peak | +2.5e-4 | +2.800 | 0.000 | 8.488 | yes | +2.474 | +1.45 | **yes** |
| −peak | +3e-4 | +2.794 | 0.406 | 5.805 | no | — | −1.78 | no |
| w0 | −2e-4 | +0.187 | 0.000 | 5.835 | yes | +3.917 | +0.761 | **yes** |
| w0 | −1.5e-4 | +0.136 | 0.000 | 8.542 | yes | +5.681 | +1.60 | **yes** |
| w0 | −1e-4 (centre) | +0.091 | 0.000 | 5.835 | yes | +3.937 | +0.753 | **yes** |
| w0 | −5e-5 | +0.043 | 0.000 | 9.765 | yes | +6.514 | +2.04 | **yes** |
| w0 | 0 (aim) | +0.001 | 0.000 | 11.658 | yes | +7.812 | +2.82 | **yes** |
| w0 | +5e-5 | −0.047 | 0.000 | 17.049 | yes | +11.348 | +5.99 | **yes** |
| w0 | +1e-4 (centre) | −0.095 | 0.000 | 11.658 | yes | +7.818 | +2.81 | **yes** |
| w0 | +1.5e-4 | −0.136 | 0.000 | 9.711 | yes | +6.597 | +1.91 | **yes** |
| w0 | +2e-4 | −0.185 | 0.000 | 5.786 | yes | +4.014 | +0.677 | **yes** |
| w0 | +2.5e-4 | −0.230 | 0.000 | 8.470 | yes | +5.799 | +1.43 | **yes** |
| w0 | +3e-4 | −0.281 | 0.000 | 5.786 | yes | +4.003 | +0.679 | **yes** |

**At k = 16, cover A passes all 33 addresses at all
three surfaces** — including the − centres (min margins
+60.791 / +60.195) and the seam addresses (+61.852…
+61.989 at +3e-4). The k = 1 failure is a dose shortfall
at the seam, not a strength failure.

**The dose anatomy (the priced obstruction).** At a
group centre the converting content is the *offset*
delivery of neighbouring groups (a group delivers ~0
second jet at its own centre — 1298's arithmetic). Count
offset doses at k = 1 on the peak surfaces:

- **2 doses → pass at the aim's own level**: the aim
  (the pair's two groups) +6.067 / D3n +3.23; C+ under
  cover A (groups at R_C and R_C + 2e-4) +6.064 / +3.23.
- **1 dose → fail, half-converted**: C− under cover A
  (the group at R_C only) im/s 0.373, D3n −1.19
  (+peak), im/s 0.399, D3n −1.80 (−peak); the same
  signature at every other single-dose address in the
  strip — pair-2's own centre +2e-4 (im/s 0.368/0.408,
  D3n −1.08/−1.81), the outer addresses −2e-4 and +3e-4
  (im/s 0.366–0.408, D3n −1.06…−1.78), and the pair-alone
  −2e-4/+2e-4 rows (im/s 0.368–0.408, D3n −1.08/−1.81).

Cover A as charged is **one-sided**: shifting the second
pair by +1e-4 double-doses C+ and single-doses C−. At
the peak surfaces (deficit s = 2.796) one dose is not
enough at k = 1; at w = 0 (local deficit s ≈ 0.098) one
dose suffices and cover A's strip passes 11/11. The aim
row under cover A is the pair's aim row (the second
pair's first group is centred there and delivers ~0).

## Cover B — CENTRED THIRD (k = 1)

| surface | δ | flux02 | im/s | s | Type-I | min margin | D3n | pass |
|---|---|---|---|---|---|---|---|---|
| +peak | −2e-4 | −2.807 | 0.000 | 11.728 | yes | +5.993 | +3.33 | **yes** |
| +peak | −1.5e-4 | −2.800 | 0.877 | 2.800 | no | — | −34.19 | no |
| +peak | −1e-4 (centre) | −2.795 | 1.000 | 2.795 | no | — | −31.25 | no |
| +peak | −5e-5 | −2.806 | 0.000 | 17.108 | yes | +10.167 | +6.70 | **yes** |
| +peak | 0 (aim) | −2.796 | 0.000 | 23.378 | yes | +14.682 | +11.8 | **yes** |
| +peak | +5e-5 | −2.786 | 0.000 | 17.037 | yes | +10.277 | +6.44 | **yes** |
| +peak | +1e-4 (centre) | −2.795 | 1.000 | 2.795 | no | — | −31.25 | no |
| +peak | +1.5e-4 | −2.788 | 0.881 | 2.788 | no | — | −33.04 | no |
| +peak | +2e-4 | −2.777 | 0.000 | 11.634 | yes | +6.152 | +3.14 | **yes** |
| −peak | −2e-4 | +2.776 | 0.000 | 11.726 | yes | +5.485 | +3.67 | **yes** |
| −peak | −1.5e-4 | +2.787 | 0.863 | 2.787 | no | — | −39.91 | no |
| −peak | −1e-4 (centre) | +2.795 | 1.000 | 2.795 | no | — | −31.21 | no |
| −peak | −5e-5 | +2.786 | 0.000 | 17.102 | yes | +9.667 | +7.38 | **yes** |
| −peak | 0 (aim) | +2.796 | 0.000 | 23.371 | yes | +14.167 | +12.8 | **yes** |
| −peak | +5e-5 | +2.805 | 0.000 | 17.031 | yes | +9.750 | +7.13 | **yes** |
| −peak | +1e-4 (centre) | +2.795 | 1.000 | 2.795 | no | — | −31.21 | no |
| −peak | +1.5e-4 | +2.800 | 0.870 | 2.800 | no | — | −39.00 | no |
| −peak | +2e-4 | +2.807 | 0.000 | 11.628 | yes | +5.589 | +3.47 | **yes** |
| w0 | −2e-4 | +0.180 | 0.000 | 11.706 | yes | +7.724 | +2.97 | **yes** |
| w0 | −1.5e-4 | +0.141 | 0.000 | 2.446 | yes | +1.708 | +0.148 | **yes** |
| w0 | −1e-4 (centre) | +0.098 | 0.911 | 0.098 | no | — | −0.039 | no |
| w0 | −5e-5 | +0.041 | 0.000 | 17.084 | yes | +11.292 | +6.14 | **yes** |
| w0 | 0 (aim) | +0.001 | 0.000 | 23.354 | yes | +15.475 | +11.2 | **yes** |
| w0 | +5e-5 | −0.038 | 0.000 | 17.013 | yes | +11.395 | +5.85 | **yes** |
| w0 | +1e-4 (centre) | −0.095 | 0.823 | 0.095 | no | — | −0.036 | no |
| w0 | +1.5e-4 | −0.138 | 0.000 | 2.410 | yes | +1.782 | +0.121 | **yes** |
| w0 | +2e-4 | −0.177 | 0.000 | 11.610 | yes | +7.885 | +2.68 | **yes** |

At k = 16 the same pattern: everything passes except
the centres, which fail at all three surfaces exactly
as the pair-alone centres (peaks: flux02 ∓2.795, im/s
1.000, D3n −31.2; w0: D3n −0.039/−0.036).

**The centred group is exactly null at its own
centre.** Doubling the centre's (j0, j1) content moves
no deciding field at the centre by more than ~1e-5
(flux02 −2.79519 vs the pair's −2.79520 at +peak,
k = 1; D3n −31.2497 vs −31.2500) — the centre failure
is a *second-jet* failure,
and a centred group cannot deliver a second jet at its
own centre by the banked j0 = j2·w²/2 identity. Cover B
does strengthen what it touches elsewhere (aim +14.682
at k = 1; ±2e-4 converted at k = 1 at the peaks, which
the pair alone fails) — and its ±1.5e-4 rows at the
peaks degrade in D3n (−34.19/−33.04 vs the pair's
−31.8/−31.5) while still failing: degradation texture,
not interference (the pair alone fails there too).

## Interference

**Zero destructive-interference events** — at either k,
under either cover, at any surface, no address that
passes under the pair alone fails under a cover (the
census is in `p1299_verdict.json`). The covers only add.
The K2 basis is centre resistance alone.

## Bars

- **K1p** requires a cover whose k = 1 strip passes at
  all three surfaces with no destructive interference:
  cover A fails at the − centres of both peak surfaces
  (and its own seam addresses −2e-4, +2e-4, +3e-4);
  cover B fails at all six centres. **Does not fire.**
- **K2** requires both covers to fail with a registered
  mode: both fail by centre resistance at k = 1.
  **Fires.** The disc tiling, in the two covers the
  record names, closes at scoping depth.

## The obstruction, named and priced

1. **A group centre is a second-jet hole.** Only a
   neighbour's offset delivery covers it (cover B's
   null result at every surface and k).
2. **The offset dose is quantised at the peaks.** At
   k = 1 against s = 2.796: one dose → im/s ≈ 0.37–0.41,
   D3n ≈ −1.1…−1.8 (fail); two doses → margin +6.06,
   D3n +3.23 (pass). Cover A's +1e-4 shift doses its
   two centres unequally (2 vs 1) — that asymmetry, not
   interference and not scale, is its failure. At
   w = 0's ~30× smaller deficit one dose suffices.
3. **Strength substitutes for dose**: at k = 16 cover
   A passes 33/33. The k = 1 bar is what closes the
   tiling, and k = 1 is the registered weakest
   converting amplitude.

One inference is recorded as inference, not as a read:
in a periodic continuation of cover A (units translated
by 2e-4), the seam addresses single-dosed here would
receive their second dose from the neighbouring unit's
groups by the same arithmetic. That continuation was
not built or read in this phase, and composition across
a full band on this host remains unmeasured; it is a
named remainder, not a result.

## Spend and incidents

{0 audits / 400 screens / 256 refined} — exactly the
plan's projection, vs caps {40 / 120,000 / 6,000}. One
append-only spend file, this phase's own, verified
before first charge; the guard sat inside every charge
path and never fired. Records banked as they completed.
**No incidents.** No pickle. Ledger not touched.

## What remains

- The periodic continuation / a symmetric two-sided
  overlap — the construction the dose arithmetic points
  to — is **not charged here** and would need its own
  registration; this phase's K2 closes only the two
  covers as built.
- Everything 1298 left: the rest of the side band
  beyond this neighbourhood, the front/back hairline
  (the face-carrier question, entry 2526), the rim, the
  other angles, the speed sweep, the continuum defence
  and the realisation question.
- No member standing moved. BREP stands; 982's member
  and BREP remain NOT FTL-legal at every outcome of
  this phase.

Ledger not touched.
