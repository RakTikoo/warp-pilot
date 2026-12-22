# Phase 1326 — the side band across the sweep

**Verdict: K1p POSITIVE.** 1301's paid side-band
chain, read on the thinned read set stated in the
plan before reading, passes **every read address
at every rung — 7,512/7,512** (1,252 per rung at
β ∈ {0, 0.1363, 0.25, 0.5, 0.75, 0.9}; β = 1.0 is
1301's banked control, re-verified by EC-1301 at
diff 0.0). No genuine failure at any rung, and no
hairline-class failure either — there is **no
1293-class low-β shell on the side band**. The
side band is sweep-stable at sampled strength on
the read set, and the disc's census-across-the-
sweep campaign now stands two surfaces down (the
rim strip, 1316; the side band, here), the face
resting on 1310/1311/1325's record. A sweep check
at sampled strength on a thinned read set, on a
test disc: a pass certifies the read set at the
read rungs, not the unthinned census and not the
continuum. BREP and 982's member remain NOT
FTL-legal.

## Entry controls (all pass)

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 /
  scipy 1.18.1 / mpmath 1.3.0 / sympy 1.14.0 —
  exact match with 1301's record.
- **EC-1301**: 34 stated sample rows of 1301's
  banked record (per surface: the min-margin and
  min-D3n census addresses, decile members at
  margin-order positions 0/mid/last, stride
  members at positions 0/mid/last, both
  extent-boundary addresses — 22 census rows —
  plus all 12 end controls), reproduced through
  1301's own code path (`p1301_lib` builders +
  `p1296_lib.audit_cfg` at β = 1.0, identical
  calls including tags), max abs diff **0.0** on
  every compared field.
- **EC-1316**: 12 stated sample rows of 1316's
  banked rung record (n ∈ {−51, −42, 0, 157} at
  β ∈ {0.0, 0.5, 0.9}) through 1316's own code
  path, max abs diff **0.0** on every measured
  field — after the I-1326-1 repair below.

## The read set (stated in the plan before reading)

Per surface, from 1301's β = 1.0 census: **(a)**
the weakest decile by min_margin in full (217 of
2,168/2,168/2,169); **(b)** a stride-10
sublattice of the remaining addresses (196 per
surface); **(d)** the extent-boundary addresses
added if unchosen (1, at w0); **(c)** all 4 of
the surface's banked end controls. Total 417 /
417 / 418 per rung — **1,252 of 6,517 addresses
(19.2%)**, the same set at every rung, banked in
`p1326_readset.json`. Reads through 1301's own
code path with β the only changed parameter
(1316's form), full audit block per read, 1
refined per read, banked per read (append +
fsync) as they completed.

## The sweep

| β | pass | min margin | min D3n | census-only min margin | census-only min D3n |
|---|---|---|---|---|---|
| 0 | 1252/1252 | +3.7956 | +0.66461 | +15.313 | +11.063 |
| 0.1363 | 1252/1252 | +3.7953 | +0.66461 | +15.312 | +11.066 |
| 0.25 | 1252/1252 | +3.7946 | +0.66461 | +15.266 | +11.072 |
| 0.5 | 1252/1252 | +3.7918 | +0.66461 | +15.049 | +11.099 |
| 0.75 | 1252/1252 | +3.7871 | +0.66461 | +14.682 | +11.121 |
| 0.9 | 1252/1252 | +3.7833 | +0.66461 | +14.388 | +11.122 |

max im/s = 0.0 at every one of the 7,512 reads.
(β = 1.0 control, 1301's banked census: floor
margin +14.160, min D3n +11.122, end controls at
margins +3.78/+3.88 and D3n +0.73/+0.66.)

Texture worth banking:

- **The sweep floor is the chain's ends, at
  every rung.** Each rung's minimum margin sits
  at w0's low-side outermost centre (+3.796 at
  β = 0 → +3.783 at β = 0.9) and each rung's
  minimum D3n at minus_peak's high-side
  outermost centre (+0.66461, constant to five
  digits across the sweep) — the single-dose
  end controls, reading at the same scale as
  1301's β = 1.0 controls (+3.7805/+3.8752,
  +0.7321/+0.6646). The ends are essentially
  β-independent: their local deficit was the
  hairline, not the band (1301), and the
  hairline does not reopen at low β on this
  read set — no read anywhere fails, or even
  falls to hairline class.
