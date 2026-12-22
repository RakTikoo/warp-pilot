# Phase 1208 memo — THE GLOBAL SCHEDULE RE-POSE (WILD) (pose line)

**VERDICT: K2 FAIL.** No schedule variant moves the
offset count materially, and schedule-invariance is
not established under the registered rule — because
the only variants that move the count at all do so
by destroying the cures. Underneath the K2, the map
returns a sharp structural fact, stated in full
below: **on every schedule that keeps the state
admissible, the offset count is exactly 40 — same
bad keys, same worst depth, same slice, same cures —
and the offset block is therefore a property of the
knot states themselves, not of the schedule that
interpolates them.** Ledger entry 2354 charged this
phase; the verdict enters through the parent from
this memo and the banked records.

## Entry controls — ALL PASS

- EC-PARITY: joint 46 (test 22 / neigh 24),
  centre_bad 0, core_bad 22, bad keys exact vs
  1177's banked record; footprint TD 0/300.
- EC-RECORD (the 1207 record state): joint 52
  (28/24), centre_bad 0, core_bad 20; cure depths
  diff 0.0 vs +602.9287075777888 / +100.34253474831665
  (jet); slice score diff 0.0 vs -143301.57295722567
  (inside A-1166-1); survivors exact; footprint TD
  0/300; offsets TD 40 bad, bad keys exact vs
  p1207_verify_offsets.json.
- Registration-reading note (on this record's face,
  not an incident): the EC record TD call was taken
  over the 63 union radii x BETAS13 (819 states,
  1 audit). It contains the registered EC read
  (needle + offset radii x FOOTPRINT_BETAS) as a
  subset, and it is the only call that can supply
  the V0 control row the registration's own bars
  presuppose (TD slice; TD cure depths at
  (1.0025, CORE_L) — 1.0025 is not a footprint beta
  and CORE_L is not a needle/offset radius). Every
  registered EC criterion was read and checked
  exactly as registered.
- V0 TD basis check: the frozen-TD cure depths of
  the seed read +602.9287075777885 /
  +100.34253474831335 — the jet-banked depths to
  ~3e-12 — with n_bad 0 at both cure states; TD
  slice bad = 52 and TD core bad = 20, identical to
  the jet reads. The TD and jet bases agree on every
  V0 statistic, so the registered cure floor (90% of
  banked: 542.63583682 / 90.30828127) applies to the
  TD reads with NO re-basing; contingency I-1208-1
  did not fire.

## The map (11 rows, all at TD strength)

One charged call per row (63 union radii x 13
betas = 819 states): footprint (needle x footprint
betas), offsets (offset radii x footprint betas),
TD slice / centre / core, TD cures. Every row's
footprint is 0/300 and TD centre_bad is 0.

| row | schedule | off | slice TD | core TD | cure @1.0025 | cure @1.02 | adm |
|---|---|---|---|---|---|---|---|
| V0 | standing (11 knots, quintic) | 40 | 52 | 20 | +602.93 (0 bad) | +100.34 (0 bad) | yes |
| V1 | PLACE-COARSE (6 knots) | 39 | 46 | 22 | -2201.79 (26 bad) | -2172.44 (26 bad) | NO |
| V2 | PLACE-MID (12 knots) | 42 | 66 | 22 | -836.58 (26 bad) | -1030.14 (26 bad) | NO |
| V3 | DENSE-HALF (21 knots) | 40 | 52 | 20 | +602.93 (0) | +100.34 (0) | yes |
| V4 | FORM-LINEAR | 40 | 52 | 20 | +602.93 (0) | +100.34 (0) | yes |
| V5 | FINE-FP (13 knots) | 40 | 52 | 20 | +602.93 (0) | +100.34 (0) | yes |
| V6 | FORM-CUBIC | 40 | 52 | 20 | +602.93 (0) | +100.34 (0) | yes |
| V7 | FORM-COSINE | 40 | 52 | 20 | +602.93 (0) | +100.34 (0) | yes |
| V8 | PLACE-MID x CUBIC | 42 | 66 | 22 | -836.58 (26) | -1030.14 (26) | NO |
| V9 | PLACE-COARSE x LINEAR | 39 | 46 | 22 | -2201.79 (26) | -2172.44 (26) | NO |
| V10 | DENSE-HALF x LINEAR | 40 | 52 | 20 | +602.93 (0) | +100.34 (0) | yes |

Stage-0 gate disposition (filed before stage 1, as
registered): NEITHER signal nor invariance on the
stage-0 family (V1/V2 inadmissible; no admissible
row <= 30) — stage 1 completed the map (V5..V10)
under the registered completion-branch rule, and
the verdict is taken on the completed map. The
deep solve did not run in any branch (no signal);
its 52,000-screen tranche was never charged.

## Anatomy

1. **Exact invariance on the admissible
   sub-family.** Every schedule whose knot set
   includes the 11 slice betas — density 11, 13 or
   21 knots; ramp quintic, linear, cubic or cosine —
   reads the IDENTICAL offset record: 40 bad, the
   same 40 bad keys (bit-identical set), the same
   worst finite depth -2875.4834020553644, slice TD
   52, core TD 20, footprint 0/300, cures exact.
   This includes the 7 interior-beta bad states:
   neither densifying the knots around them (V3,
   V5) nor changing the ramp that manufactures them
   (V4, V6, V7, V10) clears or adds a single one.
   The only quantity that wobbles across admissible
   rows is the non-finite tally among offset states
   (3–5 states with no finite min_mm, ramp-dependent
   at interior betas); no limb reads it, and it
   never touches the bad set. The premise of the
   wild route — that the offsets exist because the
   schedule interpolates — is REFUTED for the count:
   the interpolated states are bad because the knot
   states they interpolate between are bad at those
   radii, at every beta, under every interpolation.
