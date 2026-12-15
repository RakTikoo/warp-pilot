# Phase 924 — THE TERMINAL COMPOSITION

**Verdict: T1 — THE TERMINAL COMPOSITION CARRIES.**

Registration: `phase924/work/p924_registration.md` (E-924-1..9), filed
before any deciding read. Brief: `phase924/work/p924_brief.md`. Driver:
`phase924/work/p924_run.py`; lib: `phase924/work/p924_lib.py` (the
lineage stack re-exported through 923's lib; the composition build is
build923, whose pieces[0] routes through the same apply_shelf911 as
921's build).

## What was composed

921's carried member (door_a = 4.28; the wide doorway shelf
(4.3006185899, 4.6806185899) at L1 = 0.9526061696608257 on 908's A1
base; on-lattice debt 130 = band_left 26 + band_right 52 + cf_17p4 52,
doorway 0) with 915's two pair-shelf writes applied on top (band_right
[15.94, 16.04] at L1 = 0.054987060766240214; cf_17p4 [17.49, 17.59] at
L1 = 0.06170069522063065). This is the terminal composition of the
shelf endgame: the doorway write that closed the doorway block and
the pair writes that closed both pair blocks, on one member. (923
composes the rung-2 doorway with the same pair writes; this
composition is on the door_a = 4.28 doorway and does not duplicate
it.)

## Stage 0 — entry controls (PASS, 42 checks)

All three parents verified through their own build paths at diff 0.0:

- (a) 908's A1 member through build905: legs/objectives rt-equal,
  signature canon-equal, floors905 equal, gate debt {208, doorway 78},
  β1 debt {210, 78, 9 radii}, gate map and eigenvalue summary equal
  to 908's banked records, F9 at the reference.
- (b) 921's carried member through build911: state lists equal to
  the member record's; legs/objectives rt-equal to
  `p921_cand_block.json`; signature canon-equal to the cand block's
  and the member's; floors911 equal and holding at spent []; gate
  debt {130, doorway 0} equal to the member's; β1 debt {132, 0, 6
  radii} equal; gate map frac 0.9890350877192983, bad 130, ext blocks
  equal; eigenvalue summary equal to the member's and to the cand
  eig record's, clause clearing.
- (c) 915's carried composition through build915: legs/objectives
  rt-equal, signature canon-equal, floors915 equal and holding, gate
  debt {104, doorway 78}, gate map frac 0.9912280701754386, bad 104,
  eigenvalue summary equal, clause clearing.
- (d)/(e)/(f) the composition build's cross-form controls: build923's
  S grid equals build905's at the seed specs, build911's at 921's
  specs, and build915's at 915's comp specs — **all three diffs
  exactly 0.0** — with legs/objectives/debts equal to the parents'
  own-path reads in each case. The composition build is bit-exact
  against every parent's own build path before it is trusted with
  the composition.

## Stage 1 — the composition (EXACTLY ADDITIVE; carried)

The composition battery (tag `comp`, build923):

- **On-lattice gate debt 26 = band_left alone** (doorway 0,
  band_right 0, cf_17p4 0, cluster_right/res_21/res_23/other 0) —
  the registered prediction met exactly. Gate dense step
  **0.9978070175438597** (= 1 − 26/11856).
- **β1 debt 28 FD / 26 exact-corrected**: the FD 28 is band_left's
  26 plus the 2 points at r = 12.6156185899 (900's near-degeneracy
  artefact, inherited by locality; the debt map's conditional
  correction applies: FD − 2 = 26). β1 dense step FD
  0.997638326585695; exact-corrected 0.9978070175438597, equal to
  the gate's.
- **Additivity EXACT on every leg**: predicted block tables (doorway
  and band_left from the 921 parent, the rest from the 915 parent)
  equal the read tables at both scopes — gate {band_left 26, all
  else 0}, β1 {band_left 28, all else 0}; totals 26/26 and 28/28.
  **The interaction term is exactly zero** — the composition law
  (885/894/897/915) holds across the doorway/pair boundary.
- **floors924 hold in full, spent []**: SET exactly 1.0 at both
  spacings; both refined legs exactly 1.0; Tier Ms bit-identical to
  the lineage (gate +2.1117244022261854e-07, β1
  +8.315388894943352e-08); **F9 at the reference** (β1 dense worst
  +8.211979711590172e-08, spend exactly 0.0); F10 holds (both step
  legs above the higher parent's pair, 915's 0.9912280701754386 /
  0.9910593792172739).
