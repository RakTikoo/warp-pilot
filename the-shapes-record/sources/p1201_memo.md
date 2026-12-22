# Phase 1201 memo — THE LEFT-FLANK OFFSET MICRO-SOLVES (pose line)

**VERDICT: K2 FAIL.** Neither radius's offsets fell materially.
A1 (24.2041185899) was solved and verified: TD bad count
12 → 11 — one state cleared (β=1.025), far short of the
registered material line (≤6). The kill gate therefore
stopped A2 (24.2045185899): its 8,160-screen tranche was
never charged or run. Ledger entry 2340 charged this phase;
the verdict enters through the parent from this memo and
the banked records.

## Entry controls — ALL PASS

- EC-PARITY: joint 46 (test 22 / neigh 24), centre_bad 0,
  core_bad 22, bad keys exact vs 1177's banked record;
  footprint TD 0/300.
- EC-52STATE: joint 52 (test 28 / neigh 24), centre_bad 0,
  core_bad 20; both cure depths exact (diff 0.0:
  +463.76228480621984 @β=1.0025, +57.467380974510604
  @β=1.02); bad keys exact vs 1190's record; score diff
  +2.91e-11 (inside A-1166-1). Footprint TD 3/300, keys
  exact vs 1200 (all at 24.2036185899). Offsets TD 44 bad
  of 132 unique states (144 charged incl. the duplicated
  radius), keys exact vs 1200.
- Stage-0 jet seed reads: A1 and A2 each bad at 11/11
  slice knots, 26 bad dirs at every knot.
- Stage-0 spend {3 audits / 1,514 screens / 0 refined}
  vs sub-cap {6 / 20,000 / 1,000}.

## A1 solve (tranche 8,160 charged; 231 evals × 35 = 8,085 used)

Block-DE over the 11 knots, 24 vars/knot (alt-left perts
at both ALT_LEFT centres + knot lambda + knot alpha),
guard = joint ≤56, centre_bad 0, both cures held.
178/231 evals guard-held.

- Search strength: the seed reads 11/11 knots bad at A1.
  The best guard-held state (eval 202) reads 10/11 — exactly
  ONE knot cleared: β=1.025, min_mm_ec −255.68 → +12.92.
  73 guard-held evals reached off_bad 10; NONE reached 9:
  no second knot ever cleared in any merged state.
- Depth moved without clearing at several knots (best
  guard-held min_mm_ec vs seed): knot 0 non-finite →
  −137.10; knot 3 −158.88 → −33.33; knot 9 −217.02 →
  −52.07; knot 2 −192.94 → −79.99. Knots 7, 8, 10 never
  moved at all (applied block = seed; depths pinned at
  −52.02 / −52.04 / −52.09 — a beta-flat plateau the
  alt-left block does not reach: at those knots the seed
  alpha is 0 and engaging the alt-left writes did not
  improve the address read).
- The cure knot β=1.02 (knot 5): address depth barely
  moved (−4170.97 → −4008.99, still bad) while the solve
  spent cure depth there (below).

## A1 verification (TD strength, on the best guard-held state)

- Slice: joint 52 (test 28 / neigh 24), centre_bad 0,
  core_bad 20 — the slice is exactly preserved.
- Cures held (n_bad = 0 at CORE_L at both cure betas),
  but the depths thinned: +463.76 → +419.28 (β=1.0025)
  and +57.47 → +5.09 (β=1.02). The β=1.02 cure is one
  thin margin from the line on this state; the state is
  a solve record, NOT a successor candidate.
- TD at A1: 12 → 11 bad. The one cleared state is
  β=1.025 — the same knot the search cleared; search
  strength and TD strength agree exactly on what this
  form bought. Worst finite TD depth −4170.97 → −4008.99
  (β=1.02); the β=1.0 state, non-finite on the seed,
  reads finite-bad on the best state.
- Flank mp: +2.2366671446669317e-05, unmoved (the search
  variables have no support reach to the flank, as
  registered; the read confirms it).

## Kill gate

A1 TD fall 12 → 11 is not material (registered line ≤6).
Gate FAILS → A2 not run, 8,160 screens unspent, no A2
seed read taken. All-in rate: 1 TD state cleared for
8,085 used search screens (10,061 total phase screens
incl. ECs and verification) — no campaign rate exists
to extrapolate; the remaining-band campaign is NOT
priced as viable from this form.

## Anatomy

The per-address micro-solve form (alt-left block, one
address, priced class) reaches exactly one knot at this
address. The offset disease at A1 is not one disease:
one knot (1.025) yields to the alt-left block; three
knots sit on a ≈−52 plateau insensitive to the block;
the deep knots (−137…−4777 after the solve) move in
depth but not in count within the priced budget. This
matches the line's recurring pattern — the address's
badness is carried by jets this block does not own
(test-pair/background at the alpha-0 knots), and the
block that does own them is the segment's own schedule.

## What remains (registered, not run)

- LOGICAL: segment-level re-pose (~52k screens, the
  1159-priced completion class) — the route 1200 priced
  for the footprint addresses; it owns the schedule the
  flank offsets answer to. The 59-address acceptance gap
  stands as priced in 1200: 3 footprint (segment class),
  44 offsets (of which this phase decided 24 at the two
  fully-bad radii: the micro-solve class does not carry
  them), 12 interiors (per-centre campaign class).
- LOGICAL: a test-pair-inclusive per-address form is a
  DIFFERENT construction from this phase's registered
  scope (test pair held at seed here) — unpriced; any
  re-pose must register it fresh, not as a re-run.
- WILD: global schedule re-pose (1180's item, still
  unrun) — change the segment schedule the offsets are
  read against. Two-knot noded scoping (1198's registered
  re-pose: node set covering the centres' own radii)
  remains scoping-only under the anti-loop rule.

## Spend

{4 audits / 10,061 screens / 26 refined} vs caps
{40 / 80,000 / 6,000}. A2's tranche (8,160) and the A2
seed read were never charged. No guard softened; no
pickle; no uncharged evaluations of any kind (entry
2322 kept — every read ran inside a charge filed
before it).

## Incidents

I-1201-1: inherited p752 RuntimeWarning (invalid value
in log) only; no deciding read affected, no lost
pre-charges, no registration deviation.
