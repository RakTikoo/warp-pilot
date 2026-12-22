# Phase 1227 memo — THE OFFSET-MARGIN COORDINATE QUESTION (attribution scoping)

Charge: `p1227_registration.md` (1226's registered
logical remainder, entry 2392). Phase 1226 found the
TD margin at the record state's worst finite offset
address (β = 1.02, r = 24.2061185899, banked margin
−2875.4834020553644) exactly invariant under the
segment knot-state blocks along both probed
directions. This phase ran the attribution at the
same address, at TD strength, along the three
parametrisations the blocks do not contain: the
neighbour-centre write group (ARM N), the BREP
resident writes nearest the address (ARM B, two
named sub-groups), and the record state's own
writes outside the blocks (ARM T). Groups,
ladders, per-call charges and decision rules were
banked in `p1227_plan.json` BEFORE any EC-ADDR or
arm read ran.

## Verdict: K1 PASS — the coordinate is identified

ARM T moves the margin at the address by up to
220.96% of its banked depth, monotonically and
near-linearly, at three characterised non-control
points. The margin at this address lives in the
record state's **alphaR blend coordinate** — the
test-centre ↔ alt-right blend that the segment
knot-state blocks do not encode (the blocks carry
test/alt-left perts, lambdas and alphas per knot;
alphaR and the alt-right group are not in them).
ARMS N and B are exactly null: the margin is not a
function of the neighbour-centre group, nor of the
BREP resident writes tested, at this address.
Spend {4 audits / 936 screens / 2,678 refined} vs
caps {20 / 30,000 / 3,000}; stage 0 {0 / 13 / 0}
vs sub-cap {6 / 12,000 / 1,000} — inside every
axis; no guard softened; no pickle. Ledger not
touched.

## Entry controls — ALL PASS

- **EC-RECORD PASS** (the 1207 record state at
  1207's own verify strength, charged outside the
  stage-0 sub-cap under the 1226 disposition —
  EC-RECORD's interiors mp read alone is 2,652
  refined > the sub-cap's 1,000 refined axis; phase
  caps bind every charge): slice 52 (28/24),
  centre_bad 0, core_bad 20, score diff 0.0 (bar
  1e-9, A-1166-1), cure depths +602.9287075777888 /
  +100.34253474831665 at diff 0.0, survivors exact,
  footprint TD 0/300, offsets TD 40/132 with bad
  keys exact vs p1207_verify_offsets.json,
  interiors mp 12/102 with bad keys exact, flank mp
  +2.2366671446669317e-05 exact, zero unadjudicated
  hairline dirs. EC-RECORD spend {2 / 921 / 2,678}
  — identical to 1226's, as the same path requires.