- **The eigenvalue clause clears**: shell minima
  +8.552357655935216e-08 (h0.0375) / +8.539029203920475e-08
  (h0.01875) at r = 4.0, zero non-Type-I points in the mask at
  either spacing, consistent with the shell read.

## The extended form (entry-1963 fixed-baseline counting)

Seed = 921's carried member; its flagged-radius set and block
structure are the fixed baselines (`p924_recount.json`).

- **Out-of-block decided totals equal the seed's at both scopes**
  (74 gate / 78 β1, candidate = seed) — the composition gains
  nothing and loses nothing outside the blocks.
- **Doorway zone decided totals equal the seed's** (74 gate /
  78 β1): the doorway zone's residue is exactly the sub-ramp
  interior, unchanged by the pair writes (mid 4.2906185899: 26
  genuine in all directions; mid 4.3010/4.6906 sub-ramp points
  genuine; irr 4.7010 exact-clean; the irr 4.700973929 negative
  flags adjudicate exact-clean at +1.32e-06 — the stencil artefact,
  decided by the exact instrument).
- **Pair zones at their registered bars**: band_right decided
  103 gate / 104 β1, cf_17p4 decided 103 / 104 — the off-lattice
  residue is exactly the edge radii no in-ramp shelf can
  interior-cover (915's anatomy), untouched by the composition.
- Band_left zone decided 91 gate / 93 β1 (≤ seed).
- **All five guards pass**: (a) no displacement (no candidate
  decided-bad radius outside the seed's flagged set and the fixed
  blocks); (b) zone totals held; (c) the cluster shell exactly
  untouched under the A1 blocks (the only FD-bad points outside
  them are the known shell: mid 24.1906185899 ×26, irr
  24.200973929 ×26, per scope); (d) no unexplained negatives;
  (e) on-lattice blocks held (doorway 0/0, band_left 26/28,
  pairs 0/0, all others 0).

## F11 — the threshold floor (HOLDS)

r* = 4.5156185899 sits strictly interior to the candidate's shelf
(4.3006185899, 4.6806185899). The β = 1.0 anchor is clean (26/26
Type-I, no negative direction, no bad mp target). The exact stage
reads **no onset in (1.1875, 2.0]**: every rung Type-I in all 26
directions, DEC min positive throughout, **+1.520155850141835e-07
at β = 2.0** — matching 921's read at the same address to all
digits. The second path concurs at the four registered rungs.
**Outcome: GONE.**

## Carriage and confirmation

Eligibility: floors924 hold; eigenvalue clause clears; the
extended leg confirms; F11 holds; additivity exact. The
confirmation re-read (tag `compconf`) agrees: signature canon-equal
under round_signature924, legs rt-equal, gate debt equal. **The
member is banked at `phase924/results/p924_member_carried.json`**
(build form `p924-terminal-composition`) as the standing best by
carriage (E-924-7). The finalist assessment's input record is
banked at `phase924/results/p924_handoff.json`; the complete debt
map at `phase924/results/p924_debtmap.json`.

**On its face: the member is NOT defended and NOT FTL-legal** —
the dense step legs (0.9978070175438597 gate / 0.997638326585695
β1 FD) are below 1.0; the sole remaining on-lattice debt is the
band_left block (26 points, one radius's ramp interior, the last
of 903's blocks), and the extended form carries the doorway
sub-ramp residue and the pair-zone edge residue exactly as the
seed did. Gate-69 does not fire. The finalist assessment in 889's
form and the β>1 re-map in 901's form are owed on this terminal
member — the parent's separate charges, prepared here as the
handoff record, not run.

## Spend

68 audits / 5,648 screens / 456 refined against caps
100 / 15,000 / 2,000. Incidents: three driver-side defects found
and fixed before any deciding read they touched (a state-tuple
unpacking in the entry stage; two record-key forms — `inscope`
vs `inscope_total` and the A1 gmap/eig comparison targets —
corrected to the parents' banked forms; the S-grid helper
replicated from 923's run after its first call failed); one VM
service restart killed the entry process mid-battery — all reads
are banked incrementally and the relaunch resumed from the banks
with no deciding read repeated or lost. No deciding read was
affected by any incident: every parent's reproduction landed at
diff 0.0 on the corrected forms.

DESK: NO DATA CONTACT.
