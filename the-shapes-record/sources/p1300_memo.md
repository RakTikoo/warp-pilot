# Phase 1300 — the periodic two-dose chain: is the disc's side band tileable under continuation? (stage-0 kill-test)

**Verdict: K1p POSITIVE.** The dose arithmetic closes
under continuation. The chain — three cover-A units
whose base pairs are centred at R_C, R_C + 2e-4,
R_C + 4e-4, composed by 1299's route onto the disc
host — passes the interior (middle) unit's **every
read address at k = 1 at all three surfaces** (min
margin +10.0, min D3n +6.2 across the strip — not
hairline passes), shows **zero destructive
interference** at k = 16 (and k = 1) against 1299's
banked pair-alone and cover A baselines, and its
end-unit control **fails exactly as predicted**: the
outer centre, the chain's only single-dose address,
fails at both peak surfaces with 1299's single-dose
signature (im/s 0.373 / D3n −1.19 at +peak; 0.399 /
−1.80 at −peak) and passes at w = 0, where one dose
suffices. The disc's side band is tileable at
scoping depth by the periodic two-dose rule. A
stage-0 tiling test at sampled strength, at one
side-band neighbourhood on a test host. A tileable
side band is not a legal shape: the front/back
hairline (entry 2526), the rim, the rest of the
band, other angles, the speed sweep, the continuum
defence and realisation all remain. BREP and 982's
member remain NOT FTL-legal.

## Entry controls (all pass, diff 0.0)

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy
  1.18.1 / mpmath 1.3.0 / sympy 1.14.0 — exact match.
- **EC-1299**: all 66 cover A rows of
  `p1299_reads.json` (3 surfaces × 2 k × 11
  addresses) plus cover B's six k = 1 centre rows
  reproduced through `p1296_lib.audit_cfg` with
  `p1299_lib`'s builders, max abs diff **0.0** on
  every compared field. The named rows are among
  them: cover A +peak k = 1 δ = +1e-4 (the passing
  two-dose centre, margin +6.064 / D3n +3.23) and
  δ = −1e-4 (the failing one-dose centre, im/s
  0.373 / D3n −1.19).
- **EC-1298**: 1299's procedure verbatim — the port
  (static spec check equal; cross-route identity
  0.0 at the aim ξ and the +5e-5 probe ξ; FD chain
  Tcov strings equal; FD max abs diffs equal to the
  banked floats at h = 2e-6 / 2e-7) and all 30 aim
  rows at diff 0.0, including the failing centre
  probes.

## The chain as built

Per surface (ξ of the +peak, −peak and w = 0
surfaces of 1296's χ = 90 configuration, 1299's
formation), unit origins O1 = R_C, O2 = R_C + 2e-4,
O3 = R_C + 4e-4 in float arithmetic; each unit's
centre list is 1299's coverA recipe formed on its
origin, (O − 1e-4, O + 1e-4, O, O + 2e-4). The chain
centre list is the concatenation — 12 groups,
48 writes — composed through `p1299_lib.written_host`
(1279's `groups_at`, 1277's `_WrittenCarrier`/`_Host`
onto 1253's all-carrier host); no write number
re-typed. Group centres (δ rel. R_C, with
multiplicity): −1e-4 ×1, 0 ×1, +1e-4 ×2, +2e-4 ×2,
+3e-4 ×2, +4e-4 ×2, +5e-4 ×1, +6e-4 ×1 — a group at
every 1e-4 lattice step, the interior positions
doubled by the unit overlaps. Static spec checks
pass at all three surfaces (specs equal 1279's group
modulo the centre fields; centres seen with
multiplicity exactly as stated), and unit 1's list
is float-identical to 1299's cover A list. Reads:
1 refined per `audit_cfg` read, β = 1.0, dps 50;
pass = audit_cfg's field (Type-I, min margin ≥ 0,
D3n ≥ F = 1e-8).

## The interior unit (k = 1, the deciding amplitude)

All 11 strip addresses pass at all three surfaces.
+peak shown; −peak mirrors (flux02 sign flips);
w0 below.

| δ (rel. R_C) | class | flux02 | im/s | s | min margin | D3n | pass |
|---|---|---|---|---|---|---|---|
| 0 | seam midpoint | −2.804 | 0.000 | 17.554 | +10.515 | +6.99 | **yes** |
| +5e-5 | offset −1.5e-4 | −2.807 | 0.000 | 25.653 | +16.168 | +14.2 | **yes** |
| +1e-4 | centre C− | −2.803 | 0.000 | 17.555 | +10.512 | +6.99 | **yes** |
| +1.5e-4 | offset −5e-5 | −2.802 | 0.000 | 26.877 | +17.023 | +15.5 | **yes** |
| +2e-4 | aim | −2.792 | 0.000 | 23.380 | +14.677 | +11.8 | **yes** |
| +2.5e-4 | offset +5e-5 | −2.790 | 0.000 | 34.163 | +22.011 | +24.4 | **yes** |
| +3e-4 | centre C+ | −2.788 | 0.000 | 23.380 | +14.675 | +11.8 | **yes** |
| +3.5e-4 | offset +1.5e-4 | −2.777 | 0.000 | 26.825 | +17.101 | +15.2 | **yes** |
| +4e-4 | seam midpoint | −2.773 | 0.000 | 17.508 | +10.590 | +6.81 | **yes** |
| +4.5e-4 | outer | −2.766 | 0.000 | 25.583 | +16.272 | +13.8 | **yes** |
| +5e-4 | outer (unit-3 group) | −2.765 | 0.000 | 17.508 | +10.592 | +6.81 | **yes** |

