# Phase 1106 memo — THE DECIDING READ

Charged at ledger entry 2179 as a
micro-completion (caps 50 screens + 250
refined); the priced remainder of phase 1102
(verdict P3, incident I-1102-1). Registration:
`p1106_registration.md`. Records:
`p1106_stage0.json` (the entry controls),
`p1106_read.json` (the deciding true read,
the clause vector, the per-cell-group
distances, the EC-F1106 after-check),
`p1106_spend.jsonl` (mirrors: stage0_controls,
deciding_read, close). Verdict: **P2 — THE
PLATEAU IS STRUCTURAL AT THIS FAMILY**
(`p1106_verdict.md`), rendered in 1102's
registered terms. Nothing here changes 982's
standing, Gate-69's refusal, or 1084's
standing bank; the joint bank, 1084's bank,
1087's states, 1099's records and 1102's
records all stand unedited (the fifteen
foreign spend files verified unchanged by md5
before and after).

## 1. What was asked

1102 decided everything about the joint
base's D-side plateau except the deciding
question itself. Its anatomy classified the
plateau ANAT-ART in the row mass (1099's FD
objective at its own endpoint was aimed at
the edge cells, ~27x the weight of each
binding cell), but its re-aimed pose — FD
scales re-based and weighted x4 at cells
{2,3,6,7}, LEVEL rows at the edges, family
unchanged — still moved at the plateau rate:
the best AMP-true state (gidx 6) reached
surrogate floor_D -3.3671865989806685e-06,
x1.028 over the plateau against the
registered x1.25 materiality bar MAT1102
(floor_D >= -2.7692812076428133e-06 at held
amplitude), and the merit incumbent bought
the named cells only by spending the unnamed
ones — the signature of a conserved quantity.
The deciding true read of the gidx-6 state
was interrupted mid-read by a service
restart (I-1102-1; 134 of 183 refined
charged, no record produced), and 1102's
reserve rule forbade re-starting it inside
its caps. This phase took that one read,
once, under a fresh charge.

## 2. Entry controls (p1106_stage0.json)

ALL PASS, first attempt, uncharged (record
level, as registered). EC-R1: 1102's stage-0
record stands — all_pass true; EC-BEST and
EC-INC each pass with n_compared 47 and
nonzero_diffs {} (1099's two deciding records
reproduced at diff 0.0); EC-A and EC-F pass;
the verdict bars re-derive exactly
(PLATEAU_FLOOR_D / 1.25 == MAT1102_BAR in
parsed floats). EC-R2: the gidx-6 dv agrees
exactly (all 72 components) across the
design state, the design log, and 1102's
reads record. EC-R3: the design log's gidx-6
entry is the registered comparison source —
surr_floor_D == -3.3671865989806685e-06
exactly, surr_AMP true, sampled_D_45 /
B_D_45 equal to 1102's recorded
surrogate_at_state, per-cell surrogate
sampled/B present at all 10 cells.
EC-F1106 BEFORE: fifteen foreign spend
files snapshotted by md5; this phase's own
cumulative file at exactly zero.

## 3. The deciding true read (p1106_read.json)

