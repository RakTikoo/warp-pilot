# Phase 1146 — NEAR-TRAPPING (a): THE TIER-1
# SKELETON BUILD AND SCREEN, STAGED
## Memo

VERDICT: **N3** — the stage-0 kill-test fails.
The Tier-1 skeleton's doorway host segment does
not build; the campaign closes at scoping depth
and the full Tier-1 floor (28 / 42,766 /
180,363) was NOT spent. No build ran, no screen
ran, no state is banked. Spend: 0 audits /
0 screens / 126 refined against caps
40 / 60,000 / 200,000 — all of it the entry
controls; no cap guard was softened at any
point (entry 2221's rule held throughout).

## Entry controls (all pass)

- EC-T1: 1117's skeleton records through the
  builder path in this phase's plumbing. EC-B1
  rebuild identity: max abs diff 0.0 at all four
  kill cells' read radii (value/d1/d2, all three
  carriers). EC-M2: all four kill cells
  reproduce p1113_baselines.json under 1117's
  comparison form.
- EC-SCR: (i) 943's C1 PASS / C2 FAIL re-derived
  consistently from p1119_stage1.json's
  judgement record against 1119's bars;
  (ii) EC-982: KT-1/KT-2 reproduce the banked
  baselines through build_982.
- EC-F: all 14 foreign spend files
  byte-identical at registration and at close.

## Stage 0 — the doorway host segment

The segment: a host in the builder form
(carriers (a, m, S) as CubicSplines on rg)
designed near-trapping FROM THE START at the
doorway address rc = 4.4906185899 — 1029's
reopening condition (a), not the closed Pi5
shelf class. Dose ladder u* = 0.90, then 0.85;
the deciding test is 1029's ladder and fences
(F-T, F-R, F-D) in this phase's stack. Kill
bar: one state at u* >= 0.85 passing all three.

STANDING READS (943's bare host, this phase's
stack): u_d = 3.35e-05; F-T trap_min 0.4520;
F-R worst -1.81e-10 (pass (a)); the span's
joints are dust (~1e-17) at 30 radii and deep
negative at a few (worst -826.10 at
r = 4.6856185899) — F-D is a non-degradation
fence, as 1029 posed it.

THE DOSE (closed form): a regular-centre,
constant-compactness core at u = u*, an
exterior shifted by D_inf (2.0207 at 0.90;
1.9084 at 0.85), the taper posed in the
u-profile (amendment A-1146-1 below). The a
carrier is initialised at the LOCAL REDUCED
SLOPE (below). The compensation is the
registered FD/LP ascent with lexicographic
true-read acceptance, plus the stated
coordinate-sweep fallback, over coarse-lattice
(0.25) carrier deltas; both rungs ended on the
registered plateau stop (count flat, min
margin improving < 1e-6 over 3 iterations) —
8 iterations at 0.90, 13 at 0.85.

DECIDING READS:

u* = 0.90 (u_d = 0.9112):
- F-T PASS (trap_min 0.0753 at r = 4.233).
- F-R FAIL (a): worst -5.988e-04 at
  r = 6.7406185899, 155 negative points of
  3,601; builder-route verification diff
  2.2e-17.
- F-D FAIL: 30 of 46 radii degraded; worst
  drop 3.406e-04 at r = 4.7509739290
  (joint -0.000341 vs base 2.0e-17).

u* = 0.85 (u_d = 0.8408):
- F-T PASS (trap_min 0.1500).
- F-R PASS (a): worst +5.235e-06 at
  r = 6.7406185899, ZERO negative points;
  verification diff 1.2e-17. Clause (b)
  (reported anatomy): the segment's worst is
  ABOVE the standing host's worst on the same
  grid (-1.81e-10) — non-degradation holds too.
- F-D FAIL: 30 of 46 radii degraded; worst
  drop 2.378e-04 at r = 4.3156185899
  (joint -0.000238 vs base 2.2e-18).

## Anatomy — what the kill-test decided

1. THE REST FENCE IS SOLVED BY THE FORM. 1029's
   shelf class failed F-R at every dose and
   every deepened host; the from-the-start
   design passes F-R outright at u* = 0.85
   (and F-T at both rungs), with the field
   strength reached (a1s(rc) = 0.588 at 0.85,
   1.142 at 0.90, vs the standing 3.7e-06).
   The binding fence moved: it is no longer
   the rest field.
2. THE KILL IS F-D, AT BOTH RUNGS, IN THE SAME
   SHAPE. Exactly 30 of 46 span radii degrade,
   by up to 2.4e-04 (0.85) / 3.4e-04 (0.90),
   against standing joints at dust level. The
   degradation is the near-trapping core's own
   beta = 1 field at the doorway span — broad
   and shallow, not a spike (the deep base
   radii, e.g. -826, are not degraded). The
   raw dose's worst excess is -1.95e-03 at
   both rungs; the compensation recovers it
   to -2.38e-04 (0.85) / -3.41e-04 (0.90) and
   plateaus: the coarse lattice's span degrees
   of freedom (three S knots over the span)
   cannot lift the whole span uniformly.
   1029's F-D failed by the shelf's jets at
   ~1e-05; here the core itself carries a
   ~1e-03 span deficit that polish halves
   twice and cannot close. The attaining leg
   at the worst radius was not isolated (the
   compensated states were not banked — the
   registration banks states on a pass only);
   the joint is the recorded carrier.
