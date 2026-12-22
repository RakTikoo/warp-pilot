# Phase 1118 — THE STATE-FORM KILL-TEST:
# SCOPING MEMO

The registration is `p1118_registration.md`;
this memo records what the test measured, cell
by cell, the anatomy, the closure the charge
attaches to the outcome, and the incidents on
its face.

## The test, in brief

1117's kill-test re-run with ONE change: the
variables are the member's STATE-FORM
coordinates — (z[45] + pieces[3] + shelves)
through build_pieces940, the generating
parametrisation of 943's host — whose moves
touch each kill cell, in place of the host
carriers' knot values. The cells (KT-1, KT-2,
KT-3; KT-C the doorway control), the baselines
(from `phase1113/results/p1113_baselines.json`,
primary records only), the FD/LP solve form
and separability table, the deciding reads on
the mp route via that_mp987, and the bar —
(L) sampled_m defined and ≥ +5e-08, (G) the D
floor not spent past the cap allowance — are
1117's, unchanged. EC-S1 verified the state
perturbed here is 943's banked state, field by
field exact; EC-B1 verified the
zero-perturbation state path IS build980's
path (carrier jets at all 28 read radii, max
diff 0.0; the host cache exact on the full
grid, mutation check 0.0).

## The measured coherence structure (stage 0's
## touch map — the registration's predictions,
## corrected by measurement before any
## deciding read)