Taken once, through that_mp987, on the spec
reconstructed exactly as in p1102_reads.py.
The clause vector (1102's registered terms):

  DEFINED: FALSE — n_undefined_cell_legs = 2.
  AMP: TRUE — sampled_D at cells 4/5 =
    7.931381060121838e-08 /
    7.931381060127408e-08, both >= 1e-08.
  MAT1102: FALSE — floor_D_finite =
    -3.367598644694697e-06 against the bar
    -2.7692812076428133e-06.

P1 requires all three; the read fails two
independently. The verdict is P2.

THE D SIDE, ON THE TRUE ROUTE. floor_D =
-3.367598644694697e-06, set at cells 3/6
(-3.3675986446837317e-06 / -3.367598644694697
e-06); cells 4/5 read -3.32699242898552e-06
(sampled 7.931381060121838e-08, B_D
3.4063062395867382e-06). The move over the
plateau state's banked -3.4616015095535164
e-06 is x1.0279 — the plateau rate again
(1099's A2–P rate was x1.03 over 880
evaluations), reproduced under the re-aimed
rows on the deciding route. Per-cell-group
distances (worst D-leg floor; gap of the
worst cell to +1e-08): cells45 -3.326992428
98552e-06 (gap 3.3369924289855199e-06);
cells36 -3.3675986446946969e-06 (gap
3.3775986446946968e-06); cells27 -3.241415783
621514e-06 (gap 3.2514157836215139e-06);
cells18 -8.4568753344718945e-07 (gap
8.5568753344718946e-07); cells09 -1.529077320
7303308e-07 (gap 1.6290773207303308e-07). The
D legs are defined at all 10 cells.

THE DEFINED FAILURE. The 2 undefined cell
legs are the m legs at cells 4 and 5
(m-leg floor -inf at exactly those two
cells; the other eight cells' m floors are
finite, -0.2459 to -0.8068). floor_proper =
-inf is their consequence (floor_proper is
recorded, never a clause). This is the mp
route deciding what the f64 route could
only flag: 1102's memo (section 4) recorded
that along the start-train direction an
m-leg stencil point's gated margin is None
on the f64 route, making the surrogate
B_m = inf at the gidx-6 state itself; the
true read now establishes that the state's
m legs at the binding cells are undefined
on the deciding route too. The gidx-6 state
is therefore not a fully-defined candidate
at any floor value — a second, independent
reason it cannot carry a P1, and a fact
about the state that no surrogate read
could have settled (entries 2134/2145: at
hairline values, definedness belongs to the
mp route).

SURROGATE FIDELITY. The true floor_D
differs from the surrogate's by -4.120457140
284409e-10 — inside the lineage's tracking
band (<= 4.3e-10 at every deciding read
since 1087) and three orders below the
5.98e-07 gap between the achieved floor and
the MAT1102 bar. The completion scenario
1102's memo raised — a P1 landing would
itself have been a surrogate/true
divergence finding — did not occur: the
surrogate said x1.028, the true route says
x1.0279, and both say the plateau holds.

## 4. What the verdict rests on

P2 in 1102's registered form: not P1, and
the phase completed (controls passed; the
deciding read was taken). What sets the
~3.5e-06 B floor zone-wide is named by
1102's combined evidence, which this read
closes: the stage-A decomposition (B is
SAFETY*tay-binding at all 10 cells, carried
by the radial stencil terms — Lrr-dominant
at 4/5, Lr/Lrr split at 3/6 — with the BAND
cap not touching), the residual-mass table
(the artefact was real in the aim), and the
re-aimed pose's measured response, now
confirmed on the true route (re-aiming
moved the binding address and bought the
named cells by spending the unnamed ones;
the zone minimum's depth class did not
move). The plateau is the radial stencil
variation of the train's own profile,
conserved across addresses under
re-weighting: B at the binding cells is
priced by the same radial curvature that
carries the level, and the 72-jet family
moves it between cells but does not reduce
its zone minimum. The gap line's joint-base
D side is structural at ~-3.46e-06 in this
family (the plateau state's banked floor;
the re-aimed pose's true best is -3.367598
644694697e-06 at an m-undefined state). The
zone stands on its two records — 1084's
bank (floors without amplitude) and 1099's
best (amplitude with floor_D -3.461601509
5535164e-06, fully defined) — and the gap
line's next genus is a parent decision.

## 5. Spend and incidents

| stage | screens | refined |
|---|---|---|
| entry controls (record level) | 0 | 0 |
| the deciding true read | 0 | 183 |
| **total** | **0 / 50** | **183 / 250** |

EC-F1106 AFTER: pass — the fifteen foreign
spend files are unchanged, and this phase's
own file advanced by exactly the registered
charge (183 refined; 0 screens; 0
f64_points; 0 audits). The read was taken
once and completed; no interruption, no
guard stop, no amendment, no repeated or
lost read. Incidents: none in this phase.
(I-1102-1, the service restart that created
this remainder, is 1102's incident, recorded
there and in its close-out.)

No ledger append was made by this phase.
