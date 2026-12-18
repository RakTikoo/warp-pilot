# Phase 1060 — MEMO

**Charge (entry 2130):** run the one genus 1059's
strength left open — 1046's LP-guided joint motion
with true sweeps deciding, the scales as equalities
inside the step (1052), per-sector caps (1047),
relinearising at every accepted step — from 1058's
banked window, against 1059's measured bars: a
TRUE-read worst margin beating −316.21 is the
positive signal; ≥ 0 banks a full-bar window state;
stalling at the conjunctive wall closes the genus.
Cap 15,000 screens.

## Controls (2,561 screens) — PASS at diff 0.0
Banked-window verification through 1058's own paths
(1059's control script, verbatim numerics): interval
phi located 0.0 on all six intervals; interval sigma
located span max 1.759425968233037e-17 (canonical,
entry 2130); psi proved 0; scales at the posed
levels, scale_bad FALSE; sampled worst margin
−8544.959101912798; max float abs diff 0.0.
Frontier reproduction from 1059's persisted assembly
(pure algebra, CTR delta 0 over the solves):
registered LP t*(0.25) = −5503.98220612782; frontier
floor −2470.130460054933 at rho = 0.5 and 1.0;
knot-34 dual +10734.829772525549 per absolute unit;
ceilings −0.0 / −70.30891284486792 / −0.3498782183398056;
best relaxed grid point −316.20653348642827. All at
diff 0.0. Assembly hash: sha256 of the banked Z
equals the zhash in p1059_assembly.npz — iteration
1's assembly is 1059's, reused at zero spend.
(p1060_controls.json, p1060_algebra.json)

## The motion record (one decided trial)
Start: worst window margin −8544.959101912798
(r = 4.697444362855157). Iteration 1, assembly =
1059's persisted; knot-34 price at the start
assembly (rho = 0.25 LP duals): +10734.829772525549
per absolute unit = +4773.05592090318 per relative
unit — 1059's price, reproduced.

**Trial 0 (rho = 0.25) — LP proposes, the true
sweep disposes: REJECTED on the hard clauses.**
LP: t* = −5503.98220612782 (linearised margin gain
+3041.0), dx norm 2.887. TRUE READ: worst window
margin **−3862.284801393539** (r = 4.699373941117792;
the sweep47 path agrees digit-for-digit) — the true
margin gain is **+4682.7**, i.e. the joint step
OVER-DELIVERS on margins against its linearisation
by +1641.7 (the 1046 genus behaviour: a shape
change, not a content scaling). But every hard
clause fails, at full strength:
- located interval EOM: phi 0.04539725868688725,
  psi 0.03204603171830016, sigma 0.026231599895467105
  — 26–45× over the 1e-3 bar (located strength);
- max knot EOM 0.004582104974298613 (point) — 4.6×
  over bar;
- HELD SCALES COLLAPSED: true ratio−1 = {31:
  −0.9984938458078843, 32: −0.9936609295267064, 33:
  −0.9437985171226972, 34: −0.9949394042020931} —
  the scales sit at 0.15% / 0.63% / 5.6% / 0.51% of
  their posed levels. The LP's equalities are exact
  in the linearisation (scale_lin = the levels to
  all digits) and worthless truly at this radius:
  knot 34's TRUE equality residual is −0.4423825542
  (scale 0.00225 against level 0.4446326604190053);
- DUST SCALES EXPLODED: knot 30 at 0.06184727960629909
  (cap 2.4621969218459916e-06, ~25,000× over), knot
  35 at 0.0617219874374481 (cap 2.705736903201525e-06)
  — the LP's linearised dust rows are vacuous at
  near-vacuum knots (their gradients vanish), so
  the step pumps the dust jets freely and the true
  scales grow quadratically: 1041/1047/1052's
  degeneracy, at motion scale;
- sweep47: n_bad 23, eom_bad 21, scale_bad TRUE.
  Type-I holds at all 25 window points.

**Trial 1 (rho = 0.125) — LP solved, sweep aborted,
NOT decided.** LP t* = −7020.908079164247 (dual34
unchanged, same assembly). The candidate is
persisted (p1060_cand_it1_t1.npz); its deciding
sweep was aborted by the in-loop cap guard at
15,249 projected (see Incidents) and produced no
deciding read. Trials at rho = 0.0625 / 0.03125
never ran.

## Anatomy (what the one decided trial establishes)
The rho = 0.25 step in the 66-coordinate genus is
outside every linearisation's validity at once —
the step's per-coordinate moves reach ±1.25–1.5
(jet-box scale), against the ~0.06–0.22 dv_max at
which 1046's 12-coordinate genus and 1052's
equality steps (true residuals ≤ 8.2e-07) operated.
At this radius: the margin rows UNDERSTATE the true
gain (+3041 predicted, +4683 delivered) while the
scale equalities and dust rows OVERSTATE their
holds completely (exact in the LP, collapsed /
exploded truly). The rejection is therefore a
STEP-SIZE anatomy, not (yet) the conjunctive wall:
whether the genus works at radii where the
linearisation is valid (rho ≤ 0.125 and below, the
registered ladder) is exactly what the budget did
not reach. Knot 34's equality under motion, at the
strength measured: at the start assembly its price
is 1059's (+10,734.83 absolute / +4,773.06 relative);
under the single true motion read taken, its
equality does not survive as a true constraint at
all (residual −0.44238 at rho = 0.25) — the price
series has one entry, and whether the price falls,
holds, or rises at valid radii is UNMEASURED.

## Incidents
- **I-1060-1 (accounting):** a module smoke-test
  process consumed ~110 screens of import-time
  lineage reads (its one LP solve is pure algebra).
  Booked on the spend file as an estimate line so
  the cumulative file is complete.
- **I-1060-2 (the sweep price, and the cap
  overage):** the registration priced the deciding
  sweep at 2,800 from the banked state's component
  prices. The measured price at the rho = 0.25
  trial state is **8,088**. The driver is the
  golden-refinement rule: at the banked state only
  phi on interval 33 refines (every other node max
  ~1e-17); at a displaced state, node maxima ≥ 1e-4
  across sectors and intervals trigger refinement
  everywhere, at ~450 screens per refinement. The
  trial guard therefore passed trial 1's sweep on
  a wrong price, and the sweep was stopped only by
  the in-loop guard (the instrument's 25-evaluation
  checkpoint), which raised at a projection of
  15,249 — **249 screens over the 15,000 hard cap**,
  the reads between the last checkpoint and the
  raise. The overage and its mechanism are stated
  here, not buried: the guard granularity is the
  lineage instrument's own; the pricing failure is
  this phase's.

## Spend
**15,249 / 15,000** (over by 249 — I-1060-2).
Controls 2,561 (algebra imports 55; verification
2,506); smoke-test estimate 110 (I-1060-1);
trial-0 deciding sweep 8,088; trial-1 partial
sweep (aborted, undecided) 4,490. 0 audits,
0 refined. No ledger append.

## The remainder, priced
Persisted and resumable: both trial candidates,
the full motion record, 1059's assembly (iteration
1 needs no re-assembly). To finish iteration 1's
ladder (rho = 0.125 — LP already solved, t*
−7020.91 — 0.0625, 0.03125): three deciding sweeps.
Sweep prices are state-dependent, measured at
2,506 (banked state) and 8,088 (rho = 0.25 state);
smaller-rho states sit between — the ladder prices
at ~9,000–24,300. An acceptance then costs one
re-assembly (3,616, 1059's measured) plus the next
iteration's ladder at the same per-sweep range.
A resumed charge should either price the sweep at
its displaced-state cost (~8,100) or narrow the
refinement trigger, and should consider opening
the ladder at rho ≤ 0.125, where 1052's equality
steps stayed inside their linearisation.

## Files
`results/`: p1060_registration.md,
p1060_controls.json, p1060_algebra.json,
p1060_motion.json (the motion record),
p1060_cand_it1_t0.npz, p1060_cand_it1_t1.npz
(undecided), p1060_spend.jsonl, this memo,
p1060_verdict.md. `work/`: p1060_lib.py,
p1060_controls.py, p1060_algebra.py,
p1060_motion.py, p1060_motion.log.
