# Phase 1094 — THE RELATIVE-UNITS CARRIER: memo

Registration: p1094_registration.md (no
amendments). Verdict: p1094_verdict.md — **Z2**.
Records: p1094_stage0.json (entry controls),
p1094_ladder.json (the five ladder reads +
screen), p1094_fullread.json (the deciding full
read), p1094_responses.json (consolidated).
Spend at close: **0 / 3,000 screens; 657 / 800
refined; 0 f64_points**. No ledger append by
this phase. No incidents (see the close).

## What was asked

1093 killed 1091's variation-scale story and
named the true obstruction: the far-side base's
STRESS scale s-bar is x1/606.47 of the joint
base's, so 1080's carrier train u* — sized in
absolute units on the joint host — is a
non-perturbative overwrite on the flattened
far-side host (response -1.4250e-07 at lam = 1,
quadratic at lam = 10, m leg undefined at the
attaining cells). The genus this phase
kill-tests follows directly: scale the train to
the host. state(H, lam) = carrier_spec(H, u*,
lam * rho_H), rho_H = s-bar(H)/s-bar(joint);
rho_F = 0.0016488814255649817 for the far-side
base. Deciding question: does any registered
lam give a POSITIVE level response at cells 1/8
with B in-band (<= 1.1e-08) and both floors
at-or-better than the materialities of 1084's
bank (MAT_D = -6.943061650020158e-09, MAT_P =
-4.637862470357366e-03; 10x the bank's own
deficits)?

## Stage 0 — entry controls (all passed, first attempt)

EC-A PASS (file round trips; carrier(joint, u*)
== the amplitude file exactly; carrier(0)
identities; rho_F arithmetic). EC-FARSIDE PASS
at diff 0.0 (1084's bank record + cells 1/8 on
both legs, reproduced in full). EC-RESP-J PASS —
the joint control: this phase's own code path
re-reads the joint lam = 1 response at cells 4/5
against 1080's banked design_lam1 record, inside
the 1e-3 comparison bars. EC-RESP-F PASS — the
far-side ABSOLUTE lam = 1 response at cells 1/8
reproduces 1093's L1 record inside the bars,
INCLUDING the m leg's undefinedness at both
cells (definedness exact). EC-F PASS (fifteen
foreign spend files unchanged; own advance
exactly 264 refined / 0 f64_points; screens 0).
The ground the ladder is calibrated against
reproduces.

## The ladder (relative units, far-side base, true route, cells 1/8)

Base attaining minimum sampled_D = 1.458250612
7388126e-12; base B_D = 6.957644156147545e-10.

| lam | lam_abs | sampled_D (min) | Delta | B_D (max) | m floor (worst cell) | D floor (worst cell) | screen |
|---|---|---|---|---|---|---|---|
| 0.1 | 1.649e-04 | 8.306e-13 | **-6.276e-13** | 8.335e-10 | -5.876e-04 ✓ | -8.326e-10 ✓ | FAIL (Delta) |
| 0.3 | 4.947e-04 | 1.923e-14 | **-1.439e-12** | 1.129e-09 | -2.432e-03 ✓ | -1.129e-09 ✓ | FAIL (Delta) |
| 1.0 | 1.649e-03 | 2.441e-16 | **-1.458e-12** | 2.311e-09 | -9.496e-03 ✗ | -2.311e-09 ✓ | FAIL (Delta, floor_m) |
| 3.0 | 4.947e-03 | 2.699e-13 | **-1.188e-12** | 7.252e-11 | -inf ✗ (B_m = +inf) | -7.225e-11 ✓ | FAIL (Delta, floor_m) |
| 10.0 | 1.649e-02 | -3.829e-11 | **-3.975e-11** | 1.329e-09 | undefined ✗ | -1.367e-09 ✓ | FAIL (Delta, defined) |

Per-cell values are in p1094_ladder.json; the
two attaining cells agree to ~1e-3 relative or
better at every rung, as the zone's symmetry
requires. Notes on the reads:

- **Delta < 0 at every rung.** The level
  response never goes positive at any relative
  size spanning two decades. At lam = 0.1 the
  shift is already -43% of the base level; over
  lam in [0.3, 1] it saturates at ~ -1.44e-12..
  -1.46e-12, i.e. the train drives the attaining
  minimum to ~0 (1.9e-14 at lam = 0.3, 2.4e-16
  at lam = 1); at lam = 3 it partially recovers
  (2.7e-13); at lam = 10 the minimum goes
  negative (-3.8e-11) and the m leg loses
  definedness at both attaining cells.