−peak: margins +10.015…+21.506, D3n +7.49…+25.9,
all pass. w0: margins +11.611…+22.555, D3n
+6.19…+23.8, all pass. Strip minima at k = 1:
margin +10.512 (+peak) / +10.015 (−peak) / +11.611
(w0); D3n +6.81 / +7.49 / +6.19. The two centres —
the addresses that failed under every 1299
configuration — pass at +10.512/+14.675 (+peak),
and the seam midpoints at +10.515/+10.590. The
mechanism is 1298's, tiled: flux02 is untouched
(≈ ∓2.79 at every address) while the diagonal
block grows (s 17.5–34.2) — the flux is buried
under a legal diagonal, not cancelled, and the
burial now covers the centres and seams because
every interior address sits within offset-delivery
range of two or more groups. At k = 16 the
interior strip passes 11/11 at all three surfaces
(min margins +182.7…+183.6).

## The end-unit control (k = 1, under the full chain)

The registered prediction lands on every clause:

- **Outer centre δ = −1e-4, +peak**: non-Type-I,
  im/s **0.373**, D3n **−1.19** — 1299's single-dose
  signature, inside the stated bands ([0.30, 0.45],
  [−2.0, −1.0]).
- **Outer centre δ = −1e-4, −peak**: non-Type-I,
  im/s **0.399**, D3n **−1.80** — same signature.
- **Outer centre δ = −1e-4, w0**: **passes**,
  margin +3.937, D3n +0.753 — one dose suffices at
  w0's ~30× smaller deficit, as in 1299.

The secondary predictions land too: δ = −2e-4 (one
dose) fails at both peaks with the same signature
(0.372/−1.18; 0.398/−1.78), and δ = −1.5e-4 passes
at both peaks. Texture worth banking: the control
strip's reads at δ ≤ 0 reproduce 1299's cover A
rows essentially digit-for-digit (δ = −1e-4:
im/s 0.373 / D3n −1.19, cover A's own numbers;
δ = −1.5e-4 margin +2.988, cover A's +2.988) — the
distant units deliver nothing measurable at those
addresses, consistent with the banked ~0 delivery
at distance ≥ 2e-4; from δ = 0 rightward the reads
strengthen as unit 2's doses arrive (δ = 0 margin
+10.515 vs cover A's +6.067). The control's only
failures anywhere are the two single-dose addresses
at the two peak surfaces — exactly the addresses
the arithmetic starves.

## Interference

**Zero destructive-interference events** — at
k = 1 and k = 16, for the interior and control
units, against both banked baselines (pair-alone
and cover A): no address that passes under a
baseline fails under the chain. The chain only
adds.

## Bars

- **K1p** requires: the interior unit's every
  address passing at k = 1 at all three surfaces
  (met — 33/33, strip minima margin +10.0 /
  D3n +6.2); no destructive interference at
  k = 16 (met — zero events at either k); the
  end-unit control failing as predicted (met —
  both peak surfaces with the single-dose
  signature, w0 passing). **Fires.**
- **K2** requires an interior failure at k = 1:
  none. Does not fire.

The periodic two-dose rule is therefore a working
tiling rule at scoping depth: place pairs so that
consecutive units overlap by one group offset
(units at 2e-4 spacing, groups on the 1e-4
lattice), and every centre and seam in the
interior receives the two-dose cover at the
weakest converting amplitude.

## Spend and incidents

{0 audits / 400 screens / 208 refined} — exactly
the plan's projection, vs caps {40 / 120,000 /
6,000}. ECs 109 refined + 400 screens (EC-1299 72,
EC-1298 port 7 + 400, EC-1298 aim 30); interior
66; control 33. One append-only spend file, this
phase's own, verified before first charge; the
guard sat inside every charge path and never
fired. Records banked as they completed. **No
incidents.** No pickle. Ledger not touched.

## What remains

- A **disc census-under-writes** — the tiling
  carried around the whole side band, with the
  band's extent, the write count and the total
  written scale priced — is scoped from this
  record, not charged here.
- Everything the tiling does not touch: the
  front/back hairline (the face-carrier question,
  entry 2526), the rim (1296's worst reads live
  there, and the chain says nothing about it), the
  rest of the band beyond this neighbourhood, the
  other angles (χ < 90), the speed sweep, the
  continuum defence and the realisation question.
- The written scale grows with coverage (s up to
  ~34 at k = 1 in the strip; ~187-class at k = 16
  in 1298's reads) — the anchor pays in amplitude,
  and a census would have to price the whole
  band's bill.
- No member standing moved. BREP stands; 982's
  member and BREP remain NOT FTL-legal at every
  outcome of this phase.

Ledger not touched.
