# Phase 1277 memo — THE CROSSING CLUSTER: ARTEFACT CHECK
# AND THE D-LIFT COMPOSITION AT u = 0.98 (MEMBER LINE)

**VERDICT: K2 FAIL** (registration bars, entry 2491).
The crossing is real as a balance and empty as a pass.
Q1: the cluster is the smooth outer tail of the host's
_S profile, where the u-rise genuinely closes the pair
(at u = 0.5014 the whole tail is pair-open; at u = 0.98
it is Type-I from the cluster outward) — but the balance
sits at the floor min_margin ≈ −s (margin/s ≈ −1), its
absolute margin is small because the block scale there
is small (s ≈ 6.49e-5), and its D leg is dust at every
tail point. The registered pure-tail-artefact limb does
NOT fire (the cluster's median margin/s is better than
the band's), so K2 does not rest on Q1. Q2: the HDN-4
composition transplants cleanly — its interior is fully
legal at every amplitude, the 1186 property surviving on
this host — but at the centre, the only cluster point
inside the support, the write trades the legs against
each other: margins improve monotonically and cure at
k = 16 while D3n degrades monotonically and never
reaches F at any amplitude. No full pass exists at any
cluster point at any k. The heavy-core direction is
therefore priced as a shrinkage race the D leg wins,
and closed at kill-test depth with the race banked.
1276's K1p stands on its registered bars; this phase
decided what the crossing is made of. 1271's pass stays
a screen. BREP and 982's member remain NOT FTL-legal.
Spend {0 audits / 0 screens / 658 refined} vs caps
{40 / 120,000 / 6,000}; no guard softened; no pickle.
Ledger not touched.

## Entry controls — both pass

- EC-STACK: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1
  / mpmath 1.3.0 / sympy 1.14.0, matching the banked
  record.
- EC-U98 (REPRODUCTION, same path — p1276_lib's route
  imported verbatim): 1276's best rung (u = 0.98,
  eps = +0.04, beta = 1.0) re-read on all 120 grid radii
  vs 1276's banked rows on 1274's EC field list — **diff
  0.0 on every field, 0 mismatches**; summary assertions
  exact (44 Type-I, best min_margin
  −6.327799305413324e-05). The EC rows fix the no-write
  references: median min_margin over the closed set
  −3.0150620293409357, median s 1.9012213202077364,
  D-healthy 23 of 44.

## Q1 — the artefact check

**The cluster address at banked compactness.** At
u = 0.5014, r = 24.23475 is **not Type-I at all** (the
pair is open: s = 3.233001447475049e-4, D3n =
−4.179518841444394e-07, margins undefined — margin/s
undefined there, banked as the finding). In fact **0 of
the 60 tail points** (r ∈ [24.22025, 24.24975]) are
Type-I at u = 0.5014. The fresh ctrl tail rows reproduce
1267's banked rows at diff 0.0 on all 30 in-grid radii
(the consistency check, after the I-1277-1/4 repairs).

**What the u-rise did at the address.** At u = 0.98 the
address is Type-I with min_margin −6.327799305413324e-05
at s = 6.488202667087617e-05: margin/s = −0.9753. The
pair closure is genuine (Type-I is a scale-free
property, and it is new — it does not exist at this
address at banked u). But the balance sits essentially
at the Type-I floor: across the five cluster points
margin/s = −1.1489 / −1.0716 / −1.0265 / −0.9965 /
−0.9753 (median −1.0265), i.e. min_margin ≈ −s — the
shallowest balance a Type-I point can carry — and the
absolute margin is small because s is small.

**The registered statistic.** Cluster median margin/s
**−1.0265462894831021** vs the band closed set's median
margin/s at the same u **−1.5187995154143554** (44
points). The cluster is *better* than the band's typical
closed point on the registered statistic, so limb (i)
of the artefact characterisation fails and **the
pure-tail-artefact limb does not fire**. This is banked
plainly: on the programme's own registered measure the
cluster is not the band's worst balance; it is its
best-margin point precisely because its scale collapsed
to where margin ≈ −s is a small number.

