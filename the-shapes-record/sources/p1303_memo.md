# Phase 1303 — the rim census-under-writes: the two-dose chain at k = 4 across the rim strip's full failing extent, priced

**Verdict: K2 FAIL — on its letter, with the break
priced exactly.** Of the 207 census addresses, **201
pass at k = 4** and 6 fail — every one of them at the
strip's singular-approach end (δ = −0.0023 …
−0.00255, R_ls = 2.61e-4 … 1.14e-5), where the
unwritten 1/R_ls carrier (flux02 = +48.5 … +1006.9)
diverges into the configuration's singular boundary
(R_ls = 0 at δ = −0.0025614) and outruns the fixed
k = 4 dose. From δ = −0.00225 (R_ls = 3.11e-4,
unwritten flux02 ≈ +41.5) through the aim to the
strip's upper edge, **every address passes**, the
weakest by margin +3.48 / D3n +45.5 — not hairline.
The chain pays the rim strip everywhere the rim's
bill is finite; the break is the singularity itself,
and its boundary is measured: the k = 4 two-dose
chain pays deficits up to flux02 ≈ +41.5
(R_ls ≥ 3.11e-4) and breaks at the six addresses
above that, where the deficit runs 48.5 → 1006.9
with no finite dose able to follow it to R_ls = 0.
Zero destructive interference at k = 16. A census at
sampled strength on a test host, at one edge radius.
A paid rim strip is not a legal shape: the faces'
hairline, the rim line's second lobe, other angles,
the speed sweep, the continuum defence and
realisation all remain. Nothing here uses or seeks
negative energy. BREP and 982's member remain NOT
FTL-legal.

## Entry controls (all pass, diff 0.0)

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy
  1.18.1 / mpmath 1.3.0 / sympy 1.14.0 — exact match.
- **EC-1302**: all 44 of 1302's aim, centre and
  probe rows (unwritten strip 9 + unwritten bend 2 +
  written strip 27 + written bend 6) reproduced
  through 1302's rim read formation, max abs diff
  **0.0** — including the converting aim row at
  k = 4 (margin +24.190, D3n +50.98).
