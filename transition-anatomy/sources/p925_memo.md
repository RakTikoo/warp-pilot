# PHASE 925 — THE BAND_LEFT EDGE SHIFT, SCOPING

## E1 — A GEOMETRY IS POSABLE

A window-edge geometry for band_left covers the target
radius at full floors. The posable geometry is

  pieces[1][0] = 12.5325  (delta = -0.020 from the
  banked edge 12.5525), shelf_bl =
  (12.5506185899, 12.5806185899, 0.40226115248638)

on 923's carried member — the target radius
r_bl = 12.5656185899 sitting 0.015 inside the shelf,
the left sub-ramp 0.0181185899 wide, the right
sub-ramp 0.0218814101 wide, the level at 923's
registered form (q = 0.5). Its confirming deciding
read **holds floors923 in full (spent [])**, and on
that state **the band_left block is decided 0 at
both scopes**: r_bl reads FD 0/26 at both scopes in
the full anatomy, and the only FD flags left in the
zone are at the neighbour radius (1 gate / 4 beta1),
which the exact instrument clears on this state —
decided 0 under entry 1963. Step legs **improve**
to 0.9977226720647774 / 0.9974696356275303 (from the
base's 0.9956140350877193 / 0.9954453441295547);
beta1 dense worst +8.211979711590172e-08 at the
reference (F9 spend 0); both refined legs exactly
1.0. The deciding campaign is priced below.

The scoping's second finding is the anatomy that
makes the first one possible, and it corrects the
frame of 923's Stage-2 refusal: **at every geometry
read, the exact instrument clears both named
addresses.** r_bl and the neighbour
r = 12.6156185899 are exactly clean (all 26
directions, both scopes, no genuine collapse) on
every coverage state — including the unshifted
control, where the FD form reads r_bl 22/26 (gate)
and 23/26 (beta1) bad. The coverage mechanism was
never the binding leg in decided form; what refused
923's ladder, and what this scoping had to move,
was the floors leg at the write's own left join.
Shifting the window edge down widens the sub-ramp
the shelf leaves behind (0.00125 at 923's best rung
-> 0.0181185899 here) until the refined leg at its
foot holds. The neighbour's FD picture degrades
under every shelf state read (1 gate / 4 beta1,
against the base's 0/2) — the same FD degradation
923 counted as decided 7 on its a2 rung under its
count-matching rule; exact-adjudicated here, its
decided status is 0 at every state. (The neighbour's
exact status on 923's a2 state itself was not
re-read; the claim covers this phase's states.)

DESK: NO DATA CONTACT. No ledger append
(coordinator rule). Registration:
work/p925_registration.md (E-925-1..8, amendment
A-925-1 filed in-phase, on the record).

## Entry control — PASS, diff 0.0

923's carried member re-derived through build923:
signature canon-equal, legs rt-equal, floors923
holds with spent [], beta1 debt equal
{bad_radii 3, bad_total 54, doorway 26, inscope 28},
the gate map bad_total 52 with frac and ext blocks
equal to 923's banked comp records — all checks
true (p925_entry_check.json). The neighbour's
baseline adjudication: FD 2 at beta1 (the artefact
pair), 0 at gate, and the exact instrument reads it
exactly clean on the base — the baseline decided
block is fixed at **26 gate / 26 beta1**, as
carried. The pipeline control in Stage 2 also
passes: this phase's exact reads on 923's banked
a2 state reproduce 923's banked bladj f64 record
direction-for-direction at both scopes, and r_bl
clears exact there, as 923 decided.

## The bases (E-925-3; shelf_bl = None)

| delta | form | status | beta1 worst | beta1 refined |
|-------|------|--------|-------------|---------------|
| 0.0 | deciding (entry) | holds, spent [] | +8.212e-08 | 1.0 |
| -0.005 | screen | clean scalars | +8.212e-08 | 1.0 |
| -0.010 | deciding | holds, spent [] | +8.212e-08 | 1.0 |
| -0.015 | screen | clean scalars | +8.212e-08 | 1.0 |
| -0.020 | deciding | holds, spent [] | +8.212e-08 | 1.0 |
| -0.030 | screen | **fails (FD form)** | **-0.8018503330722941** | **0.6015384615384616** |

At -0.005/-0.015 the screen scalars are identical
to the base's (step legs bit-identical; the band
FD block 26/28 unchanged); at -0.020 the beta1
step leg improves slightly (0.995529689608637).
The -0.030 failure anatomy: the shifted edge
(12.5225) leaves the lattice radius 12.5156185899
0.0069 below the window, and that below-edge
radius reads FD 25 gate / 24 beta1 on the base —
the stencil-straddle address class of a2's
attainer — collapsing the beta1 refined leg in FD
form. On the -0.030 SHELF state that same radius
was displacement-adjudicated exactly clean at
both scopes; its exact status on the -0.030 base
state itself is unread, and the base's refusal is
recorded as FD-form, at an artefact-class address.
The delta = +0.005 base is the ladder's one unread
point (E-925-3: the narrowing direction is decided
adversely by 923's ladder and this phase's
unshifted control).

## The coverage stage (E-925-4)

Decided-local block (the two named addresses
exact-decided; entry 1963) at every state read:

| state | delta | d | w (sub-ramp) | decided gate/beta1 | budget |
|-------|-------|---|--------------|--------------------|--------|
| t225_d150 | -0.0225 | 0.015 | 0.0206185899 | 0 / 0 | member |
| m020_d150 | -0.020 | 0.015 | 0.0181185899 | 0 / 0 | member |
| m030_d150 | -0.030 | 0.015 | 0.0281185899 | 0 / 0 | member |
| m010_d150 | -0.010 | 0.015 | 0.0081185899 | 0 / 0 | member |
| t225_d175 | -0.0225 | 0.0175 | 0.0181185899 | 0 / 0 | member |
| z000_d125 | 0.0 | 0.0125 | 0.0006185899 | 0 / 0 | member |

Every state's r_bl and neighbour are exactly clean
at both scopes; no genuine collapse at any
adjudicated address anywhere (the collapse
criterion was evaluated on every exact record).
The FD form tells the stencil's story, not the
decision: r_bl's FD count falls with the sub-ramp
width (22/23 at w = 0.0006185899; 0/0 at every
w >= 0.0081185899 state), and the neighbour's FD
count is 1/4 on every shelf state. The one
displacement flag (12.5156185899 on the -0.030
state, FD 25/24) adjudicated exactly clean — no
displacement in decided form at any state.

Budget membership is NOT posability: legs (ii)–
(iv) of E-925-6 hold at all six states, but leg
(i) (the base) fails at -0.030 and is bracketed
at -0.0225, and leg (v) (the confirming floors
read) was funded once, under A-925-1. The z000
control's class is refused on leg (v) by 923's
ladder evidence at the same edge (eight rungs,
every batteried state spending the beta1 refined
legs) — this phase ran no confirming read there.

## The confirmation (A-925-1, E-925-6)

Amendment A-925-1 (filed before the confirming
read): with the -0.030 base failure landed, the
-0.0225 base is bracketed by a failure, and the
audit cap funds one confirming read; the
confirmation therefore ran on m020_d150, the first
budget member whose base holds by deciding read.
Its confirming deciding read (p925_conf_m020_d150):

- floors923 HOLDS, spent []; floors905 holds.
- Step legs 0.9977226720647774 (gate) /
  0.9974696356275303 (beta1) — both improved over
  the base and over 915's F10 reference pair.
- Beta1 dense worst +8.211979711590172e-08 (the
  reference value; F9 spend 0.0); both dense
  refined legs exactly 1.0; SET exactly 1.0 at
  both spacings; gate counts 0/0.
- The decided block from the confirming
  anatomies: zone FD {gate 1, beta1 4}, all at
  the neighbour; r_bl FD 0 at both scopes; with
  the neighbour exact-clean on this state,
  **decided {gate 0, beta1 0}**. On this state
  the on-lattice debt is the doorway's 26 alone
  (beta1 FD bad_total 30 = doorway 26 + the
  neighbour's 4, exact-corrected 26) — the
  composition with the doorway-closed member is
  the campaign's, per E-925-7.

**Nominated: (delta -0.020, d 0.015)** — outright,
no adjudication class needed.

ALSO POSABLE (recorded, not nominated):
(delta -0.0225, d 0.015) and (delta -0.0225,
d 0.0175) — budget members at the exact 921
sub-ramp width (0.0206185899); their base is
bracketed by the -0.020 hold and the -0.030
FD-form failure, and their confirming reads are
the campaign's first items. (delta -0.010,
d 0.015) is a budget member whose base holds by
deciding read; its confirming read is the
campaign's second item if the nominated point's
verification ladder prefers the narrower shift.

## The functional form

The decided-local budget B(delta) at d = 0.015 is
**invariant** over the read range
delta in {-0.030, -0.0225, -0.020, -0.010}: the
exact instrument clears both addresses at every
width, so in decided form the coverage does not
vary with the edge at all. What varies is
everything around it: r_bl's FD count is monotone
falling in the sub-ramp width, and the BASE's
feasible set is a **bounded window** in delta —
holds by deciding read on [-0.020, 0], clean
screen scalars at -0.005/-0.015, refused (FD
form, artefact-class address) at -0.030. The
posable set is the intersection: a bounded
interval in delta whose deep edge is set by the
shifted window's own below-edge stencil address,
not by the coverage. Widening buys FD-legibility
and join gentleness; it does not buy decided
coverage, which the shelf already had — and past
delta = -0.030 the shift starts spending the
base it was meant to protect. In depth, the
budget at delta = -0.0225 contains both read
depths {0.015, 0.0175}; depths at other
geometries are interpolated, not read (E-925-4).

## The deciding campaign, priced (E-925-7)

CAPS {audits 120, screens 18000, refined 1200},
fence 96 h — 921's executed carriage form, scaled
to a single-write carriage composed on the
current terminal member. Its charge: (i) the
verification ladder around (-0.020, 0.015) in
890's form — the neighbouring delta/depth rungs
verified accepted/non-accepted, incl. the
-0.0225 base verification (its F8/F9 re-decided
at flagged addresses under the amended standard)
and the -0.010 confirming read; (ii) THE
CARRIAGE on the full battery (deciding read +
gate map + the eigenvalue clause + the extended
form under fixed baselines, incl. the band_left
zone read — the local scans' midpoint/irr flags
are this scoping's colour, not its count — and
F11 re-read on the composed member); (iii) the
composition verification against 924's terminal
member (the addresses are disjoint from the
doorway and the pairs; additivity measured, not
assumed — expected on its face: on-lattice debt
0 at both scopes on the composed member, the
cluster shell's extended-form residue standing
as the lineage's remaining classification debt);
(iv) the q (level) scan this scoping held fixed
at 0.5 — the level is a live variable on this
ramp (923), and the carriage should carry the
level that the verification ladder finds most
robust, with the q = 0.25 control read.

## Amendment and incidents

A-925-1: see the confirmation section and the
registration. No other amendment; no incident
touched a deciding read. Every read resumed from
banked records across the run's service
interruptions; none re-spent.

## Spend

39 / 40 audits, 2,573 / 8,000 screens, 761 / 800
refined evals — inside all caps (entry 6, bases
16, coverage 12 + exact adjudications, the
confirmation 5). No banked record of any other
phase was modified; no running phase was
disturbed.
