# Phase 1225 — The two-knot noded kill-test (pose line, kill-test)

Charge: `p1225_registration.md`. Form (b) ONLY, as scoped by
Phase 1223 (`p1223_form_scoping.json`, entry 2388): the 97-var
noded block at BOTH cure knots jointly (ki = 1, β = 1.0025 and
ki = 5, β = 1.02), 194 variables, node set at the four core
radii, cures held at both knots. Seed throughout: the 1207
record state; seed two-knot signature 156 (78 per knot). Caps
{20 audits / 45,000 screens / 4,000 refined}; tranche-1 sub-cap
{6 / 16,000 / 1,200}. Laptop-pool plan: VM-serial (entry 2217
statement, on the registration).

## Verdict: K2 FAIL — the gate stops tranche 2

- **K1 (joint signature 0, cures held, verified): NOT MET.**
  Best held joint signature is the seed's own, 156.
- **K1p (joint signature ≤ 78, cures held, verified): NOT
  MET.** No held eval read below 156 at all.
- **Gate: CLOSED.** The registered gate figure (held joint
  signature ≤ 117 after tranche 1, a ≥ 25% fall) was not met —
  the best held read is 156, a 0% fall. Tranche 2 did not run;
  its 14,400 screens were not charged. No candidate was
  selected, so no transplant or verification ran.
- **K2: MET on its registered letter** ("no material fall
  under the guards, or the gate stops tranche 2" — both
  clauses hold).