- **EC-1300**: all 66 interior rows of
  `p1300_reads.json` reproduced through
  `p1296_lib.audit_cfg` with `p1300_lib` chain
  builders (1302's EC-1300 procedure), max abs diff
  **0.0**.
- EC spend {0/0/110}, exactly the stated projection.
  Per 1302's banked FD instrument note (entry 2542),
  no FD read was run or used as a verdict input in
  this phase: at this sharp-edge configuration the
  FD route carries a constant ~1e-6-relative offset;
  the chain route's reads (EC-1302 at diff 0.0) are
  the deciding reads.

## The extent (stated in p1303_plan.json from the unwritten scan, before the census)

The unwritten scan (101 reads, all banked in
`p1303_scan.json`) found the rim read passing
**nowhere** in δ ∈ [−0.0024, +0.0140], failing in
three classes: (1) **the rim lobe** — one contiguous
non-Type-I interval containing the aim, flux02 > 0,
running from the singular boundary (flux02 +9.88 at
the aim, +75.6 at δ = −0.0024, +1006.9 at −0.00255,
diverging) to its upper edge at δ = +0.00775;
(2) **the window** — exactly one lattice address
(δ = +0.0078) where flux02 crosses zero: Type-I,
D3n = +2.39e-4, failing only the margin clause
(−0.21022 at s = 0.1013); (3) **the second lobe** —
from δ = +0.00785, non-Type-I again with flux02 < 0
at band scale (peak s ≈ 1.60 near δ = +0.0116), the
host band's far-side pair read through the rim
frame; a separate interval, not containing the aim,
its full extent not scanned. By 1301's rule the
extent is the contiguous non-Type-I interval
containing the aim: **δ ∈ [−0.00255, +0.00775]**,
207 addresses at every 1e-4 lattice step and 5e-5
half-step. **Discrepancy recorded** (1301's
precedent): the registration's end-effect clause
presumes unwritten-passing territory adjacent to
the extent; on the lower side none exists (the
failure diverges into the singularity) and on the
upper side the adjacent territory (window, second
lobe) also fails. The chain was extended one unit
past each end in centre-span terms regardless.

## The census

The chain: 54 cover-A units (1299's recipe via
`p1300_lib.unit_centres`) at origins R_C + m·2e-4,
m ∈ [−14, 39], centre span [R_C − 0.0029,
R_C + 0.0080] — **216 centres, 864 writes** —
composed through 1299's route at **k = 4**, read
through 1302's rim formation. The static spec check
passes (specs equal 1279's group modulo centres,
multiplicity exact).

| | |
|---|---|
| addresses | 207 |
| pass at k = 4 | **201** |
| fail at k = 4 | **6** — δ = −0.0023, −0.00235, −0.0024, −0.00245, −0.0025, −0.00255 |
| weakest pass | δ = −0.0022: margin **+3.481**, D3n **+45.48** |
| interior at k = 16 | 11/11 pass (margins +243…+356) |
| interference | **zero events** (k = 16 breaks no k = 4 pass; the chain breaks no 1302 pair-alone pass) |
| end controls (k = 4) | window δ = +0.0078: **passes** (margin +46.37, D3n +97.4, vs unwritten −0.210); second lobe's first address δ = +0.00785: **passes** (margin +67.76, D3n +208.5) — reported as measured, not bar events |

**The six failures, priced.** All are non-Type-I
with the flux essentially untouched — the carrier
does not move under the writes (1302's texture),
and at these addresses it is simply larger than the
dose: at δ = −0.0023 the chain delivers s = 92.3
against flux02 = +48.5 and the pair still does not
close (im/s 0.488, D3n −706.9); at −0.00235 the
delivery reaches s = 135.0 with im/s improved to
0.243 but D3n −197.1; from −0.0024 inward the block
is again pure flux (s = flux02 to the digit:
91.5/75.5, 133.5/107.3, 190.8/190.8, 1007.2/1007.2)
and D3n runs to −4.05e6 at the last address. The
delivery itself is healthy and roughly uniform
along the strip (written s ≈ 92–137 at k = 4 at the
failing end, 374–546 at k = 16 in the interior) —
what runs out is not the mechanism but the ratio:
the deficit grows ~1/R_ls without bound while the
dose is fixed. **The rim strip is paid in full
wherever its bill is finite; the open end is the
edge frame's own singularity, not an unpaid
address of the disc's surface** (R_ls → 0 is the
corner's centre of curvature, inside the body — the
through-depth line's formal endpoint, exactly as
the scan stated it).

**The price.** 864 writes for the strip. Written
scale across the census at k = 4: median s = 133.5
over all addresses, 107.5 over the passing
addresses; max s among passing addresses = 136.6;
the all-address max (1007.2) is the divergent
address itself, where s is the unpaid carrier, not
the delivery. (The interior unit at k = 16 runs
s = 374–546 — the dose–response is smooth in k, as
1302 measured.) The anchor pays in amplitude, as
everywhere on this line: the rim's dose is k = 4
where the side band paid at k = 1.

## Bars

- **K1p** requires every census address to pass at
  k = 4: the six singular-approach addresses fail.
  **Does not fire.**
- **K2** requires any census address to fail at
  k = 4, the failing addresses named and the break
  priced: **fires**, as measured above. The chain
  breaks at rim-strip scale only at the strip's
  divergent end; over the remaining 201 addresses —
  the whole finite extent, including the aim, both
  of 1302's centres' neighbourhoods, and the upper
  edge — it does not break, and it breaks nothing
  anywhere (zero interference, both end controls
  passing under it).

## Spend and incidents

{0 audits / 0 screens / 440 refined} vs caps
{40 / 120,000 / 12,000} and the plan's projection
{0/0/431}: the +9 difference is exactly (a) **+12 —
one disclosed incident**: the census driver's first
tranche was charged (12 refined) and the reads ran,
but the driver crashed on a field-name error in its
own summary helper (`nec` is not a field of the rim
configuration's rows) before any row was banked;
the fixed rerun re-read and re-charged those 12
addresses — no result affected, every deciding read
on the record comes from the banked rerun; and
(b) −3: three scan refinement jobs were already
banked in the coarse pass. One append-only spend
file, this phase's own, verified before first
charge; the guard sat inside every charge path and
never fired. Records banked as they completed. No
pickle. Ledger not touched.

## What remains

- The strip's divergent end (R_ls < 3.11e-4) is
  priced, not paid: no fixed dose follows a 1/R_ls
  carrier to its singularity. A dose growing toward
  the corner (k rising as R_ls falls) is a different
  construction, not charged here.
- The rim line's **second lobe** (δ ≥ +0.00785,
  band scale, opposite sign): its first address
  passes under the chain as an end control; the
  lobe's full extent was not scanned and the rest
  of it stands unpaid on this line. (Through the
  side face's own configuration, those ξ are inside
  1301's paid census.)
- The Type-I **window** at δ = +0.0078 is paid by
  the chain's extension (end control), but it was
  not a census address; it stands as measured.
- The ρ_e = 0.075 rim and the transverse rim stand
  priced by 1296, unanchored.
- Everything the rim does not touch: the front/back
  hairline (entry 2526 — now the disc's last unpaid
  bill among the surfaces this line has censused),
  the rest of the disc, other angles, the speed
  sweep, the continuum defence and the realisation
  question.
- No member standing moved. BREP stands; 982's
  member and BREP remain NOT FTL-legal at every
  outcome of this phase.

Ledger not touched.
