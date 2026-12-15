# Phase 930 — THE SMALLER SHIFT'S CARRIAGE

**Verdict: S2 IT TRADES TOO** (registration
E-930-1..10; driver `phase930/work/p930_run.py`;
spend audits 32/80, screens 4,382/12,000, refined
1,059/1,200; every deciding read float64 exact).

DESK: NO DATA CONTACT

## The one-paragraph version

929's carriage traded because its δ = −0.020
shift dragged the offset radius
r_off = 12.5406185899 inside the widened left
sub-ramp, where it read 26/26 genuinely bad.
930 asked whether the smaller accepted shift
δ = −0.010 — which leaves r_off 0.0018814101
BELOW the shifted edge, outside the window and
outside the sub-ramp — escapes the trade. It
does not. The trade curve (Stage curve) shows
the badness at r_off is not a window-membership
effect at all: the exact instrument reads the
radius exactly clean on the seed (924's member,
min margins +2.114e-04 gate / +1.195e-04 β1) and
26/26 genuinely bad on EVERY write state —
δ = −0.010 included, where the radius never
enters the window. The write itself switches
the radius on, at full strength, at the
smallest shift tested. The carriage otherwise
repeats 929's pass exactly: floors924 hold in
full at zero spend, the composition is exactly
additive, the decided on-lattice debt is 0 at
both scopes (FD tables 1 gate / 4 β1, all at
the neighbour, exact-adjudicated clean), the
eigenvalue clause clears, step legs
0.9999156545209177 / 0.9996626180836707, F11
holds. The single failing leg is extended-form
guard (b): the band_left zone total reads
104/104 against the seed baselines 91/93 — the
identical +13/+11 trade 929 paid at δ = −0.020.
The candidate is not banked; 924's terminal
member remains the standing best.

## Stage 0 — entry (E-930-2; all checks pass)

(a) 924's terminal member reproduced through
build923 at diff 0.0 against its banked comp
records and member record (929's E-929-2(b)
check list in form): legs/objectives rt-equal,
signature canon-equal, floors924 equal and
holding at spent [], gate debt {26, doorway 0},
β1 debt equal, gate map and eigenvalue summary
equal.

(b) 929's ladder state at the smaller shift —
925's coverage state at (δ = −0.010, d = 0.015)
— reproduced: shelf floats equal 925's banked
summary's (12.5506185899, 12.5806185899,
0.40226115248638); fresh deciding + gate-map
reads reproduce 929's banked lad_m010_d150
records at diff 0.0 (legs rt-equal; step legs
0.9977226720647774 / 0.9974696356275303;
floors923 equal, holding, spent []; β1 debt
equal; gate map bad_total 27, fraction and
blocks equal). On the records: 929's entry
passed, its ladder accepts m010_d150 with no
failing legs, its verdict stands N2.

(c) The δ = −0.020 composed state (929's
state_cand929) is list-identical to 929's
banked candidate member — the anchor under
which Stage curve reuses 929's banked exact
reads at r_off.

(d) The level form at the smaller shift on the
924 base returns 0.40226115248638, and the
924-based write state at (δ = −0.010, d = 0.015)
is list-identical to the registered candidate
state (E-930-1).

## Stage curve — the trade curve (E-930-3)

Decided status of r_off = 12.5406185899 through
900's exact instrument (f64-exact on 26
directions, mp on flagged, mp governs), on
924-based states:

| δ | d | edge | r_off − edge | inside window | decided gate | decided β1 |
|---|---|---|---|---|---|---|
| 0 (seed) | — | 12.5525 | −0.0118814101 | no | **0** | **0** |
| −0.010 | 0.015 | 12.5425 | −0.0018814101 | no | **26** | **26** |
| −0.020 | 0.015 | 12.5325 | +0.0081185899 | yes | **26** | **26** |
| −0.020 | 0.0175 | 12.5325 | +0.0081185899 | yes | **26** | **26** |
| −0.0225 | 0.015 | 12.5300 | +0.0106185899 | yes | **26** | **26** |
| −0.0225 | 0.0175 | 12.5300 | +0.0106185899 | yes | **26** | **26** |