- **EC-ADDR PASS**: route (i) (the standard
  groups_pj route — 1226's probe route) reads
  min_mm = **−2875.4834020553644, diff 0.0**;
  route (ii) (PoseJetsVarBase at the unmodified
  repaired base spec — the parameterised-base route
  ARM B runs on) reads **−2875.4834020553644,
  diff 0.0** vs route (i). The ARM B machinery is
  validated as the same path before it carries any
  varied read. EC-ADDR spend {2 audits / 2 screens
  / 0 refined}.

## The arms (all reads at β = 1.02, r = 24.2061185899, TD strength)

Every read returned a finite min_mm with
n_bad_dirs = 26 — no non-finite point arose on any
arm. Each ladder's control point is the banked
state itself (the EC-ADDR read), not re-read.

### ARM N — neighbour-centre write group: exactly invariant

Group: pair_group(NEIGH_C = 24.2096185899,
neigh_perts_by_knot, neigh_lambdas); pair writes at
24.2088685899 / 24.2103685899, width W_STAR (bump
support does not cover the address — distances
0.00275 / 0.00425 > 0.00168 — but the read, not the
geometry, is the evidence). Scale ladder on the
group's write jets, lambdas unchanged:

| factor | min_mm |
|---|---|
| 0.0 (removal) | −2875.4834020553644 |
| 0.5 | −2875.4834020553644 |
| 1.0 (control) | −2875.4834020553644 |
| 1.5 | −2875.4834020553644 |
| 2.0 | −2875.4834020553644 |

Max relative movement 0.0. 1226's first named
suspect is cleared at this address: the margin is
not a function of the neighbour-centre group.

### ARM B — BREP resident writes: exactly invariant, removal included

Sub-group B-near: the 1158 needle-window HD sets
nearest the address — spec writes at centres
24.2141185899 and 24.2156185899 (indices
380–383, 456–459; width 0.0002). Sub-group B-span:
the spanning write's group — the 4 profile writes
at centre 24.25480929495 (indices 520–523, width
0.0003907050499982745), named on the registration's
face. Variation: the writes' jets (j0, j1, j2)
scaled in the base spec, read through
PoseJetsVarBase (validated at EC-ADDR route (ii)):

| sub-group | factor | min_mm |
|---|---|---|
| B-near | 0.0 (removal) | −2875.4834020553644 |
| B-near | 0.5 | −2875.4834020553644 |
| B-near | 1.0 (control) | −2875.4834020553644 |
| B-near | 1.5 | −2875.4834020553644 |
| B-span | 0.0 (removal) | −2875.4834020553644 |
| B-span | 0.5 | −2875.4834020553644 |
| B-span | 1.0 (control) | −2875.4834020553644 |
| B-span | 1.5 | −2875.4834020553644 |

Max relative movement 0.0 on both sub-groups.
Deleting the resident writes nearest the address —
and deleting the spanning write — changes the
address's margin by exactly nothing. 1226's second
named suspect is cleared at this address: the
margin does not live in the BREP resident writes
(the smooth base profile and the flight-path morph
were not varied by any arm and are not decided
here; the K2 wording's scope in the registration
covered the tested parametrisations, and the
positive arm makes that scope question moot for
the verdict).

### ARM T — the alphaR blend coordinate: the margin lives here

Group: the record state's alt-right write group —
singles_group(ALT_RIGHT = [24.2076185899,
24.2086185899], alt_right_perts_by_knot,
alt_right_lambdas) — gated by alphaR ≡ 0 at every
knot in the banked state, hence absent from the
built candidate and untouched by the blocks. The
state's own blend law scales the test group by
(1 − alpha)(1 − alphaR) and the alt-right group by
alphaR, so the ladder coordinate is alphaR itself,
set uniformly at all 11 knots with the banked
alt-right perts/lambdas unchanged. (The
24.2076185899 sub-centre's writes cover the
address — distance 0.0015 < W_STAR; the
24.2086185899 sub-centre's do not.)

| alphaR | min_mm | signed Δ | relative |
|---|---|---|---|
| 0.0 (control) | −2875.4834020553644 | — | — |
| 0.25 | −4447.605045006585 | −1572.1216429512206 | 0.5467329916867143 |
| 0.5 | −6030.566358650758 | −3155.0829565953936 | 1.0972356697799661 |
| 1.0 | −9229.23026904035 | −6353.746866984986 | 2.2096273838490585 |

**Direction, characterised**: the response is
monotone deepening at all three non-control
points — switching the blend toward the alt-right
group drives the margin DOWN, steeply. Δ per unit
alphaR is 6288.49 / 6310.17 / 6353.75 — near-linear
(spread ≈ 1% about the mean slope), very slightly
superlinear. The first ladder point alone moves
the margin by 54.7% of the banked depth, five
times the K1 line; alphaR = 1 moves it by 221%.
The direction's count does not move: n_bad_dirs
stays 26/26 at every point — at this address the
coordinate carries the margin's DEPTH, not its
count.

**What the arm does and does not separate**: the
alphaR coordinate changes two things at once
under the state's blend law — the test group is
scaled by (1 − alphaR) and the alt-right group is
switched on at scale alphaR. The arm identifies
the COORDINATE (the blend), which is what the
registration asked; it does not yet apportion the
response between the test group's withdrawal and
the alt-right group's arrival. That separation is
step 1 of the priced route below.

**Consistency with 1226, stated plainly**: there
is no contradiction. 1226's two directions were
the knot-1 and knot-7 blocks; at β = 1.02 — itself
a slice knot — the segment form telescopes, so
intermediate knots' blocks cannot reach the
address's value at all, and 1226's own memo noted
the invariance was address-specific. The
coordinates that DO reach the address are its own
knot's block (knot 5, inside the block
parametrisation but never a probed direction) and
the coordinates outside the blocks — of which
alphaR is now measured to be a strong one. The
coordinate question 1226 left open is answered:
**the parametrisation the margin lives in at this
address is the alphaR blend coordinate** (with
the knot-5 block the other, already-parametrised,
resident of the address).

## Verdict basis

- K1 met: ARM T's finite ladder reaches relative
  movement 2.2096273838490585 ≥ 0.10, the
  direction is characterised at three non-control
  points (monotone deepening, near-linear), and
  the route that opens is priced below.
- The K1p and K2 clauses are superseded by K1.
  For the record: ARMS N and B each satisfy the
  K2 clause's per-arm letter (no movement ≥ 1% —
  exactly 0.0, removal included); the verdict
  turns on ARM T alone.
- This is an attribution result, not a candidate:
  the identified coordinate's banked direction
  makes the worst margin WORSE, not better. No
  successor candidate arises; BREP stands.

