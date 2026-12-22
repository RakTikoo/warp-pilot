# Phase 1305 — the shaped-dose chain census over the rim's divergent segment

**Verdict: K2 FAIL — on its letter, with the break
named and priced exactly.** The shaped-dose chain
pays **7 of the segment's 8 addresses**, every pass
wide (min margin +726.8, min D3n +2.12e4), including
five of 1303's six failures and the join control.
The one failure is the segment's deepest address,
δ = −0.00255: 1304's lone pair converted it, but
under the chain its own neighbour cancels it — the
neighbours' summed delivery there is almost
exactly the negative of the deepest pair's
delivered block, and the two annihilate in
diag[0]. This is the **first destructive
interference measured on the anchor line**
(1299/1300/1303 all measured zero). Combined state
of the strip: 1303 paid 201/207 at the fixed dose;
this census pays 5 of the 6 remaining failures;
**the rim strip stands paid at 206/207 addresses**,
the single unpaid address being δ = −0.00255 under
the chain construction. A census at sampled
strength on a test host, over one segment of the
rim strip at one edge radius. A paid rim strip is
not a legal shape: the faces' hairline (entry
2526), the second lobe, the other rims, other
angles, the speed sweep, the continuum defence and
realisation all remain. Nothing here uses or seeks
negative energy. BREP and 982's member remain NOT
FTL-legal.

## Entry controls (all pass, diff 0.0)

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 /
  scipy 1.18.1 / mpmath 1.3.0 / sympy 1.14.0 —
  exact match.
- **EC-1304**: all 31 of 1304's limb B rows — the
  seven aim rows and the centre rows (12 written +
  12 unwritten comparators) — reproduced through
  1304's own code path (its pair formation,
  written_host at the banked k_shaped, 1302's rim
  read formation), max abs diff **0.0** on the
  banked slim-row fields. The named row: the
  deepest aim (δ = −0.00255, k = 407.6486534270174)
  reproduces at 0.0.
- **EC-1303**: 1303's census rows at the segment's
  eight addresses reproduced through 1303's chain
  builder (54 cover-A units, k = 4) and rim
  formation, max abs diff **0.0**.
- EC spend {0/0/39}, exactly the stated projection.

## The construction as built

Pairs centred at every 5e-5 address n ∈ [−51, −40]
(δ = −0.00255 … −0.0020), each pair formed as in
1304 (rc = float(probe_xi_str(δ)); centres
rc ∓/± 1e-4), each pair's amplitude set by 1304's
banked dose rule k(A) = 4·F(A)/F_aim from its
centre address's unwritten deficit F(A) = 1303's
census flux02 at A (F_aim = 9.882526828866778) —
rule and inputs loaded from the banked records.
The per-pair write dicts are merged per carrier
and composed through 1277's `_WrittenCarrier`/
`_Host` onto 1253's all-carrier host, exactly
1300's composition route; **96 writes** (12 pairs
× 2 centres × 4). Static checks (no charge) all
pass: the dose rule reproduces 1304's seven banked
k_shaped values **exactly** from the banked
inputs; the merged builder at uniform k = 4 yields
a write-spec multiset identical to the plain chain
builder on the same centre list (the composition
route is unchanged); each pair's specs at its
shaped k equal 1279's group specs with jets scaled
by exactly k. The window extends one chain unit
past the segment's upper end so the join control
carries the full two-sided cover; on the lower
side no pair can be centred below −0.00255 (the
singular boundary at δ = −0.0025614 — addresses
past it are not configurations and no banked
deficit exists there), so the chain terminates at
the segment's edge, as 1303's census did — recorded
in the plan.

