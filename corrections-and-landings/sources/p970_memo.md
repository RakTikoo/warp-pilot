# Phase 970 — THE ZERO-SHIFT-STEP SCOPING

**Verdict: Z1 — THE STEP CARRIES WITHOUT S.**
DESK: NO DATA CONTACT. No ledger append (coordinator).

Charged as Intake 49's queued seed (a) on its met trigger
(957's landing): with the S-write frozen to zero — no dS
increments of any order, the host's own S-jet standing as
it is — can the doorway step be carried entirely by the
enlarged (a, m) space? **Yes: at the anatomy point, and
pointwise at every one of the 42 sample radii of the
doorway span. The minimal S participation is exactly
zero; no S-write is needed anywhere in the zone.** The
construction consequence for 958 is stated in section 4.

---

## 1. ENTRY CONTROLS (E-970-3) — ALL PASS

(a) The host jet at r_d = 4.2906185899 reproduces 957's
banked values (S = 0.9752369426311976, s1 =
-3.444785562575038, s2 = 20.06781572790687, m =
3.985539686064707e-05). (b) 957's banked pass jet,
re-read through the verbatim-copied joint_read, reproduces
its banked worst margins to <= 1e-12 relative (D3n
+0.06711048837090197, NEC +0.18226823323097183, WEC
+0.2163290779968033, DEC +0.06754160901956269, SEC
+0.18226823323097183, Type-I 26/26), rest-feasible.
(c) The base member's min-dir D3n(beta=1) reads
-0.0016724800240760019 against the kappa = 0 spectator
row's banked -0.0016724800240761914 (~1.1e-13 relative).
Amendment A-970-1 (registration): the memo quote
-1.672509e-03 first posed as (c)'s comparator is the
spectator sweep's kappa = -0.9 endpoint; the comparator
was corrected to the kappa = 0 row's full-precision value
before any deciding read.

## 2. THE ANATOMY POINT (Stage 1) — THE PASS, AND ITS SHAPE

The deciding read: 957's pass jet — increments (da0 +6,
da1 +8.0225, da2 +29.3938, dm1 +50.1387, dm2 0) on the
member jet, S-increments identically zero — passes
E-970-2 in full: rest-DEC-feasible, Type-I 26/26 at
beta = 1, worst faces D3n +0.0671 / NEC +0.1823 / WEC
+0.2163 / DEC +0.0675 / SEC +0.1823. A FRESH in-box DE
search restricted to the pose independently re-finds
passes at da0 = 5 (x = (8.1555, 29.9517, 50.8075), joint
+0.0653 — 957's own da0 = 5 jet) and at da0 = 6 (957's
jet exactly, joint +0.0671). The pass is not a banked
artefact; the pose's search finds it again.

THE SHAPE MAP — the pass is a coordinated point, not a
basin:
- Every component is load-bearing. Removing da0: joint
  -3.2066 (rest still feasible). Removing da1, da2, or
  dm1 singly: rest-INFEASIBLE. No pair-only subset passes
  (da0+dm1, shape+dm1, da0+shape all fail; shape+dm1 at
  da0 = 0 reads joint -3.2066).
- The da0 curve at the loaded jet (joint worst): 0 ->
  -3.2066, 1 -> -2.3090, 2 -> -0.4124, 2.5 -> -0.2300,
  3 -> -0.1428, 4 -> +0.0427, 5 -> +0.0643, 6 ->
  +0.0671, 7 -> +0.0675, 8 -> +0.0675. The crossing sits
  between da0 = 3 and 4 in joint form (957's D3n-only
  track crossed between 2.5 and 3; in joint form DEC is
  also negative at da0 = 3 (-0.0153) and runs a close
  second to D3n past the crossing) and saturates: the lapse
  axis buys its margin by da0 ~ 6 and no more.
- The loading sits ON the rest-DEC edge: scaling dm1 by
  0.5, 0.75, or 1.25 at da0 = 6 is rest-infeasible in
  every case — only the coordinated value stands. The
  build must hit the jet as a point, not componentwise
  (carried to section 4 as a construction caution).

Exact instrument: classify_mp at dirs 19 and 2 (957's
confirmed directions) — Type-I, all real, im = 0,
exactly one timelike eigenvalue; f64/mp D3 agreement
6.0e-14 / 3.7e-14 relative.

## 3. THE SPAN (Stage 2) — THE POSE HOLDS AT 42/42 RADII

Pointwise scan over 961's 42 doorway sample radii
(4.2 < r < 4.9, the three sampling families), dS = 0
throughout, E-970-5's search order (transplant, da0
ladder, bounded DE in the pose):