The δ = −0.020, d = 0.015 point is 929's banked
record, reused under the Stage 0(c) identity;
the rest are fresh reads banked here. The
curve is a step, not a slope: clean at δ = 0,
fully bad at every δ < 0 tested, including the
one point where the radius stays outside the
window. Two consequences. First, 929's
window-crossing anatomy is superseded: the
radius is not bad because the shift drags it
inside the sub-ramp — it is bad because the
write (shift + shelf, in this form) reaches
it; at δ = −0.010 the radius sits below the
shifted foot and below the shelf, and the
debt map's own anatomy files it as the
band_left zone's 'below_shelf' radius at 26.
Second, no smaller-|δ| rung on 929's accepted
ladder can escape the trade: the ladder's
smallest accepted shift is the worst case's
equal. (The seed point also records that the
seed's own status at r_off is exactly clean —
924's recount carries it at 13/15 FD-standing
there; the E-930-6 baseline stands at the
banked values under the fixed-baseline rule,
so the candidate's decided 26 counts +13/+11
against the baseline and +26/+26 against the
seed's exact status.)

## Stage carriage — the battery (E-930-4/5)

The composition on 924's member passes every
on-lattice leg, exactly as registered:

- floors924 hold in full, spent [] (all of
  F1–F10; β1 dense worst +8.211979711590172e-08,
  spend 0.0).
- FD block tables read exactly the prediction
  (parent A = 924's member, band_left replaced
  by parent B = the m010 rung): gate 1, β1 4,
  all of it the neighbour r = 12.6156185899;
  step legs 0.9999156545209177 /
  0.9996626180836707; additivity EXACT.
- The exact reads at the two named addresses
  clear both (genuine bad [] at R_BL and R_NB,
  both scopes): decided on-lattice debt
  {gate 0, β1 0}.
- The eigenvalue clause clears.

## Stage extend — the recount and guards (E-930-6)

Under the entry-1963 fixed baselines (THE SEED
= 924's terminal member; the doorway control
compared NaN-aware per 929's note — the control
passed in form this time, no fallback reads
needed):

- Zone totals, candidate vs seed baselines:
  doorway 74/78 (bar 74/78 — held), band_left
  **104/104 (bar 91/93 — FAILED)**, band_right
  103/104 (held), cf_17p4 103/104 (held).
  Out-of-block 74/78 = the seed's (holds).
- The band_left zone's decided composition is
  unchanged in form from 929's candidate: irr
  12.5509739290 26, irr 12.6009739290 26, mid
  12.5906185899 26, and mid 12.5406185899 26 —
  the last being the whole excess, decided from
  the curve stage's banked exact reads under
  the recount's own tags.
- Guards: (a) no displacement PASS, (b) zone
  totals FAIL (band_left only), (c) cluster
  untouched PASS, (d) no unexplained negatives
  PASS, (e) blocks held PASS.

## Stage f11 and confirm (E-930-7/8/9)

F11 holds on the candidate (threshold outcome
GONE, the address strictly interior to the
doorway shelf). The q-scan controls read
(q = 0.25: band_left block {0, 0}; q = 0.75:
{0, 2} — screen form, controls only).
Eligibility for banking: every leg true except
extended_leg_confirms — so the candidate is
NOT banked and no member record is written.
924's terminal member remains the standing
best, untouched.

## What stands, and what would reopen

- The band_left on-lattice block is closable
  at zero on-lattice cost by this write at
  every accepted shift — and the closure
  carries an irreducible-looking extended-form
  price of exactly +13/+11 decided points at
  one offset radius, independent of the
  shift's size across the whole accepted
  ladder. The price is a property of the
  write's form at that radius, not of the
  window geometry.
- Reopening (i), uncharged: a write at the
  band_left left edge whose transition does
  not reach r_off — 903's exit (i) (a different
  transition kind), now with a measured target:
  the write must leave the exact tensor at
  r = 12.5406185899 clean (the seed's status
  there, min margins +2.114e-04 / +1.195e-04,
  is the bar it has to preserve).
- Reopening (ii) is 929's (iii) in new dress —
  a zone-guard baseline ruling — and is NOT
  re-posed here: the candidate is worse than
  the seed at that radius in FD form too
  (26/26 FD spill vs the seed's 13/15), and
  worse against the seed's exact status by
  the full 26.
- The seed-side observation (the baseline's
  13/15 at r_off is FD spill; the seed is
  exactly clean there) is recorded for the
  parent's bookkeeping; the fixed-baseline
  rule was applied as registered and no count
  in this phase depends on changing it.

## Files

Registration `phase930/work/p930_registration.md`;
library `phase930/work/p930_lib.py`; driver
`phase930/work/p930_run.py`; verdict
`phase930/results/p930_verdict.json` (S2);
the trade curve `phase930/results/p930_curve.json`;
the candidate's full read set banked under
`phase930/results/p930_cand_*`, the recount
`p930_recount.json`, the guards
`p930_guards_cand.json`, the debt map
`p930_debtmap.json`. No member record (S2).
NO ledger append.