Dose table (F from 1303's census; k by the rule):
δ = −0.00255: F 1007.150, k 407.649; −0.0025:
190.803, 77.228; −0.00245: 107.348, 43.450;
−0.0024: 75.531, 30.571; −0.00235: 58.835, 23.814;
−0.0023: 48.485, 19.625; −0.00225: 41.507, 16.800;
−0.0022: 36.430, 14.745; −0.00215: 32.623, 13.204;
−0.0021: 29.618, 11.988; −0.00205: 27.229, 11.021;
−0.0020: 25.247, 10.219.

## The census (rim formation, β = 1.0, dps 50)

| δ | flux02 | im/s | s | Type-I | min margin | D3n | pass |
|---|---|---|---|---|---|---|---|
| −0.00255 | +1003.748 | 0.9984 | 1003.748 | no | — | −1.141e7 | **no** |
| −0.0025 | +193.566 | 0.0000 | 8384.842 | yes | +5388.43 | +5.714e5 | **yes** |
| −0.00245 | +106.013 | 0.0000 | 1798.043 | yes | +1142.81 | +5.588e4 | **yes** |
| −0.0024 | +75.720 | 0.0000 | 1688.857 | yes | +1091.04 | +5.302e4 | **yes** |
| −0.00235 | +61.797 | 0.0000 | 3703.331 | yes | +2423.95 | +2.252e5 | **yes** |
| −0.0023 | +53.039 | 0.0000 | 5232.405 | yes | +3418.42 | +3.628e5 | **yes** |
| −0.00225 (join) | +42.442 | 0.0000 | 1661.596 | yes | +1082.67 | +4.532e4 | **yes** |
| −0.0022 (top) | +37.017 | 0.0000 | 1117.870 | yes | +726.76 | +2.125e4 | **yes** |

**The join control** (δ = −0.00225, 1303's first
passing address): passes under the shaped chain at
margin **+1082.67** / D3n +4.53e4, against
+48.95 / +1.36e2 under 1303's fixed-dose chain —
the join to fixed-dose territory is clean and the
shaped chain is far stronger at the seam. **The
segment top** (δ = −0.0022, 1304's control):
passes at +726.76 (1303: pass; 1304 pair-alone:
+89.51). Texture recorded as measured: under the
full shaped chain flux02 is not exactly invariant
(it shifts by up to ~+9% at δ = −0.0023, 53.039
vs the unwritten 48.485 — the summed extreme doses
leak into the flux channel, beyond the ≤ ~1%
leaks of the single-pair reads); no pass depends
on it, every pass being diagonal-dominated at
im/s = 0.0000.

## The break, named and priced

δ = −0.00255 under the chain reads as the
unwritten carrier: flux02 = s = +1003.748,
im/s 0.9984, D3n −1.141e7, diag
[−44.7, +898.2, +159.4]. Against it, 1304's lone
pair at the same dose delivered diag
[−4735.9, −44.1, −838.2] and converted the
address (margin +2471.43). Three diagnostic reads
(charged, disclosed below) name the canceller:

| construction at δ = −0.00255 | diag[0] | diag[1] | diag[2] | Type-I | min margin | D3n | pass |
|---|---|---|---|---|---|---|---|
| deepest pair alone (1304, banked) | −4735.9 | −44.1 | −838.2 | yes | +2471.43 | +4.972e5 | yes |
| neighbours only (chain − deepest pair) | **+4725.8** | +906.8 | +991.8 | yes | −5717.69 (DEC) | +3.545e4 | no |
| deepest pair + pair@−0.00245 | −4739.6 | −48.9 | −842.8 | yes | +2467.22 | +4.949e5 | **yes** |
| deepest pair + pair@−0.0025 | −1251.9 | +648.5 | −95.1 | no | — | −6.477e6 | no |
| full shaped chain (the census row) | −44.7 | +898.2 | +159.4 | no | — | −1.141e7 | no |

The neighbours' summed delivery at the deepest
address is a large diagonal block **opposite in
sign to the converting block in every leg** — on
its own it is Type-I but fails DEC by −5717.7.
Summed with the deepest pair's block, diag[0]
cancels to −44.7 (−4735.9 + 4725.8 ≈ −10 before
cross terms) and the flux pair re-emerges at full
size. The largest single canceller is the
adjacent **pair@−0.0025 (k = 77.228)**: alone with
the deepest pair it already collapses diag[0] to
−1251.9 and breaks Type-I — its groups stand at
−0.0026 and −0.0024, so the deepest address sits
in its **shoulder** (5e-5 from its lower group),
where the delivery carries the opposite sign to
the converting offset delivery at ±1e-4.
Pair@−0.00245 — whose own group sits *at*
−0.00255 — does not cancel: the deepest pair plus
it reproduces 1304's conversion almost exactly.

So the obstruction is a **dose-gradient
interference**: where neighbouring doses differ
by ~5× (407.6 beside 77.2) and the read address
lies in the stronger neighbour's shoulder rather
than at a converting offset, the shoulder
delivery annihilates the address's own converting
block. Everywhere the dose gradient is gentler
(the rest of the segment, ratios ≤ ~2.5× between
neighbours) the chain over-delivers and passes by
thousands. The rim strip's last address is
therefore payable in isolation (1304) and payable
in the chain's body, but not at the chain's
terminating end under uniform application of the
dose rule.

## The price

**96 writes** for the segment (12 pairs × 2
centres × 4 writes). Written scale across the
census: among the seven passes, s max **8384.84**
(at δ = −0.0025), median **1798.04**; the failing
address's s = 1003.748 is the unpaid carrier
itself, not written scale. (All-address figures,
for the record: max 8384.84, median 1743.45.) The
anchor pays in amplitude, as everywhere on this
line — and at the deep end it now also pays in
dose gradient, which is what breaks.

## Bars

- **K1p** requires every census address in the
  segment to pass under the shaped-dose chain.
  δ = −0.00255 fails. **Does not fire.**
- **K2** requires any census address to fail, the
  failing addresses named and the break priced.
  **Fires** — one failing address, named above,
  its break priced by the diagnostic anatomy.
- The strip is therefore **not** paid in full by
  this construction: it stands at 206/207 (1303's
  201 plus five of its six failures), with the
  last address's obstruction measured, not
  conjectured.

## Spend and incidents

{0 audits / 0 screens / **50 refined**} vs caps
{40 / 120,000 / 6,000} — the plan's projection was
47 (EC 39 + census 8); the **+3 overage is exactly
the three diagnostic reads** at δ = −0.00255, run
to name the break and disclosed here. One
append-only spend file, this phase's own, verified
before first charge; the guard sat inside every
charge path and never fired. Records banked as
they completed. **No other incidents.** No pickle.
Ledger not touched.

## What remains

- **The strip's last address** (δ = −0.00255)
  under a chain construction. The anatomy
  indicates the successor scope (named here, not
  charged by this phase): a **dose-taper test at
  the chain's terminating end** — pair@−0.0025
  passes its own address with margin +5388, an
  enormous slack, so its dose can fall steeply
  before its own address is at risk; re-reading
  the deepest address under a chain whose
  cancelling neighbour is tapered (or whose end
  is terminated in 1304's lone-pair form) prices
  whether the strip closes at 207/207.
- The rim line's **second lobe** (δ ≥ +0.00785)
  stands unpaid on this line beyond its first
  address (1303's end control passed it under the
  fixed-dose chain, as measured); the ρ_e = 0.075
  rim and the transverse rim stand priced by 1296,
  unanchored.
- The **front/back hairline** (entry 2526) — with
  the strip at 206/207 it remains, with the last
  rim address, the disc's unpaid bill among the
  censused surfaces.
- Everything the rim does not touch: the rest of
  the disc, other angles, the speed sweep, the
  continuum defence and the realisation question.
- No member standing moved. BREP stands; 982's
  member and BREP remain NOT FTL-legal at every
  outcome of this phase.

Ledger not touched.