## The route that opens — priced (not charged; charging is the parent's)

Measured unit costs in this phase: one address TD
read = 1 screen (audits 1 per read under the
tranche convention when charged so); one full
132-state offset-grid read = 132 screens + 1
audit; one full record-state verification =
EC-RECORD's measured {2 audits / 921 screens /
2,678 refined}.

1. **Component separation at the address**
   (which side of the blend carries the response):
   two 3-point ladders — (a) test group scaled by
   (1 − alphaR) with NO alt-right group, (b)
   alt-right group at scale alphaR with the test
   group UNSCALED — ≈ 6 address reads ≈
   {≤6 audits / ~6 screens / 0 refined}.
2. **Offset-block alphaR scan**: the alphaR
   ladder {0.25, 0.5, 1.0} read on the full
   132-state offset grid, plus any selected state
   carried to a full verification ≈
   {3–5 audits / ~400–1,320 screens / ≤2,678
   refined}. This decides whether the coordinate
   moves the offset COUNT anywhere (at the worst
   address it moves only depth) and whether the
   four non-finite states at 24.2057185899 respond.
3. **The campaign the scan would feed**: a search
   in 1212's genus with alphaR (and the knot-5
   block as an explicit direction) added to the
   searched coordinates — priced from 1212's
   measured full-run spend {8 audits / 57,458
   screens / 2,704 refined}; a stage-0-bounded
   version at this lineage's sub-cap terms
   ≈ {6 / 25,000 / 1,500}.

## Incidents

- **I-1227-1** (identification typo, caught
  before any read): the first banking of
  p1227_plan.json identified the spanning group by
  the rounded centre literal 24.2548092950 and
  found zero write indices. The exact centre is
  24.25480929495 (G.FLANK); the identification was
  corrected and the plan re-banked (indices
  520–523) before any EC-ADDR or arm read ran. No
  charge or read rested on the first banking; the
  correction is also noted in the plan file.
- **I-1227-2**: inherited p752 RuntimeWarning
  (standing in this lineage; no deciding read
  affected).

## Accounting note (I-1226-1 rule)

Every charge in this phase flowed through
p1227_lib.charge, which re-reads the phase's
cumulative spend file (phase1227/results/
p1227_spend.jsonl) and refuses a cap/sub-cap
breach before the work runs. The per-call charge
table was stated in p1227_plan.json before the
reads it covers: EC-ADDR at 1 audit + 1 screen per
route-read; arm reads at 0 audits / 1 screen each
with the lib's audit flag off BY THAT TABLE (the
audit axis is carried by the entry controls: 4
audits total, all inside the phase cap). No
library call charged any axis outside that table;
the guard saw every axis on every call. Per-read
slice records were checkpointed (save_cb dumps +
p1227_arm_reads.jsonl) as each read completed,
before any ladder was adjudicated (entry 2206).

## What remains

- **The component separation and the offset-block
  alphaR scan** (priced above, steps 1–2): the
  immediate logical remainder. Until the scan
  runs, whether the alphaR coordinate can move
  the offset COUNT — the acceptance component —
  is open; at the worst address it moves depth
  only, and in the worsening direction.
- **The knot-5 block as a direction**: by the
  same telescoping anatomy, the address's own
  knot block is the other coordinate that reaches
  this address; it sits inside the block
  parametrisation but was never a probed
  direction (1226 probed knots 1 and 7). A
  one-ladder read prices at step-1 terms
  (~4 address reads). Named, not run — it was
  outside this phase's registered arms.
- **The pose line's standing**: the acceptance
  gap is unchanged (offsets 40 + interiors 12;
  the 1207 record state and parity standings
  untouched). The line's "terminal at this
  address" state (1226 §7) is revised in one
  respect: the coordinate question it left open
  is answered, and the answer reopens a priced
  route at the offset block. Whether to charge
  it is the parent's call.
- **Programme-wide**: the theorem line's own
  remainders and the continuum line's two
  registered triggers are untouched by this
  phase and stand as registered elsewhere.
- BREP stands; no successor candidate arises
  from this phase.

## Records

p1227_entry_controls.json (EC-RECORD + EC-ADDR
fields) · p1227_ec_record_partial.json
(checkpointed EC states) · p1227_plan.json (group
identification, ladders, per-call charge table,
decision rules — banked before EC-ADDR/arm reads;
I-1227-1 correction noted) ·
p1227_ec_addr_checkpoint.json ·
p1227_arm_checkpoint.json (per-read frozen slice
records, entry 2206) · p1227_arm_reads.jsonl
(per-read records as they completed) ·
p1227_arms.json (ladders + adjudication) ·
p1227_verdict.json · p1227_spend.jsonl.
