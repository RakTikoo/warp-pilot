# Phase 1311 — The face's shoulder shell: mapped, and the two-dose chain does NOT close it

**Verdict: K2 FAIL** (on its letter). The shell survives
the chain — in fact the chain makes it generic. The
shell map is banked either way, per the bar.

Spend {0 audits / 0 screens / 4500 refined} vs caps
{40 / 120,000 / 12,000}. Entry controls all pass at
diff 0.0. One accounting incident (I-1311-1, below);
no deciding read affected.

## Entry controls

- EC-STACK: versions match the lineage record exactly.
- EC-1309: all 73 of 1309's reads reproduced at max abs
  diff 0.0 (baseline 7, written ladder 21, columns 45).
- EC-1310: all 626 of 1310's census rows reproduced at
  max abs diff 0.0 through 1310's own code path,
  including the four failing shoulder rows, individually
  named: column|0.25 (margin −96.1209), column|−0.25
  (−98.1217), column|1.25 (−96.1569), column|−1.25
  (−98.0575) — each reproduced exactly, banked pass
  False.

## The shell map (under 1310's tiling, around centre w = +0.0019)

15 reads, offsets 0, ±1e-5, ±2e-5, ±2.5e-5, ±3e-5,
±4e-5, ±5e-5, ±7.5e-5 in w. The shell is **one-sided**
around this centre:

- The centre itself passes (margin +15.21, D3n +11.62).
- **Every positive offset passes** (+1e-5 … +7.5e-5,
  margins +6.47 … +12.02).
- The negative side — the side facing the pair's aim —
  fails at **−2e-5** (margin −126.81, DEC, s 108.65),
  **−2.5e-5** (−96.12, DEC, s 82.42 — this is 1310's
  column|0.25 address, reproduced digit-for-digit),
  **−3e-5** (−41.85, DEC, s 36.01), and **−7.5e-5**
  (−85.27, DEC, s 72.43); −1e-5, −4e-5, −5e-5 pass.
- Every failing read is Type-I with healthy D3n
  (+23.9 … +228.8): the shell is purely a DEC-leg
  property of the shoulder delivery.

So the shell's extent on the aim side of the scanned
centre is |offset| ∈ [2e-5, 3e-5] plus an outlier at
7.5e-5, and zero on the other side. Convicted offsets:
{−2e-5, −2.5e-5, −3e-5, −7.5e-5}.

**Disclosed acceptance-set strengthening (I-1311-2):**
the scan convicts one centre and one side. Which side
carries the shell at other centres (aim side vs
column-centre side) is not decided by one scan, so the
census read the convicted offsets **and their sign
mirrors** around every centre — 8 offsets × 460
centres — inside the plan's stated worst-case bound.
The bars were not touched.

## The chain choice

k = 4, stated in the plan before building, against the
side band's k = 1 precedent: the face's binding
constraint is the centres' D3n (1309: a single pair's
centre fails F at k = 1 with D3n 9.79e-10, passes at
k = 4 with 1.478e-8), and the chain's end centres are
single-dosed. As measured, the concern did not bind:
all 460 centres pass (below).

## The chain census (3,761 addresses)

Chain: 229 cover-A units at spacing 2e-4 in w
(1300's composition route), 916 centre instances,
**3,664 writes**, k = 4. Static spec check passes
(specs = 1279's modulo centre; centres with
multiplicity exact).

| class | reads | pass | min margin | min D3n |
|---|---|---|---|---|
| column (1292's 15) | 15 | 11 | −167.81 | — |
| aim (229 origins) | 229 | 229 | +45.82 | +98.55 |
| centre (460) | 460 | 460 | +15.19 | +10.61 |
| halfstep (459) | 459 | 459 | +44.46* | +91.58 |
| shell (convicted ± mirrors × 460) | 2,762 | 16 | — | — |
| shell_guard (14 offsets × 19 centres) | 257 | 117 | — | — |
| **overall** | **3,761** | **1,013** | | |

(*halfstep class minima as banked. The offset table's
±5e-5 bucket minima, +22.18 / +22.63, are two
shell_guard-only reads just outside the chain's ends,
w = −0.02295 / +0.02305 — not halfstep addresses.)

**The four named addresses under the chain — all still
fail, and worse than under 1310:** w = ±0.001875:
margins −164.34 / −167.81 (1310: −96.12 / −98.12),
s 140.9 / 142.5 (1310: 82.4 / 83.3); w = ±0.009375:
−164.40 / −167.70 (1310: −96.16 / −98.06). All
DEC-bound, Type-I, D3n healthy (+381 … +433).

**Offset anatomy (offset from nearest lattice
centre), the phase's real product:**

- offset 0: 460/460 pass (min margin +15.19, at the
  single-dosed end centre m = 0; min D3n +10.61 at
  m = 459 — the end centres pass with room; adjacent
  units' offset doses lift their D leg).
- ±1e-5 (guard centres only): 18/19 per side; the one
  fail per side is at an outermost centre's OUTWARD
  shoulder (w = ∓0.02289 / ±0.02299, margin ≈ −33.3).
- **±2e-5: 2/460 pass** (worst margin −323.16).
- **±2.5e-5 / ±3e-5: ~4/921 pass** (worst −270.11).
- ±4e-5 (guard): 19/19 pass. ±5e-5: all pass.

The 16 shell-class passes are all at the column's
extreme ends (|w| ≥ 0.02263), where the chain reverts
toward single-dose geometry. All 2,748 failing reads
in the census are Type-I, DEC-bound, D3n ≥ +6.10,
im/s = 0.0.

**Why the premise failed:** a point 2.5e-5 from a
centre is 7.5e-5 from the next centre, but its read is
dominated by its **own nearest group's shoulder**,
whose DEC-wrong-signed delivery the second dose
strengthens (s and |margin| both grow ~1.7× at the
named addresses) rather than covers. The neighbour's
right-signed offset delivery does not win at that
address. The shell is a per-group shoulder property,
not a coverage gap — the two-dose logic that closed
the side band (1300) and the saddle shell (1295) does
not transfer to the face's shoulder, because there the
uncovered addresses were the centres themselves and
the seams, not the near-centre shoulder.

**Price:** 3,664 writes (3× 1310's), written s max
275.34, median 136.76 (1310: max 83.34, median 23.47) —
a strictly more expensive tiling that buys a strictly
worse column on every shell-inclusive measure. 1310's
single-pair tiling stands as the better face tiling;
its unpaid remainder is exactly the aim-side shoulder
shell at 2e-5…3e-5 (plus the 7.5e-5 outlier at the
scanned centre), failing 4 of 1292's column addresses.

## Incident

I-1311-1 (accounting/process): a service restart
killed the first census process mid-tranche, after
its tranche-29 charge (25 refined) was appended to
the spend file but before its reads banked. The
driver resumed from banked state; those 25 addresses
were re-read and re-charged. Net +25 refined (total
4500 = 699 EC + 15 shell + 3761 census + 25), inside
caps; no result affected.

## What remains

The back face (standing by 1292's symmetry control,
not re-read); the face's shoulder shell as the disc's
newly priced remainder — under single pairs it is
one-sided and confined, and no cover on this record
(the centred third of 1299, the two-dose chain here)
puts a right-signed DEC dose into it; the second
lobe; the ρ_e = 0.075 and transverse rims; other
angles; the speed sweep (all reads here are
β = 1.0); the continuum defence; realisation.

No member standing moved: BREP and 982's member
remain NOT FTL-legal at every outcome — and the
front face's column is in any case unpaid at the
shoulder shell.
