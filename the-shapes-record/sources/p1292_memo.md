# Phase 1292 — The box face through its thickness

**Verdict: K2 FAIL.** Every surface in the column fails —
0 of 34 reads pass. But the anatomy splits the expectation
the phase was charged under: the flux pair does **not**
re-form on the front/back faces anywhere in the wall's
thickness, and it **does** re-form, in full, on the side
face. The front/back faces are priced through their
thickness as one thickness-uniform tangential-tension
hairline. Door 2's second form closes on the completed
anatomy.

## Why this phase existed

1289 read the box's faces only at the wall's mid-surface
w = 0 — the one surface where S″(ξ) = 0 exactly and the
level-set Hessian vanishes on a flat face. There the flux
pair was absent and the front/back faces failed by a
whisper: a single tangential pressure −1.81e-05 at ρ ≈ 0,
NEC/WEC/DEC failing by exactly s, SEC by exactly 2s
(min margin −3.63e-05), D3n = 2.1e-105 dust-positive on an
exactly degenerate block. 1289's first banked remainder
was the catch: through the thickness the second jet peaks,
and by the 1287 wall-band anatomy the pair was expected to
re-form on the faces. This phase read the column.

## Route and entry controls

The route is 1289's `_tcov_mp_box` verbatim, driven
through a thin wrapper: at a face point at signed wall
distance w the carriers are evaluated at ξ = 24.205 + w
and the chain-rule geometry is the face's own (n = the
face's constant normal, inv_Rls = 0 exactly). In a face
patch the signed distance is exactly linear, so its level
sets are parallel planes at every offset — H = 0, dn = 0,
Q drops out identically — and the only w-dependence of a
face-column read is ξ. Host: 1253's all-carrier host,
β = 1.0, dps 50.

EC-STACK matches the banked record (3.12.3 / 2.5.5 /
1.18.1 / 1.3.0 / 1.14.0). EC-1289(a): all 19 rows of
1289's reads re-read through 1289's own `audit_box` —
**max abs diff exactly 0.0** on every compared field,
including the named w = 0 front-face row (Type-I,
im/s = 0.0000, min margin −3.627060762705679e-05,
D3n = 2.1415394043313564e-105). EC-1289(b): the column
wrapper's w = 0 front/back rows reproduce the banked
face rows at diff 0.0. No deciding read ran before the
gate passed.

## The ladder

Stated in the plan before reading: front and back faces
at u = w/w_tanh (w_tanh = 0.0075) ∈ {0, ±0.25, ±0.5,
±0.6584789484624083, ±0.88, ±1.25, ±2, ±3} — covering
w = 0, both candidate S″-peak surfaces (0.6585, the
analytic |S″| peak of the tanh carrier where tanh²u =
1/3; and 0.88, the registration's stated surface), both
signs, and the tails — plus the side face at u ∈
{±0.6585, ±0.88} as control rows. 34 reads. The back face
is the symmetry control: its audit scalars agree with
the front face's at diff 0.0 at **every** offset.

## The column (front and back faces)

**The flux pair never re-forms.** im/s = 0.0000 and
flux02 = 0.0 exactly at all 30 front/back reads; flux01
never exceeds 1.6e-54. This is not for want of second
jet: |S″(ξ)| reaches 198.4 at |u| = 0.6585 inside the
column. On a face whose normal is parallel to the motion,
S″ enters only the n–n second derivative, and the face's
reflection symmetries force the t–tangential flux slots
to vanish identically. The pair's carrier is not S″
alone — it needs the normal transverse to the motion, so
the jet (and the f′·H coupling) can reach the t–motion
flux slot. The w = 0 flux absence on these faces was not
a mid-surface accident.

**The tension failure is the same at every surface.**
At 28 of the 30 reads the block is Type-I and is, to
roundoff, a single tangential pressure at ρ ≈ 0 (every
other entry ≤ 1e-53): NEC = WEC = DEC = −s exactly and
SEC = −2s exactly at every Type-I surface, SEC binding.
s(ξ) moves smoothly — minimum 1.6148e-05 at u = −0.25,
1.8135e-05 at u = 0, up to 2.9841e-05 at u = +3 — and
D3n is dust-positive everywhere (4.0e-107 … 2.7e-105):
positive in sign, ~100 orders below the floor
F = 1e-08, because the block is degenerate to roundoff.
The D leg fails by degeneracy at every surface, exactly
as at w = 0. The closest surface is u = −0.25
(min margin −3.2296e-05), closer than w = 0 only because
s dips there; it fails the same two legs by the same
pattern, and no surface is a near-pass in the D leg.

One classification note: at u = +0.88 (both faces) the
banked classifier returns non-Type-I with D3n = 0.0
exactly, on a block identical in character to its
neighbours (single tangential entry −2.8076e-05, all
other entries ≤ 3.4e-55, flux02 = 0.0, im/s = 0.0000) —
a degeneracy-classification artefact at roundoff scale.
The surface fails under either classification, so no bar
turns on it; it is noted here, not amended away.

The columns' worst surface by scale is u = +3
(s = 2.9841e-05, min margin −5.9683e-05) — identical in
character to every other surface.

## The side-face controls

The side face tells the opposite story. At w = 0 (1289)
it was nearly quiet: s = 0.0374, flux02 = 0.00145,
im/s = 0.0129, non-Type-I by a 1.3% pair. At the
S″-peak offsets it is **fully flux-dominated**:
im/s = 0.9995–1.0000, s = 2.57–2.80, D3n = −26.4 …
−31.3, non-Type-I at all four rows — the standard
wall-band character, and the column set's worst points.
Quantitatively, flux02 = −0.01409 · S″(ξ) at all four
rows, the ratio constant to four digits: on the side
face the flux is the second jet, linearly, exactly as
the 1287 anatomy predicts. Same |S″| as the front/back
peaks; opposite outcome; decided by the normal's
orientation to the motion.

## Reading

1289's remainder expected the pair to re-form on the
faces through the thickness. For the front/back faces
that expectation is refuted: their quietness at w = 0 is
a property of the whole column, because the geometry
that would carry the flux — a normal transverse to the
motion — is absent at every offset, not just where
S″ vanishes. What the thickness actually contains on
those faces is the mid-surface failure, repeated: a
tangential tension of order 2e-05 at ρ ≈ 0, failing the
margin legs by exactly its own scale and the D leg by
degeneracy, at every surface. The side face, by
contrast, was quiet only at its mid-surface, and off it
the wall band returns in full.

So the box's faces are priced through their thickness:
front/back — a value-level hairline, the thinnest
failure on the Door-2 record, but a failure at every
surface on two legs; side — mid-surface quiet, wall-band
violent off it; edges — as 1289 priced them, the worst
points of the box (s ~ 1/ρ_e). Door 2's second form
closes on this anatomy. No pass exists anywhere in this
form.

**Spend: {0 audits / 0 screens / 53 refined}** vs caps
{40 / 120,000 / 6,000} — exactly the plan's projection
(EC-1289 19 + column 34). No incidents.

Not posed: the box's vertices; other carrier sets on the
box (the front/back failure is a value-level hairline —
whether a carrier set with non-negative tangential
pressure at ρ ≈ 0 exists is a different question, and
the D leg's degeneracy would still have to be answered);
finite-length / global consistency. No successor is
charged by this phase. Nothing here is a member or a
continuum statement. BREP and 982's member remain NOT
FTL-legal at every outcome.