**The tail anatomy (limb (ii)'s evidence, banked
either way).** The cluster is not a localised feature.
The host's jets at r = 24.23475 (identical at both u —
the u-pose moves only _m's anchor): _S = 1.0391e-5
(0.036% of S0 = 2.8990e-2 — the profile is fully
transitioned), _S' = −2.7700e-3, _S'' = +0.73815;
_m = 6.0692 (u = 0.5014) / 11.8617 (u = 0.98), 2m/r =
0.50087 / 0.97890, B = 2.0035 / 47.392. The block at the
cluster is smooth and slowly varying, its scale set by
the (1,1) entry (−6.488e-5, constant to 0.04% across
the cluster), diag (−5.61e-6, −6.488e-5, +4.476e-5),
flux02 −1.36e-5 → −2.32e-5 across the five points,
cure_ratio 1.09 → 1.85. The same structure continues
past the grid edge: at u = 0.98 all 35 tail points from
24.23275 to 24.24975 are Type-I, margin/s improving
monotonically −1.1489 → −0.9143 (asymptote), while
**D3n rises only to a plateau ≈ 6.02e-9 — below
F = 1e-8 at every tail point**. The D wall is not a
cluster property; it covers the whole tail.

## Q2 — the D-lift composition

**The pose (stated in the plan before reading).** The
HDN form *can* be posed on this host, so the M2
fallback was not invoked: the write is a closed-form
bump perturbation of the four carriers
(p980_lib._write_eval_mp, imported verbatim), and the
smooth host exposes the same carrier interface. ONE
anchor write group: the banked narrow group (profiles
da, dm, dS, sigma; width 0.0002) with centres moved to
r_c = 24.23475 and jets scaled by k ∈ {1, 4, 16} —
1179's priced HDN ladder; k = 4 is the HDN-4 form named
in the registration. Support [24.23455, 24.23495]; of
the grid radii only the centre lies inside it. The
k = 0 control (composed host, jets zeroed) reproduced
the EC-U98 rows at the five cluster radii at **diff
0.0** before any ladder read was taken (after the
I-1277-3 repair).

**The reads** (beta = 1.0, eps = +0.04, full grid +
6 interior probes per k; 378 refined):

| k | centre D3n | centre min_margin | cluster passes | interior (6 probes) | median margin (closed set) |
|---|---|---|---|---|---|
| no write | 4.526e-9 | −6.3278e-5 | 0 | — | −3.0150620293409357e-3 |
| 1 | 4.328e-9 | −5.7636e-5 | 0 | all pass | −3.0150620293409357e-3 |
| 4 | 3.024e-9 | −4.0933e-5 | 0 | all pass | −3.0150620293409357e-3 |
| 16 | 4.857e-10 | **+2.4483e-5** | 0 | all pass | −3.0150620293409357e-3 |

- **The interior is clean at every amplitude, at full
  strength**: all 6 probes (±5e-5, ±1e-4, ±1.5e-4) are
  full passes at every k (margins +3.37e-2 … +3.27,
  D3n 4.9e-5 … 5.2e-1). The HDN family's defining
  property from 1186 — an interior that does not
  violate — survives the transplant onto the smooth
  host. The write builds a genuinely legal shell
  *around* its centre.
- **The centre is the exception**: at the exact centre
  the write's first bump derivative vanishes, the block
  stays tail-dominated (s 6.489e-5 → 6.490e-5 → 9.121e-5
  across the ladder), and the two legs trade against
  each other along k — margins improve monotonically
  (−6.33e-5 → −5.76e-5 → −4.09e-5 → +2.45e-5, cured at
  k = 16) while D3n degrades monotonically (4.53e-9 →
  4.33e-9 → 3.02e-9 → 4.86e-10). **D never reaches F at
  any amplitude — the ladder does not lift the centre's
  D leg at all; it lowers it.** The pass-shaped region
  the write creates lives at its interior offsets, not
  at its centre and not at any cluster point.
- The other four cluster points lie outside the support
  and read bit-identical to the no-write rows at every
  k (banked as posed).
- The closed set's median margin is identical to the
  no-write reference at every k (the write touches one
  grid point, not the median point; 44 Type-I at every
  k). The median condition of K1p would have been met
  had a pass occurred; it is not what failed.