The touch map (every coordinate probed at +h
and +100h; the response read on the host
carriers' value/d1/d2 at all 28 read radii)
finalised the subsets. The measured structure
is sharper than the registration predicted:

- **The effective variables at the cells are
  the density coefficients z[1..15] (c_1..c_15)
  at every cell** — 15 of the 30 y coordinates.
  Their responses at the thin_sec cells are
  ~1e-8 per h (~1e-6 per 100h); they move the
  carriers through the density chain (rho → m,
  a) exactly as posed.
- **z[0] (c_0 = −2.7e11) is inert at every
  cell** (responses ≤ 2.3e-19 at 100h).
- **The entire S-side host block — z[16..28]
  (the a_i modulation coefficients and q) — is
  EXACTLY inert at all four cells (response
  0.0 at both probes).** The registration
  predicted these would touch through the
  g-chain's global normalisation k. They do
  not: at every kill-cell radius the S the
  certificate reads is either pinned (S = 1
  where the g-chain's integral has not yet
  accumulated) or shelf-overwritten by the
  later construction stages, so the host's raw
  S modulation never reaches a comb address.
  z[29] (r_m) registers only at ~1e-16 — the
  grid-insertion noise of its own construction
  point — below threshold, out of every subset.
- **win_arr (z[40:45]) is EXACTLY inert at
  KT-2** (response 0.0), against the
  registration's prediction: the arrest shelf
  is applied BEFORE the pieces in
  build_pieces940's sequence, and pieces[1]'s
  construction overwrites its contribution at
  the cell's radii (12.58–12.62) exactly.
- Within the windows that do touch, only the
  **s_lo edge, the L* level, and the shelf's
  hi edge and level** register; the a, b and
  s_hi window coordinates are exactly inert at
  the read radii (their ramps do not reach
  them). shelf_cr is exactly inert everywhere,
  as registered (it is inert under build940
  while shelf_pb is set — confirmed, not
  assumed).

Final subsets: **KT-1: 15** (z[1..15]);
**KT-2: 19** (z[1..15] + pieces[1][2],
pieces[1][4], shelf_bl[1], shelf_bl[2]);
**KT-3: 15** (z[1..15]); **KT-C: 19**
(z[1..15] + pieces[0][2], pieces[0][4],
shelf[1], shelf[2]).

## Entry controls (stage 0) — ALL PASS

- EC-M1: spec identity exact (376 writes +
  3 s_redesigns).
- EC-S1: the perturbed state == 943's banked
  state, all eight fields exactly.
- EC-69: the four kill cells re-selected by
  rule; bounds identical to
  `p1113_baselines.json` at every digit.
- EC-B1: (i) state-path jets == build980 jets
  at all 28 read radii, max diff 0.0;
  (ii) host cache vs a direct build940 on the
  full grid, diff 0.0; two consecutive cached
  builds, diff 0.0.
- EC-M2: baseline certificate reads at the
  four cells reproduce `p1113_baselines.json`
  through BOTH the build980 path and the state
  path (8 reads × 21 refined; None/inf
  patterns exact; all |Δ| inside the
  comparison bars).
- EC-F: foreign spend files (1049, 1108,
  1113, 1115, 1117) byte-identical at close.

## The kill-test (stage 1)

One deciding read per cell was spent (the best
state; at every cell the best state was the
final accepted state, so alternate (a) never
fired; no separability probe state satisfied
alternate (b)'s f64 condition anywhere).

### KT-1 — the comb address (thin_sec, β = 1; baseline m undefined): (L) ✗ (G) ✓

The ascent ACCEPTS steps (1117's stalled at
iteration 1): iteration 1 defines all 9
samples on the surrogate (3 → 9) and lifts the
min margin −4.29e-11 → −1.67e-11; iteration 2
adds +1.5e-15; iteration 3 stalls
(no-improve ×4). **The deciding read confirms
the definedness gain on the mp route:
sampled_m DEFINED at −1.6744799710489927e-11**
— the first family to define this cell's m
leg at a finite level through the deciding
route (1113's covering writes defined the
samples but landed at −865.419; 1117's
deciding read reproduced the undefined
baseline). B_m is still inf, and the level is
~3,000× short of +5e-08. (G) passes with the
D floor unmoved in substance (floor_D
−1.27e-21 against the baseline's −6.83e-22,
allowance 1e-08). The separability table
shows why the ascent plateaus: the best
single-coordinate level response in the whole
subset is +4.45e-11 per 100h (z[2], z[13],
z[6] all at that value — the density
coefficients act as one coherent direction at
this address), bought at Δmin_D +2.2e-25 —
the D leg IMPROVES under the same probes.
There is no more level in the family at this
address; what is missing is not guard room.

### KT-2 — the deepest level (band_left, β = 0.1363; baseline −426.406): (L) ✗ (G) ✓

Three accepted steps on the surrogate (its own
min margin −427.377 → −427.337 over the 8
samples the f64 route defines at this cell —
the known surrogate/mp definedness divergence
at KT-2, 1115's fidelity note; the deciding
reads are mp and unaffected), then a stall
(no-improve ×4). **The deciding read:
sampled_m −426.3663739590866 — a genuine
+0.040 of level over the baseline — B_m still
inf, and floor_D −225.0993130431529 against
the baseline's −225.03984183632403: the D
floor spent 0.06 against an allowance of
22.50.** This is the mirror image of 1117's
KT-2, where the knot form bought +118.17 of
level and spent the D floor to −1302.10
((G) failed 58× over allowance). The state
form spends nothing and buys almost nothing:
the best single-coordinate response in the
table is +2.54e-03 per 100h (z[3]) at a D cost
of +1.4e-14, and the shelf coordinates at the
cell (pieces[1][2]/[4], shelf_bl[1]/[2], whose
carrier responses are the largest in the map —
42 per h for pieces[1][2]) move the level no
further in combination: the LP's best states
sit at the registered boxes on z[1] and z[2]
and still land 426 short. The level at this
address is not guard-bound; it is reach-bound.

### KT-3 — the hairline cell (thin_sec, β = 1; needed move 5.02e-08): (L) ✗ (G) ✓

One accepted step, then a stall (no-improve
×4). **The deciding read: sampled_m
−9.43992915144282e-13 (baseline
−1.872642766418902e-10 — the level bought
+1.86e-10, 0.37% of the needed move), B_m
8.191446761614963e-10 (baseline
3.230309550041663e-09 — the m variation
IMPROVED 4×), floor_m −8.200886690766406e-10
(baseline −3.4175738266835535e-09 — improved
4×), floor_D −6.50391518169509e-25 (baseline
−7.449083423621221e-25 — improved).** Every
quantity on the read improved under the
state-form move, and the level still lands
~5.1e-08 short of the bar. The separability
table's best response is +1.86e-10 per 100h
(z[3], z[10], z[6]) at Δmin_D −2.9e-26: at
the cheapest discriminator in the record, the
coherent family moves everything in the right
direction at ~1/270 of the needed rate, and
the ascent's plateau is the family's plateau
(the f64 and mp min margins agree at
−9.44e-13 to 1e-24 — the plateau is the
field's, not the instrument's).

### KT-C — the doorway control (not in the bar)

Two accepted steps, then a stall. **The
deciding read: floor_m −0.3722675632590535
against the baseline's −0.37299550473583537 —
1049's B_m wall is MOVED, by +7.28e-04**
(B_m 0.37226804461790597 against
0.3729959862546109), the first family to move
it at all (1113, 1115 and 1117 each reproduced
it at diff 0.0 or stalled against it). The
wall stands in substance — the floor is still
0.372 short of zero, and the move is 0.2% of
the distance — but its digit-exactness against
the write and knot families does not extend
to the state form. (The control's (L)/(G)
print (pass) is the baseline's own standing —
sampled_m was already +4.8e-07 — and is not a
bar event; the control is not in the bar.)

## The coherence comparison (against 1117,
## from its primary records)

The registration posed the coherence claim as
a claim the reads would judge. The judgement
is two-sided, and both sides are measured:

- **The claim's D-side prediction HOLDS.**
  In knot form, the level-moving channels
  spent D at 1e7–1e10× the level bought
  (KT-1's S knots ~1e10×; KT-C's ~5e7×;
  KT-2's accepted steps spent floor_D to
  −1302.10 against a 22.50 allowance — (G)
  FAILED). In state form, the level-moving
  probes spend D at ~1e-14–1e-25 per unit
  level (the worst D entry in any cell's
  table is −1.7e-25 at KT-1, −6.8e-15 at
  KT-2), and **(G) PASSES AT ALL FOUR CELLS**
  — at KT-1 and KT-3 the D floor is slightly
  IMPROVED by the best states. Coherent moves
  do not spend the variation. That part of
  the form's advertised difference is real.
- **The claim's level-side hope FAILS.**
  The same coherence that protects the D
  floor caps the level: the family's level
  reach saturates at +4.45e-11 (KT-1),
  +2.54e-03 single-coordinate / +0.040
  combined (KT-2), +1.86e-10 (KT-3) per the
  registered motion — against needs of
  +5e-08-from-undefined, +426.4, and
  +5.02e-08. The min-margin sample's margin
  is set by the member's field pattern at the
  comb address; a coherent move shifts the
  whole pattern and the minimum tracks it,
  plateauing orders short at every address.
  Level and D-variation DO separate in the
  state form — and the separation does not
  save the design, because what binds is the
  level itself. **The bar fails at all three
  kill cells on (L) alone.**

The families now measured against this
signature: needle writes, covering writes in
both ascent forms, zone carriers, host knot
values, and the host's generating state —
SIX. In five, the trade (level bought with
variation) was the wall; in the sixth the
trade is absent and the level's own reach is
the wall. Both are the same underlying fact
stated two ways: at the comb addresses, the
member's field admits no motion — free or
coherent, local or global — that lifts the
attaining sample's margin to the certificate
line while the certificate's other terms
stand.

## The closure (as charged at entry 2193)

**THE CONTINUUM-FIRST ROUTE UNDER GATE-69's
REOPENING CONDITION IS DECIDED IN EVERY POSED
FORM** — repairs, the zone-scale design,
member writes in both ascent forms, the host
builder in both parametrisations. **The
closure is structural, with reopening
conditions: a changed base — a member/host
whose field does not couple the m level and
the D variation at its comb addresses — or
the certificate's terms becoming design
variables, the latter outside the standing
discipline and not a reopening this programme
can grant itself.**

One anatomy note for the record, sharpening
(not altering) the first reopening condition:
this phase measured a form in which the
level and the D variation do NOT couple at
the comb addresses ((G) passed everywhere,
the trade signature absent) and the bar still
failed, on level reach. A changed base must
therefore satisfy more than decoupling: its
comb-address levels must be REACHABLE within
its own family's motion — the attaining
samples' margins must actually move, at the
needed rate, under the moves its
parametrisation affords. A base that merely
decouples would reproduce this phase's
outcome.

## Incidents

- **I-1118-1 (stage-0 run 1 killed; machinery
  repaired before the rerun):** run 1 died
  silently mid-touch-map (after touch z[26],
  no traceback — consistent with an OOM
  kill). The host cache as first implemented
  memoised EVERY distinct y, and each cached
  GradedProcaccia master holds ~35 MB, so the
  probe loop accumulated masters without
  bound. Repaired: the cache holds the BANKED
  y only (the only key that recurs — base
  evals and zero-delta builds); every other y
  is built fresh by the original build_host.
  EC-B1(ii) covers the repaired device (diff
  0.0 against a direct build, mutation check
  0.0). Run 1 spent 0 refined (it died before
  EC-M2, the first charged reads — verified
  on the spend file before the rerun). No
  bar, cell, subset rule, or scale changed.
  The registration's machinery note describes
  the memo as implemented at registration;
  this bounded form is the amendment, recorded
  here on the memo's face (the A-1117-1
  handling).
- The registration's predicted touch sets
  were corrected by the stage-0 measurement
  in the four particulars listed in the
  coherence-structure section above (the
  S-side block's exact inertness, win_arr's
  exact inertness at KT-2, z[0]'s inertness,
  the window coordinates' partial touch).
  The corrections were on the stage-0 record
  BEFORE any deciding read; the bar, the
  cells and the scale rule are as registered.

## Spend

Stage 0: 0 audits / 0 screens / 168 refined
(entry controls). Stage 1: 0 audits / 107
screens / 84 refined (4 deciding reads) /
10,656 f64 points. **Totals: 0/10 audits,
107/1,500 screens, 252/600 refined** — inside
every cap, and on the priced core (~250
refined / 100 screens). Nothing here changes
982's member's standing or Gate-69's refusal.