- **One fixed increment vector — 957's anatomy x —
  passes at 22 consecutive radii** (4.2010 to 4.5510).
  Its joint worst falls from +0.0671 at the anatomy
  point to a mid-span minimum of **+1.1468e-04 at
  r = 4.4906185899** (D3n-bound; DEC there +0.0557)
  and recovers to +0.0052 at 4.5510.
- At r = 4.5656185899 the transplant fails, and the
  bounded DE — searching (a, m) only — finds a second,
  heavier family: (da0 +8.0306, da1 -0.1703, da2
  +19.0416, dm1 +370.571), joint **+0.7344** (DEC
  +0.8146). That vector then passes by transplant at
  **all 20 remaining radii** (4.5906 to 4.8906), joint
  worst between +0.5785 and +0.7743.
- **42/42 radii pass: the transplant alone decided 41
  of 42; the one remaining radius (4.5656185899) fell
  to the bounded DE, which found the second family in
  the pose. No S-write was used anywhere.**

| r | status | decided by | joint worst | DEC | Type-I | da0 | dm1 |
|---|---|---|---|---|---|---|---|
| 4.2009739290 | PASS | transplant:anatomy | +0.0473808 | +0.074115 | 26 | 6 | 50.1387 |
| 4.2156185899 | PASS | transplant:anatomy | +0.0533197 | +0.0730751 | 26 | 6 | 50.1387 |
| 4.2406185899 | PASS | transplant:anatomy | +0.0614138 | +0.0713287 | 26 | 6 | 50.1387 |
| 4.2509739290 | PASS | transplant:anatomy | +0.0638613 | +0.0706159 | 26 | 6 | 50.1387 |
| 4.2656185899 | PASS | transplant:anatomy | +0.0663061 | +0.0696182 | 26 | 6 | 50.1387 |
| 4.2906185899 | PASS | transplant:anatomy | +0.0671105 | +0.0675416 | 26 | 6 | 50.1387 |
| 4.3009739290 | PASS | transplant:anatomy | +0.0669462 | +0.0672531 | 26 | 6 | 50.1387 |
| 4.3156185899 | PASS | transplant:anatomy | +0.0650032 | +0.0663012 | 26 | 6 | 50.1387 |
| 4.3406185899 | PASS | transplant:anatomy | +0.0588679 | +0.0646929 | 26 | 6 | 50.1387 |
| 4.3509739290 | PASS | transplant:anatomy | +0.0553874 | +0.0640363 | 26 | 6 | 50.1387 |
| 4.3656185899 | PASS | transplant:anatomy | +0.0496678 | +0.063117 | 26 | 6 | 50.1387 |
| 4.3906185899 | PASS | transplant:anatomy | +0.0382642 | +0.0615727 | 26 | 6 | 50.1387 |
| 4.4009739290 | PASS | transplant:anatomy | +0.0331677 | +0.0609421 | 26 | 6 | 50.1387 |
| 4.4156185899 | PASS | transplant:anatomy | +0.0258643 | +0.0600593 | 26 | 6 | 50.1387 |
| 4.4406185899 | PASS | transplant:anatomy | +0.0140292 | +0.0585759 | 26 | 6 | 50.1387 |
| 4.4509739290 | PASS | transplant:anatomy | +0.00973292 | +0.0579701 | 26 | 6 | 50.1387 |
| 4.4656185899 | PASS | transplant:anatomy | +0.00468182 | +0.057122 | 26 | 6 | 50.1387 |
| 4.4906185899 | PASS | transplant:anatomy | +0.000114681 | +0.0556967 | 26 | 6 | 50.1387 |
| 4.5009739290 | PASS | transplant:anatomy | +0.000232973 | +0.0499667 | 26 | 6 | 50.1387 |
| 4.5156185899 | PASS | transplant:anatomy | +0.00297439 | +0.0367583 | 26 | 6 | 50.1387 |
| 4.5406185899 | PASS | transplant:anatomy | +0.0144216 | +0.0144216 | 26 | 6 | 50.1387 |
| 4.5509739290 | PASS | transplant:anatomy | +0.0052467 | +0.0052467 | 26 | 6 | 50.1387 |
| 4.5656185899 | PASS | DE | +0.734414 | +0.814649 | 26 | 8.031 | 370.571 |
| 4.5906185899 | PASS | transplant:neighbour | +0.754246 | +0.79459 | 26 | 8.031 | 370.571 |
| 4.6009739290 | PASS | transplant:neighbour | +0.762518 | +0.786382 | 26 | 8.031 | 370.571 |
| 4.6156185899 | PASS | transplant:neighbour | +0.774275 | +0.774872 | 26 | 8.031 | 370.571 |
| 4.6406185899 | PASS | transplant:neighbour | +0.755488 | +0.755488 | 26 | 8.031 | 370.571 |
| 4.6509739290 | PASS | transplant:neighbour | +0.747555 | +0.747555 | 26 | 8.031 | 370.571 |
| 4.6656185899 | PASS | transplant:neighbour | +0.736431 | +0.736431 | 26 | 8.031 | 370.571 |
| 4.6906185899 | PASS | transplant:neighbour | +0.717693 | +0.717693 | 26 | 8.031 | 370.571 |
| 4.7009739290 | PASS | transplant:neighbour | +0.710024 | +0.710024 | 26 | 8.031 | 370.571 |
| 4.7156185899 | PASS | transplant:neighbour | +0.699268 | +0.699268 | 26 | 8.031 | 370.571 |
| 4.7406185899 | PASS | transplant:neighbour | +0.681148 | +0.681148 | 26 | 8.031 | 370.571 |
| 4.7509739290 | PASS | transplant:neighbour | +0.673731 | +0.673731 | 26 | 8.031 | 370.571 |
| 4.7656185899 | PASS | transplant:neighbour | +0.663328 | +0.663328 | 26 | 8.031 | 370.571 |
| 4.7906185899 | PASS | transplant:neighbour | +0.6458 | +0.6458 | 26 | 8.031 | 370.571 |
| 4.8009739290 | PASS | transplant:neighbour | +0.638625 | +0.638625 | 26 | 8.031 | 370.571 |
| 4.8156185899 | PASS | transplant:neighbour | +0.62856 | +0.62856 | 26 | 8.031 | 370.571 |
| 4.8406185899 | PASS | transplant:neighbour | +0.6116 | +0.6116 | 26 | 8.031 | 370.571 |
| 4.8509739290 | PASS | transplant:neighbour | +0.604655 | +0.604655 | 26 | 8.031 | 370.571 |
| 4.8656185899 | PASS | transplant:neighbour | +0.594914 | +0.594914 | 26 | 8.031 | 370.571 |
| 4.8906185899 | PASS | transplant:neighbour | +0.578498 | +0.578498 | 26 | 8.031 | 370.571 |