3. THE SLAVED LAPSE IS DEC-INFEASIBLE IN A
   NEAR-TRAPPING CORE ABOVE u = 0.8 (analytic,
   banked). In a constant-compactness core
   (m = u r/2, w = 1 - u) with a1 = b/r
   sustained, the rest conditions reduce to
   b >= 0, b <= u/w (rho - |pr|) and
   b^2 <= u/w (rho - |pt|, through
   X = a1^2 + a2 + a1/r = (b^2 + r b')/r^2).
   The slaved slope b = u/(2w) meets the pt
   bound iff u <= 0.8; at u = 0.9 it violates
   by the factor u/(4(1-u)) = 2.25 in X —
   matching the first dose's measured ratio
   exactly. The dose's a is therefore built at
   the local reduced slope
   b(r) = 0.85 sqrt(u(r)/(1-u(r))), core and
   taper, blending to the slaved slope only
   beyond the taper and anchored at the
   blend's end. Raw-dose effect at 0.90:
   violated rows 101 -> 40 (cell form),
   support rest worst -8.84e-03 -> -1.34e-04,
   joint worst -9.47e-02 -> -1.95e-03, core
   rest worst positive.
4. THE DOSE's REMAINING WART, stated: the
   taper's auto-widen criterion (taper
   m1 >= 0.02 at some W in {4.5, 6, 9}) was
   not met at any W — the exterior u_out
   profile inherits m1-negative stretches
   from 943's own m shelves — so the m1 >= 0
   projection fired in the far taper
   (shift <= 0.382 at 0.90), outside every
   fence's read grid; the fence-grid reads
   above are unaffected in form.

## Amendments (construction form only; fences,
## bars and acceptance unchanged throughout)

- A-1146-1: the taper is posed in the
  u-profile, replacing the registered
  value-blend + projection form. Reason (the
  taper probe): the value blend's m1 falls to
  0 mid-taper and the projection freezes m on
  a shelf out to r ~ 13 (rho = 0, pr < 0) —
  that shelf was the bulk of the support
  violations.
- A-1146-2: the internal evaluator reads at
  0.01 with cell-minimum rows (0.05 cells),
  and the delta lattice extends one point
  past the segment with the last two points
  pinned (taper to zero). Reason: the first
  0.90 attempt's deciding F-R read -1478.7 at
  the segment edge — a boundary 2-jet spike
  the internal form could not see — and the
  0.05 grid understated the deciding grid
  (entry 2127's law, inside this phase).

## Incidents

- I-1146-1: the first stage-0 run crashed
  (a non-finite joint read raised inside the
  internal evaluator) after its acceptance
  key's sign error had sent the solve uphill
  in violations (the key compared (n_viol,
  min) under >; fixed to (-n_viol, min)). No
  deciding reads had been taken; no spend
  charged. Superseded in full.
- I-1146-2: the LP's b_ub was passed negated
  (the step maximised the rows' decrease);
  found by the diagnostic probes before any
  deciding read. Also from the diagnostics:
  guard rows on the objective's own rows
  neutered the LP (removed; the lexicographic
  true-read acceptance is the guard), and the
  m trust box at 1117's 300 h starved the LP
  of m motion (set to the first run's
  accepted scale, 0.05). A leverage-ordered
  coordinate-sweep fallback (stated sizes)
  runs when no LP step accepts.
- I-1146-3: a service restart killed one
  stage-0 run at iteration ~1 and wiped the
  /tmp logs; no banked state or spend
  affected (stage 0 banks only at its end;
  the spend file verified at 126 refined,
  stage E's total). Later runs logged into
  phase1146/work/.
- I-1146-4: two LP input crashes (an empty
  boundary cell produced a +inf row; a
  non-finite joint produced a -inf
  gradient), fixed by the cell-range
  correction and finite penalty rows in the
  internal evaluator; the deciding reads
  keep their -inf semantics. No deciding
  read was affected.

## What this closes and what it leaves

The near-trapping (a) family — the changed-
base front's last priced item — is decided
at its kill-test: the skeleton's doorway
segment does not build, on F-D, in the same
fence form that closed 1029's shelf class,
but for the opposite carrier: there the
deepening's jets degraded the span; here the
core's own beta = 1 field does, and the rest
fence the shelf class could never pass is
passed outright. A successor form would
have to carry the span's beta = 1 joint in
the construction itself (span-joint rows at
construction strength over a finer span
lattice, or an S profile designed against
the span as 994-class solves design against
cells) — that is a new construction form,
not a continuation of this one, and it is
NOT charged here. With this verdict every
priced changed-base family stands decided:
943 separates-not-reaches; 969 neither;
SPH-MC neither at a host-inherited feature;
TOR-HD unbuildable in its knot family; the
Gate-68 rotating member certificate-clean
at its rung with its level undefined at the
screen's binding cell; near-trapping (a)
fails its doorway segment on F-D. The
separates-or-reaches pattern covers the
front.
