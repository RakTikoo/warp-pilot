# Phase 1043 — THE JOINT SOURCING: MEMO

Charge: ledger entry 2112 (1042's N3), a
STAGE-0 KILL-TEST under the Intake-62
discipline, staged (stage B only on the gate's
pass). Registration: results/
p1043_registration.md (+ Amendment A1).
Machinery: 1042's window form copied with phase
paths (work/p1043_lib.py, p1043_engine.py,
p1043_windows.py — caps 35,000 / 50 / 5,000),
1028's closed forms + Hermite chain
(p1028_jac), 1041/1042's margin-first LP
(work/p1043_kill.py — never run, gate failed).

## Stage 0 — entry controls (3,241 screens)

(a) The sourced window verify through this
phase's engine at 1042's re-posed targets:
field-for-field (bad 18, eom_bad 15, scale_bad
FALSE, worst margin −327,571.5181075166 at
r = 4.698385094224999, max EOM ratio
1.0000000000000002, ratios {29: 0, 30: 0,
31: 1.0, 32: 1.0, 33: 1.0003656505538405,
34: 1.0, 35: 0}). (b) The Chebyshev anatomy on
1042's SAVED assembly (pure algebra): all
0.2837708191560284 (rho 0.5 and 1.0), sigma
0.2837708191560284, interval 0.28376202372346887,
knot/phi/psi 0.0 — digit-identical. (c) The
W-B floors: 0.0003247627038351908 and
6.904789296069733e-05, rel diff 0.0. (d) The
instrument check: 1028's closed_E at the
sourced state vs the saved assembly's e0 —
max ratio diff 2.8e-15, max raw E diff
2.6e-10. ALL PASS. The interval sigma
denominators at the start run 107–37,784
(Esc-dominated, not floor-dominated).

## Stage A — the joint sourcing

MOTION (as registered): per knot k in
{31, 32, 34}, moving coordinates
(z[5], z[6], z[7], z[8], z[9]); z[10] slaved
by the knot's E_sigma = 0 family solve; z[0:5]
frozen at 1042's sourced values — hence the
moved knots' E_phi/E_psi rows and every
interval phi/psi numerator are exactly
invariant, and the knot E_sigma rows are
identically zero. Search: pattern search
(coordinate + within-block pair moves) on the
six sigma coordinates against the EXACT
closed-form interval numerators with
denominators frozen at the round's reference
(0 counter cost; 79,481 model evals total
across both runs' deciding rounds). Scales
held by a per-knot corrector on TRUE
point_reads; deciding reads are TRUE window
sweeps (25 points, live A1-floored ratios) +
engine window_verify.

FIRST RUN (work/p1043_stageA.py) — WITHDRAWN
(I-1043-1/2, below). Its model round-1 floor
(0.00802158) is reproduced exactly by the
amended run and is the only number carried
over from it.

AMENDED RUN (work/p1043_stageA2.py;
Amendment A1): four rounds, reference = the
sourced start throughout (no round produced a
corrector-clean incumbent to advance the
reference). Per round: gradient probes at the
reference (identical all four rounds, as the
reference never moved), pattern search under
the linear scale filter tau (tightening x0.3
per corrector failure), multi-component
corrector, true sweep.

- R1 (tau_31 = 3.110e-3): model 0.00802158
  (3,484 evals). Corrector: 31 resid −0.02107
  FAIL; 32 −5.2e-10; 34 +5.5e-10. True (best-
  effort state): interval sigma 0.768248,
  extent 0.5178, knot-31 ratio 0.993224 (out
  of band).
- R2 (tau 9.33e-4): model 0.123811. 31 resid
  −0.03053 FAIL; 32/34 exact. True 0.911112,
  extent 0.3952, ratio31 0.990183.
- R3 (tau 2.80e-4): model 0.630665. 31 resid
  −0.01465 FAIL; 32/34 exact. True 0.992579,
  extent 0.2567, ratio31 0.995291.
- R4 (tau 8.40e-5): model 0.833758. 31 resid
  −0.00055 (outside the corrector's 1e-9
  tolerance, inside the verify band); 32/34
  exact. True 0.996849, extent 0.0775,
  ratio31 0.999824, scale_bad FALSE.

STAGE A3 (work/p1043_stageA3.py): standalone
reproduction of R4's configuration from the
sourced start — primary pattern search only.
Model objective 0.8337578079573787 (the
recorded R4 winner was the primary; no restart
ambiguity), corrector resids {31: −5.47e-4,
32: +5.4e-10, 34: +8.7e-11}, true sweep:
interval sigma 0.9968493745693189, extent
0.07749218414575552, scales in band, knot EOM
max 1.08e-5, worst margin −327,485.36,
bad 18. Banked: p1043_frontier_r4.npz.

THE CORNER (the phase's deciding anatomy):
knot 31's scale gradient over (z[5..9]) at the
sourced point: (−0.512075917887452,
−0.00025331936104322494, 0.0807817451938438,
−0.002248859543030335, −0.00033401872009027517).
Sourced z[5..9] at 31: (−0.6 [LO bound],
0.7840241870750094, 3.0 [HI bound],
−0.4 [LO bound], 0.04999999999999993). A scale
increase needs z[5] down (blocked), z[7] up
(blocked), z[8] down (blocked), or the two
interior directions at ~1/200 the strength:
max repayable ≈ +0.0010 (z[6] room 3.284 x
0.000253 + z[9] room 0.65 x 0.000334). The
motions spend 0.015–0.031. Knot 31's sourced
point is 1039's tier-2b scale maximiser over
its E_sigma = 0 family — the corner is the
maximiser's signature, not a search failure:
the pattern search's model floors show the
interval side of the trade improving exactly
as knot 31's sigma coordinates leave the
corner.

Interval phi/psi (recorded, invariant by
construction in their numerators): max
interval phi ratio 1.0000000000000002, psi
0.5003314118677373 at every true sweep — the
stage-B LP would have faced them as linearly
correctable rows (1042's sector floors 0.0);
they played no part in the gate's failure.

## Stage B — NOT RUN

The gate failed; per the staged charge the
margin LP spent 0. p1043_kill.py stands ready
(1042's machinery, paths adapted, TOTAL_HARD
35,000) if a future start ever passes this
gate. 1037's margin trade remains untested —
stated plainly: three deaths on the hard rows
(1041, 1042) are now joined by a fourth, on
the sourcing itself (1043), each on a distinct
anatomy, and the trade question is exactly as
open as it was, for want of a jointly-clean
start.

## Incidents

- **I-1043-1 (restart + lost sweep mirror):**
  a service restart killed stage A's first
  attempt after round 3's correctors, before
  its final mirror and record dump. The run
  was deterministic and its re-run reproduced
  it; the killed attempt's last sweep delta
  (~450 screens by the rounds 1–2 pattern)
  never reached the append-only file, which
  therefore understates the phase's true total
  by ~450 (on file 14,052; true ~14,500 —
  immaterial against every cap and guard).
  Duplicate spend of the re-run is on
  the file and disclosed here.
- **I-1043-2 (the withdrawn corrector):** the
  first run's registered single-component
  secant chose knot 31's component 5 — bound-
  blocked at the corner — and, worse, the
  corrector evaluated scales at the
  bound-CLIPPED component while the caller
  applied the UNCLIPPED displacement: rounds
  1–3 of that run carried knot 31's z[5] out
  of bounds (to −0.826 against a −0.6 bound).
  Its true sweeps are tainted in the interval
  denominators (the numerators are
  chi-invariant) and are WITHDRAWN as deciding
  reads; its ~0.500 interval floors are quoted
  nowhere in the verdict. The repair
  (Amendment A1, registered before the
  amended run): multi-component bounded
  min-norm Newton corrector over (z[5..9])
  (applied state always the evaluated state),
  a linear scale filter inside the search
  (probed true gradients, tau per round), next
  round's variables extracted from the
  corrected state. The amended run + the A3
  reproduction are the deciding record.
- **I-1043-3 (frontier bookkeeping rule):**
  the amended run's internal frontier required
  the corrector's 1e-9 tolerance; the
  registration's frontier definition is the
  verify BAND. Round 4's state (knot-31 resid
  −5.5e-4, ratio 0.99982) qualifies under the
  band and is entered in p1043_frontier.json
  as the non-start frontier point, with the
  discrepancy disclosed here and the state
  banked by A3. Rounds 1–3 are out of band at
  knot 31 under either rule and stand as the
  off-band trajectory.

## Spend

Stage 0: 3,241. Stage A first run (withdrawn,
both attempts' mirrors): 4,240. Stage A
amended: 5,000. Stage A3: 1,571. Stage B: 0.
Total on file 14,052 / 35,000 screens (true
~14,500 with I-1043-1's unmirrored sweep),
0 audits, 0 refined — inside the hard cap;
the stage-A guard (20,000) never approached
after the amended run; mirrors at sweep
granularity, the guard reading the cumulative
file before the sweep it guards, throughout.
(The stage records' internal spend fields —
12,481 at the amended run's dump, 13,602 at
A3's — are the cumulative file totals at
their dump times, before later mirrors
landed; the file's 14,052 is the phase
total.)

## Deliverables

p1043_registration.md (+ Amendment A1) ·
p1043_stage0.json · p1043_joint.json ·
p1043_frontier.json · p1043_frontier_r4.npz ·
p1043_frontier_r4.json ·
p1043_best_joint_attempt.npz ·
p1043_spend.jsonl · p1043_verdict.md · this
memo. Banks: the frontier point only (no
gate pass; no LP record — stage B unspent).
No ledger append made.