**THE POSE ACCEPTANCE CAMPAIGN AT THIS ADDRESS IS NOW
DECIDED IN EVERY PRICED FORM** (the K2 consequence named on
the registration): the segment genus (1212's knot-state attack,
1215's per-centre interior kill-test), the single-knot noded
probe (1223, form (a)), and the joint two-knot noded form here
(form (b)). The cross-knot trade — the one mechanism form (a)
could not express (1198 memo item (e)) — was given its full
joint space and moved nothing.

## Entry controls — ALL PASS

- **EC-RECORD** (record state reproduced through this phase's
  lib): joint 52 = test 28 / neighbour 24, centre_bad 0,
  core_bad 20, score diff 0.0 (bar |diff| ≤ 1e-9 per A-1166-1),
  cure depths +602.9287075777888 / +100.34253474831665 diff
  0.0, survivors exact, footprint TD 0/300, offsets TD 40 keys
  exact, interiors mp 12/102 keys exact (test share 6,
  neighbour share 6), flank mp +2.2366671446669317e-05 exact.
- **EC-ANATOMY** (one row of 1215's stage-0 anatomy, mp,
  true-frame route): β = 1.0, r = 24.2057783482 — mp_n_bad 26,
  min_mm −5712.733555040658 diff 0.0, 26/26 Type-I, binding
  leg dec 26/26.
- **EC-SEEDSIG** (the seed two-knot signature through 1223's
  own probe machinery): joint seed signature **156**, per-knot
  pattern {24.2057783482: 0 (the cure), 24.2074588316: 26,
  24.2087783482: 26, 24.2104588316: 26} at BOTH knots, exact.
  Demand references exact: REF(ki=1) = 6975.468205526814,
  REF(ki=5) = 10586.842489350258 (the scoping record's
  values). **Cross-check:** the ki=1 half of the joint read
  reproduces phase1223's `probe_eval` seed read exactly
  (signature, cure mm +602.9287075777894, centre 0, extra 104,
  demand) — the joint machinery is 1223's machinery, not a
  re-encoding. **Parameterisation control:** n_bad exact and
  min_mm within the 1198 form-control tolerance at both knots
  on all 8 shared radii (0 mismatches). **Seed guard form
  control** (the I-1215-1 / I-1223-2 companion): the phase's
  own held-check, exercised on the seed read BEFORE the
  tranche-1 charge, reads the seed GUARD-HELD (both cures ok,
  centres clean, demands at the references). All three
  controls banked in `p1225_entry_controls.json` before the
  tranche record.

Machinery note: the group builder is phase1223's
`noded_groups_1223` imported verbatim; encode/decode are
phase1198's own helpers; the lib is p1223_lib verbatim except
phase paths and caps. No local re-encodings anywhere
(I-1223-2).

## Tranche 1 (`p1225_tranche.json`)

One joint DE tranche, 600 evals × 24 states = 14,400 screens,
194-var joint vector (the two 97-var blocks concatenated;
1223's probe loop form: population from 1198's `_population`
per knot paired index-wise, RNG 122501; DE mutation
0.7·(a−b) + 0.3·(c−base), binomial crossover 0.9). Per-attempt
records banked every 100 evals (entry 2206).

- **Best held = 156, attained by the seed itself (eval 1).**
  Best cure-held at any demand = 156. Best unguarded = 156.
  **Zero of 600 evals read a joint signature below 156 in any
  category** — held (16/600), cure-held at both knots with
  clean centres at any demand (31/600), or wholly unguarded.
  124/600 evals read exactly 156; the remainder read worse
  (up to 208).
- **Per-radius rigidity, now at both knots simultaneously:**
  at each uncured core radius (24.2074588316, 24.2087783482,
  24.2104588316), n_bad = 26 in EVERY eval at EACH knot
  (min = max = 26, held and unheld alike). At the cured radius
  24.2057783482 the count ranges 0–26 at each knot — the cure
  is losable, never improvable (it is already 0). The joint
  freedom bought nothing the single-knot probe did not
  already price: with both knots' node jets free at once, on
  the disease radii themselves, not one direction cleared at
  either knot.

Anatomy, plainly: 1223's probe showed the core signature
behaves as a constant of the single-knot noded form. This
phase extends the read to the joint form: the signature is a
constant of the two-knot form as well, at demand-read
strength. The cross-knot trade does not exist in this form —
there is no direction at either knot for the other knot's
freedom to buy. This remains consistent with 1215's mp
anatomy (all-26-direction, Type-I, DEC/SEC-bound at O(10³)
depth at these radii: no hairline fringe for a local jet to
flip), now confirmed at the last untested node placement.

## Spend

Total {2 audits / 15,358 screens / 2,704 refined} vs caps
{20 / 45,000 / 4,000}. Tranche-1 bucket {0 / 14,436 / 0} vs
sub-cap {6 / 16,000 / 1,200} (the EC-SEEDSIG seed reads,
36 screens, are the only other bucket charge; EC-RECORD and
EC-ANATOMY are charged outside the sub-cap under the
1215/1223 disposition stated on the registration record —
EC-RECORD's interiors mp read alone is 2,652 refined > the
sub-cap's 1,200 refined axis; the phase caps bind every
charge). Tranche 2 (14,400 screens), the transplant (374) and
the final evaluation (933 + 2,679) were NOT charged — the
gate closed first. All charges filed before the work they
cover; the cap guard read the cumulative file (this phase's
own `p1225_spend.jsonl`) on every charge path. No guard
softened; no pickle.

## Incidents

None. (The standing p752 RuntimeWarning appears in the run
log; it is the lineage's inherited warning, no deciding read
affected — cf. I-1222-2.)

## What remains

- The pose acceptance gap is unchanged: **offsets 40 +
  interiors 12**, footprint clean at TD strength, cures at
  record depth (130% / 175% of banked). The 1207 record state
  stands as the pose line's full-strength record; parity (46)
  remains the acceptance baseline. This phase banked no
  candidate.
- The pose acceptance campaign at this address is decided in
  every priced form (see the verdict section). Per the
  registration's K2 terms, what remains for the pose line is
  **the theorem line's pose-side analogue at the offset
  block** — the line's registered remainder, carried on
  1219/1222's memos and untouched by this phase — logical and
  wild both: it is the only priced idea at this address that
  does not re-pose a decided form.
- The per-centre interior campaign re-opens only on a future
  form change (1215's closure); this phase removes the noded
  genus — single-knot and joint — from the list of candidate
  form changes at the core radii, at demand-read strength.
  A form change that could re-open the address would have to
  act on the radii through something other than local jets
  placed on them; none is priced.