Exact instrument at the span's two deciding points:
the weakest point (r = 4.4906185899, dir argmin) —
Type-I, all real, one timelike, f64/mp D3 agreement
1.0e-11 relative (the near-tangency scale); the DE
family's point (r = 4.5656185899, dir argmin) —
Type-I, all real, one timelike, agreement 1.4e-13.

Scope, stated exactly: jet-level pointwise reads in
944's form, as every deciding read of 944-957 — the
criterion is a jet-level statement. This is not a
member and not a construction; it decides the WRITE
question the scoping was charged with.

## 4. THE CONSTRUCTION CONSEQUENCE FOR 958

**958's doorway construction simplifies to an (a, m)
build: the shift profile never needs a write — its
S-budget for the doorway is zero.** The doorway step
is carried by the lapse level + lapse shape + the m1
loading, against the host's standing S-jet (s2 =
20.07 at the anatomy point). Two cautions ride with
the simplification, both measured in section 2-3:
(i) the pass jet is a coordinated point on the
rest-DEC edge — the construction must realise the
(a, m) jet jointly (957's fences also carry: the
loading layer's width <= ~0.04 by trapping, the lapse
elevation's edge lobes); (ii) the transplant family's
margin thins to +1.15e-04 mid-span (r ~ 4.49) before
the second family takes over at 4.5656 — a profile
interpolating between the two families crosses that
thin region, so the build should hold one family per
sub-span or price the interpolation explicitly.

## 5. RECORD

- Files: work/p970_registration.md (E-970-1..8 +
  amendment A-970-1), p970_lib.py (957's joint_read /
  spectrum_margins verbatim + accounting + NaN census),
  p970_stage0.py (entry controls), p970_stage1.py
  (anatomy point + shape map + fresh searches),
  p970_stage2.py (span scan), p970_stage3.py (mp
  confirmations); results/p970_stage0.json,
  p970_stage1.json, p970_stage2.json (the 42-radius
  table with host jets, best x, and full records),
  p970_stage3.json.
- Spend (E-970-7): audits 2 / 20; screens 813 / 8,000
  (stage 0: 1, stage 1: 619, stage 2: 193; f64 point
  reads 21,138); refined 8 / 800. Inside caps.
- No running phase disturbed; all banked records
  read-only.

NO ledger append. DESK: NO DATA CONTACT.