2. **Placement is load-bearing for the cures, and
   buys nothing.** Moving the knots off the slice
   betas (V1/V9 coarse, V2/V8 midpoint) turns both
   cure betas into interior betas, and the blended
   states there collapse: cure depths +602.93 /
   +100.34 -> -2201.79 / -2172.44 (coarse) and
   -836.58 / -1030.14 (midpoint), bad in all 26
   directions at both cure states, core TD bad
   20 -> 22. In exchange the offset count moves by
   -1 (coarse: 4 cleared, 3 new) or +2 (midpoint:
   3 cleared, 5 new) — noise, in both directions,
   at addresses unrelated to the cure damage. The
   cure betas must remain knots; a schedule that
   spends them spends the state's deepest asset for
   a ±2 offset wobble.
3. **Form is not a lever either.** Under a fixed
   placement, the ramp changed no deciding read at
   all (V1 = V9 and V2 = V8 on count, keys, slice
   and cures — at both cure betas the local interval
   parameter is u = 0.5 under both placements, where
   quintic, cubic and linear all pass through 0.5;
   and no interior offset state flipped under any
   ramp at any placement). Combined with (1): of
   the schedule's three axes, density and form are
   exactly inert on the admissible family, and
   placement is inert-to-harmful.
4. **Why the verdict is K2 and not the K1p
   invariance limb.** The registered invariance
   rule requires EVERY row of the map admissible
   with its count in [36, 44]. The counts satisfy
   the band on all 11 rows (39–42), but the four
   placement rows are inadmissible, so invariance
   is not established under the rule as registered,
   and the bar is not amended after the numbers are
   seen. The structural fact in (1) is recorded at
   its exact scope — the admissible sub-family —
   and the route closes on it: **the global
   schedule re-pose is exhausted as a lever on the
   offset count.** Any future schedule freedom is
   constrained to knot sets that keep the slice
   betas (and in particular both cure betas) as
   knots.

## Verdict basis

- K1 NOT met: no row at offsets <= 12 (admissible
  rows all read exactly 40; placement rows 39/42
  and inadmissible).
- K1p signal limb NOT met: no admissible variant
  at offsets <= 30; the deep solve is therefore
  not run and not priced from a signal (there is
  none). The variant-evaluator form control was
  not run either — it gates the solve, and the
  solve never gated in; it remains an unrun,
  uncharged instrument check, not a finding.
- K1p invariance limb NOT met at its registered
  letter (see Anatomy 4).
- K2 MET: no variant moves the count materially
  and no invariance is established on the completed
  map.
- The best state is unchanged: the 1207 record
  state stands as the pose line's full-strength
  record (footprint TD 0/300, offsets 40,
  interiors 12 at parity's set, cures at 130% /
  175% of banked). Nothing in this phase is a
  successor candidate; parity remains the
  acceptance baseline. The pose acceptance gap is
  exactly what it was: offsets 40 + interiors 12 —
  now known to be schedule-invariant on every
  admissible schedule, i.e. a property of the knot
  states at the four left-flank radii.

## What remains (registered, not run)

- LOGICAL: the per-centre interior campaign for
  the 12 interior states (parity's set, core
  radii) — ~64.5k screens + ~2.7k refined per
  centre, 1183-priced, kill-test gated. Untouched
  by this phase, as on every state since the
  52-state.
- LOGICAL (carried from 1207's memo): a depth-first
  segment objective (offset depth primary, count
  secondary) against the knot states themselves —
  the only remaining registered attack on the
  offset block, now aimed correctly: the disease
  is in the knot states at 24.2041185899,
  24.2045185899, 24.2055185899, 24.2057185899, not
  in their interpolation. Priced at the segment
  class (~52k screens + verification).
- WILD: two-knot noded scoping (1198's registered
  re-pose: node set covering the centres' own
  radii) — scoping only, under the anti-loop rule.
- The offsets stand as a named gap with a measured
  invariance: any future construction that claims
  to move them must do so in the knot states, and
  its schedule must keep the cure betas as knots.

## Spend

{12 audits / 10,057 screens / 0 refined} vs caps
{40 / 120,000 / 6,000}; stage-0 {6 / 5,143 / 0} vs
sub-cap {6 / 25,000 / 1,200} — the stage-0 audit
axis sits exactly at its sub-cap, as registered
(EC 2 + four variant calls); no guard softened; no
pickle; no uncharged evaluations of any kind
(entry 2322 kept). Results footprint 3.1 MB.

## Incidents

I-1208-1 (expected noise only): the inherited p752
RuntimeWarning (invalid value in log) appeared on
the route, as on every phase of this lineage; no
deciding read affected, no lost pre-charges, no
registration deviation. The registration's
cure-floor re-basing contingency did NOT fire
(V0's TD cure depths clear the jet-banked floor;
see Entry controls), so I-1208-1 is used here for
the only anomaly the phase actually produced, the
inherited warning.