- **The scaling DID cure the D-leg B explosion
  and (below lam = 10) the definedness.** B_D is
  in-band at every rung (max 2.311e-09 at
  lam = 1, vs the absolute train's 3.131e-05) —
  the relative train is perturbative in the
  D-leg variation sense the absolute train was
  not. At lam = 3, B_D (7.25e-11) is even below
  the base's own 6.96e-10.
- **The m leg is where the floors break.** At
  lam = 1 the attaining cells' B_m is 0.009429
  (the bank's: 3.929e-04 — x24), floor_m =
  -9.496e-03 vs MAT_P -4.638e-03. At lam = 3 the
  m leg's sampled stays finite (-2.081e-04) but
  its certificate B reads +inf — the variation
  bound diverges at the attaining cells, so the
  m-leg floor is -inf there. (A datum of the
  deciding route, reported as read; it does not
  move the verdict — Delta already fails the
  rung.) At lam = 10 the m leg is undefined
  outright, as with the absolute train.

## The deciding full read (lam = 1.0, the genus's design point)

No lam passed the screen, so per the
registration the full-zone read was taken at
lam = 1.0: n_undefined_cell_legs = 0 (defined
zone-wide); **floor_D_finite =
-8.937108418600143e-09** (set at cells 4/5;
FAILS MAT_D -6.943061650020158e-09);
**floor_proper = -0.010587296807449766** (set
at cells 4/5; FAILS MAT_P -4.637862470357366
e-03 by x2.3; the bank's floor_proper is
-4.638e-04, so the graft degrades it x23).
B_m reads 0.0092..0.0105 at EVERY cell (the
train spans the zone radially, r in [2.635,
2.675]) and sampled_D collapses to ~1e-16..
1e-12 zone-wide. The graft at its design point
spends both floors it came to protect.

## The anatomy (why the genus fails, from the ladder)

The relative-units hypothesis was half right,
and the half it got right is measured: scaling
the train by s-bar makes it perturbative on
the flattened host in the variation sense —
B_D in-band at all five rungs, definedness held
through lam = 3. What scaling cannot fix is
the SIGN of the level response. u* was solved
against the JOINT base's comb valley at ITS
attaining cells, 4/5: its working jets (the
dm-j0 pair) are a mass-profile level shift tuned
to that host, at that address. The far-side
bank's attaining cells are 1/8 — a different
address, created when 1082/1084's programme
moved the binding cells. Transplanted there,
the train's first action at any relative size
is to erase the base's small positive minimum:
a downward level shift of order the base level
itself, present already at lam = 0.1 (relative
train x6,064 below the joint design in absolute
terms) and never reversing across two decades.
Combined with 1093's absolute-train reads, the
u* train's D-level response at cells 1/8 on
this host is negative at EVERY amplitude ever
read, in both unit systems (absolute lam_abs
from 1.6e-04 to 10). THE TRAIN IS
ADDRESS-SPECIFIC, AND THE FAR-SIDE BANK'S
BINDING ADDRESS IS NOT THE ADDRESS THE TRAIN
WAS BUILT FOR. There is no amplitude — relative
or absolute — at which the transplanted train
raises the far-side level; and at the sizes
where its variation is calmest it still taxes
the m leg past the materiality (lam = 1) or
past boundability (lam = 3). The two bases'
deficits remain non-complementary under
transplantation, in either unit system, for
this sharper reason.

## Successor (per the charge, Z2 branch)

The certificate-in-loop campaign on the JOINT
base (1087's successor (a)) stands as the gap
line's successor: ~15,000 screens + ~2,000
refined, D side closable on 1087's evidence, m
side a ~670x level problem not expected to
close. It is the parent's to charge. Nothing in
this phase reopens the far-side graft in
transplant form; a carrier SOLVED at cells 1/8
on the far-side host (not transplanted) is a
different construction, not a re-scaling or
re-unit-ing of this one, and is named here only
as a reopening direction, unpriced.

## Incidents

None. Every entry control passed on the first
attempt; no amendment was filed; no read was
skipped by reserve (projected 657 of 800
refined); no guard stopped a sweep; no read
was repeated or lost. The lam = 3 B_m = +inf
entry is a deciding-route datum, recorded in
the ladder record as read, not an execution
incident.

## Spend

| stage | screens | refined |
|---|---|---|
| stage 0 (EC-FARSIDE 183 + EC-RESP-J 39 + EC-RESP-F 42) | 0 | 264 |
| ladder (5 x 42) | 0 | 210 |
| deciding full read (lam = 1.0) | 0 | 183 |
| **total** | **0 / 3,000** | **657 / 800** |

Foreign spend files (1056/1061/1064/1065/1067/
1069/1073/1075/1077/1080/1082/1084/1087/1091/
1093) verified unchanged at stage 0 (EC-F);
this phase's charges land only in phase1094's
own spend file. No ledger append was made by
this phase. Nothing here changes 982's standing
or Gate-69's refusal.