**Verdict basis.** K1p does not fire: no full pass at
any cluster point at any k (the centre fails the D leg
at every k; the interior passes are not cluster
points). K2's Q1 limb does not fire (limb (i) fails on
the registered statistic). **K2's Q2 limb fires**: at
every amplitude the priced ladder produces no clean
D-lift at the centre — D3n(centre) < F at every k — so
the composition as priced cannot convert the crossing.
The heavy-core direction is priced as a shrinkage race
the D leg wins, and closed at kill-test depth with the
race banked: the u-rise buys Type-I balances at
margin/s ≈ −1 by collapsing s, the D leg sits at dust
across the whole region the balances live in, and the
one interior-clean D-carrier on the record, placed at
the crossing, spends its D at its own interior offsets
and takes D away from the centre it was aimed at.

## Spend

{0 audits / 0 screens / 658 refined} vs caps
{40 / 120,000 / 6,000}. Plan projection 593; the +65 is
the disclosed repair re-charges (I-1277-1: 30,
I-1277-2: 30, I-1277-3: 5, I-1277-4: 30, less the
30 tail-float ctrl reads the shared-store skip never
charged beyond their first performance — full per-stage
account in p1277_spend.jsonl, the phase's own file,
verified before first charge; the guard sat inside
every charge path and never fired). One append-only
spend file; records banked as they completed.

## Incidents

- **I-1277-1** (in p1277_q1.json): the TAIL radii
  (24.22025 + j·0.0005) differ from the grid radii in
  the last bits at 19 of 30 in-grid radii; the first
  consistency check over them was a comparison at
  ≤ 2e-15 point perturbation (182 field mismatches, all
  ≤ ~1e-12 relative, classification fields in
  agreement), not a reproduction. Repaired by re-reading
  at the exact grid floats; the final check is at diff
  0.0, 0 mismatches. 30 refined re-charged.
- **I-1277-2** (in p1277_q1.json): the first ctrl-tail
  stage shared the u = 0.98 store, so the ctrl host was
  silently never read beyond the grid and the first
  banked ctrl tail table showed the u = 0.98 rows for
  j ≥ 30. Caught on inspection (identical values at both
  u); repaired into its own store (30 refined). No
  deciding statistic used the affected rows.
- **I-1277-3** (in p1277_q2_control.json): the first
  k = 0 control used the cluster decimal literals, which
  differ from the grid floats in the last bits at 4 of 5
  radii (30 field mismatches, ≤ ~1e-13 relative; the one
  bit-identical radius matched at diff 0.0). Repaired at
  the grid floats: diff 0.0, 0 mismatches. 5 refined
  re-charged; no ladder read had been taken.
- **I-1277-4** (in p1277_q1.json): the first grid-float
  repair stage indexed RADII[30:60] (inner band
  24.19025–24.20475), not the tail (grid index of
  24.22025 is 90; of 24.23475, 119). The first banked
  tail table's j < 30 segment and cluster-address row
  (which was the wall centre's row) are superseded by
  the grid2 stage over RADII[90:120]; the wrong-index
  reads (30 refined) stand banked under their true
  radii in p1277_q1_grid_rows.json. No EC or Q2 read
  was affected.
- **I-1277-5**: the first Q2 summary took its 'centre'
  from RADII[59] (24.20475, outside the support — hence
  identical across k, briefly suggesting a cache
  aliasing that did not exist). The store rows were
  always correct; the corrected summary (centre =
  RADII[119]) supersedes it in p1277_q2.json. No read
  was re-taken and no charge resulted.

## What remains

- The centre-D anatomy is the composition's open
  question, stated as a new-registration candidate, not
  charged here: on this host the anchor's D-lift lives
  at its interior offsets (where the bump's first
  derivative is nonzero), not at its centre — the
  reverse of the geometry 1179 measured on BREP, where
  the anchor radius itself carried the member's block
  scale. A placement that puts the target point at an
  offset inside the support (a displaced anchor, or a
  bracketing pair in the M2 geometry — the M2 form was
  not posed here, the registration's condition for it
  not being met since HDN was posable) is the named
  successor question for any future D-composition on
  the smooth host.
- Whether the crossing survives u > 0.98 toward the
  trapping edge (1276's remainder) is untouched by this
  phase and gains nothing from it: the D plateau
  (≈ 6.0e-9) and the margin/s ≈ −1 floor are already
  the tail's asymptotic state at u = 0.98.
- No member standing moved. BREP stands; 982's member
  and BREP remain NOT FTL-legal at every outcome of
  this phase.

Ledger not touched.