- **The census floor declines gently with β**
  (margin +15.31 at β = 0 → +14.39 at β = 0.9,
  continuing smoothly toward the banked β = 1.0
  floor +14.16; census D3n minimum rises
  +11.06 → +11.12). As at the rim (1316) and
  the aims (1314), the danger direction is
  **upward** in β — the opposite of the
  sphere's 1293 failure mode.
- **No 1293-class shell.** At β = 0 and
  0.1363 the read set — the weakest decile in
  full, half-step-class stride addresses
  included — passes as cleanly as at β = 1.0.
  The sphere's low-β interior shell does not
  reproduce on the disc's side band, on this
  read set.

## Bars

- **K1p** requires every read address passing
  at every rung. **Met — 7,512/7,512.** The
  side band is sweep-stable at sampled strength
  on the read set; the census-across-the-sweep
  campaign stands two surfaces down (rim, side
  band), the face resting on 1310/1311/1325's
  record.
- **K2** requires a genuine failure at a named
  address: none. The between-bars case
  (hairline-confined failures) also does not
  arise: zero hairline-class rows.

## Spend and incidents

{0 audits / 0 screens / **7,592 refined**} vs
caps {40 / 120,000 / 8,000} and the plan's
projection {0 / 0 / 7,558}. Breakdown: entry
controls 60 (EC-1301 34, EC-1316 26 with the
diagnosis and re-run below); sweep 7,532
charged for 7,512 banked rows. The +34 over
projection is exactly the two incidents' cost
(14 + 20). One append-only spend file, this
phase's own, verified before first charge; the
guard sat inside every charge path and never
fired. Two incidents, both disclosed:

1. **I-1326-1 (EC-1316 label repair).** The
   first EC-1316 run scored max abs diff ∞ on
   all 12 rows: the CMP1296 comparison set
   includes the field `n`, which 1316's census
   driver overwrote in its banked rows with the
   integer address label, while `audit_cfg`
   returns the normal vector there — the
   I-1316-1 label mechanism (there the label was
   `delta`). A charged diagnosis (2 refined)
   confirmed `n` was the only differing field
   and every measured field diffed exactly 0.0.
   The comparison set was corrected (the label
   excluded; the bar was **not** amended) and
   the block re-run (+12 refined), passing at
   0.0 on every measured field. No result
   affected; the sweep driver asserts the EC
   gate and ran only after the repair.
2. **I-1326-2 (driver death at a runtime
   restart).** The sweep driver was killed
   externally after banking 1,699/7,512 rows
   (β = 0 complete; β = 0.1363 at 447/1,252) —
   no traceback, the I-1306-1/1301 pattern.
   Records were intact (banked per read); the
   resumable driver was relaunched once under
   setsid and completed. The in-flight
   tranche's 20 charged-but-unbanked reads
   were re-charged on resume — exactly the
   sweep's +20. No read was lost or duplicated
   (7,512 unique keys, exactly the stated read
   set × 6 rungs).

No pickle. Ledger not touched.

## What remains

- **The unthinned census at sub-unity rungs.**
  This phase certifies the read set (the
  weakest decile in full + stride-10 + boundary
  + controls), not the remaining 81% of census
  addresses at β < 1. Nothing on the read set
  suggests a shell hiding between stride
  points — the decile is read in full and the
  stride lattice is at 5e-4 spacing — but the
  full re-read is a separate, larger charge if
  it is ever wanted.
- **The face across the sweep** remains open
  in the campaign's terms: its paid object is
  not settled (1310's tiling stands at 622/626
  with the shoulder shell unpaid; 1311's chain
  failed; 1325's aimed cover is running).
- **The hairline (entry 2526)** — a property of
  this host's asymptotic region on every face,
  present on the side face everywhere outside
  the band. It did not appear on this read set
  (the chain's written block covers the read
  addresses at every rung), but it stands as
  priced for the unwritten territory.
- **The rim (entry 2531)**, other angles
  (χ < 90), the continuum defence and the
  realisation question — all as they stood.
- No member standing moved. BREP and 982's
  member remain NOT FTL-legal at every outcome
  of this phase.

Ledger not touched.
