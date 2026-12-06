# GATE-67 — R4 VERIFICATION APPENDIX

What this gate verified, and what it did not.
Subject: Phase 668's defended candidate (F2 STEP
family, s = 1 wide pose; banked object
phase668/results/p668_defended_candidate.json,
sha256 77fe178fff435332dbe81d1b7f528214b8cf
62e4b7253cb2ac5edebe6bcbc117; polish bank
idx 98). Pose (R_in, R_out, R1, R2) = (1.0,
29.0, 8.265634783213315, 21.734365216786685);
beta = 0.1363.

## 1. Layer scope — existence only

This gate is an EXISTENCE-layer (layer 1 of
the programme's test ladder) verification: a
single constructed metric whose total stress
tensor satisfies NEC, WEC, SEC and DEC
pointwise at the gate's audit scope. It does
NOT address formation (layer 2: whether such
a configuration can be assembled from
ordinary initial data), motion and stability
(layer 3: whether it persists or propagates),
or causality (layer 4: closed timelike curves
and related questions are not touched by any
read in this gate). No claim at those layers
is made or implied.

## 2. Coverage is finite

The deciding set is finite: 690 radii x 162
directions = 111,780 points per FD spacing
(two spacings, h = 0.0375 and h = 0.01875),
plus the dense continuum read over the window
[0.8656185899326059, 27.5] (classification
CONTINUUM-LEGAL), a 38-start gap map, and a
14,366-evaluation adversarial hunt. Between
grid points, behaviour is bounded by the
h-ladders and the polish maps, not proven.
Points whose total tensor scale falls below
the audit instrument's significance threshold
(thr = 3.113e-07) are the audit's floor
population: the defence, like the audit's
legality, is a statement about the
significant set. Vacuum-region margins are
identically zero in exact arithmetic and read
at the ~1e-13 FD noise floor; polishes
bottoming there are recorded as
nonsignificant endpoints, not as bottoms
(amendment A-669-3).

## 3. The metric is a float64 spline table

The constructed metric is defined by cubic
spline tables (the builder's _a, _m, _S
splines on a 2.5e-4 grid). The 50-digit panel
verifies the deciding points against those
same tables (coefficients converted exactly),
not against an analytic profile. A different
interpolation of the same construction data
is a different metric and is not covered.

## 4. The flat parametrisation direction

One coordinate of the candidate's parameter
vector (y[0] = c[0] = -2.680746e11) sits along
a direction the built metric is insensitive
to (668's disclosure, carried by this gate):
the audits, the gate reads and the symbolic
path all read the BUILT metric, and the
verified object is that metric. The parameter
value itself carries no physical meaning.

## 5. No matter model is exhibited

The verified stress tensor is the Einstein
tensor / 8 pi of the constructed metric. This
gate does not exhibit a matter Lagrangian or
field configuration whose stress tensor this
is; whether ordinary matter can source this
geometry is the supply / mating leg's
question, not decided here. What is verified
is that the total stress tensor of the
constructed geometry satisfies all four
energy conditions pointwise at gate scope —
the programme's no-exotic-matter standard
applied to the geometry as constructed.

## 6. Subluminal

beta = 0.1363: the configuration is
subluminal. No superluminal, formation, or
traversability claim is made. (For the
wormhole goal this gate changes nothing; for
the subluminal record it takes no read — the
record figure is unchanged.)

## 7. Mass parameter

The construction target is M_target =
6.11288573784887775 (geometrised units); the
builder's banked mass for this candidate is
M = 6.112885737848832, peak density rho_max =
3.0522280037821825e-04. No feasibility claim
(what such a mass distribution would require
in ordinary matter, or whether it can be
assembled) is made; see items 1 and 5.

## 8. Coverage notes from this gate's reads

- The repaired margins_mp classifier RAISED
  (ZeroDivisionError) at panel point MP5
  (r = 29.0, direction DIRS162[68]): its
  per-root projector divides by an in-cluster
  root difference that is exactly zero when
  an exactly-degenerate root pair sits inside
  a larger near-degenerate cluster. This is
  an instrument hole in the classifier's
  never-raises design (663's CB controls did
  not include such an input); MP5 is a
  coverage point, not a deciding point, and
  its float64 reads (wa at both spacings,
  audit4) stand in the panel record. The
  deciding points MP1-MP4 and MP7 classified
  normally (exactly one timelike root, no
  null roots).
- Panel points MP6 (r = 29.0, +x) and MP8
  (the R1 hunt's deepest endpoint, r = 28.689)
  are UNDECIDED AT GATE PRECISION in the
  registered sense: every margin of both
  paths lies within the pair's discrepancy
  scale (their tensors are tail-vacuum,
  margins ~1e-10 against FD noise ~1e-9).
  MP6's 50-digit DEC reads -1.021542e-10 and
  MP8's +1.780089e-10; neither point is a
  minimum of anything and neither is
  significant. They are recorded, not
  deciding.
- The sampled-NEC statistic reads below the
  eigenvalue NEC margin wherever the tensor
  carries momentum components (T_0i != 0):
  sampled = kappa x analytic with kappa the
  eigenframe boost factor (0.463 at the
  deciding point). The sampled NEC is an
  exact sign test and is used only as one
  (amendment A-669-8).
- The float64 formula check's registered
  5e-9 band was exceeded at one point
  (r = 4.800, formula vs wa = 5.354e-09);
  the discrimination read attributes the
  gap to the second-order FD path's
  truncation at the shell edge (formula vs
  audit4 = 1.774e-10). The recalibrated
  band (amendment A-669-7) is met at all
  20 points; the original band and its
  exceedance are preserved on the record.
- Gate-scope floor anatomy: at gate scope
  the legality floor is priced by
  near-vacuum median points (2.19e-10 at
  h = 0.0375), so the worst/floor ratios
  (960.7 / 3422.1) are far above the 3.0
  bar. On 668's smaller audit set the same
  object's floor was priced by the inner
  r ~ 3 shell (ratios 21.25 / 21.78). The
  ratio is a property of the audit set as
  well as of the object; both readings are
  on the record.

DESK: NO DATA CONTACT
