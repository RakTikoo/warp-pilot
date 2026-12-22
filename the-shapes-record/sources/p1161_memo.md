# Phase 1161 memo — THE ACCEPTANCE-CLEAN RE-POSE

**VERDICT: P2 FAIL (GRID strength).** Wider per-centre correction
writes, as registered, cannot hold centres and interiors together
— and the deeper finding is structural: 23 of the acceptance
offset states lie beyond every correction write's reach, so P1
(offsets 0/384) and P1p (legacy acceptance <= 22) were
unreachable in this construction at any ladder width before the
search began. Best state (w = 0.0025 transplant, Arm E perts at
width 0.0025): footprint **0/300** bad at GRID strength (worst
+1.0555846747063067e-07 at 1.045|24.2576185899), offsets
**209/384** bad (worst -260.54059434816605 at
1.005|24.2071185899), support interiors **62/72** bad at mp
(worst mp margin -727.11209383139), legacy interiors 14/24 bad,
legacy acceptance **223** vs Arm E's 220 — no fall. Flank watch
clean (f64 0/12, mp clean, +2.2366671446669317e-05). Guard radii
0 new bad (candidate 96/408 vs standing 312/408, all inherited).
QS guard deliberately not run (acceptance not clean). The flight
does not bank. Spend {16 audits / 30,724 screens / 2,522
refined} vs caps {60 / 120,000 / 8,000} — inside on every axis;
the unspent search budget stands unspent by Amendment A-1161-3's
decision, not by cap pressure. No guard softened. The candidate
morph is banked in `p1161_path.json` as candidate-not-adopted;
it must not be flown or quoted beyond GRID footprint strength.

## Entry controls and resume verification

EC reproduced Arm E's tables at diff 0.0 (footprint 0/300 worst
+1.0555846747063067e-07; offsets 204/384 worst
-103147.47178421766; interiors 16/24 worst mp -61189.81554322067).
The first coordinator was killed by an infrastructure rate-limit
throttle mid-search (I-1161-2); the resumed coordinator verified
the inherited state before spending: EC worst footprint state
reproduced at diff 0.0, banked sweep-0 seed score reproduced at
diff 0.0 (-13988.03421799954), prescribed-jet route agrees with
the morph route on n_bad at every shared radius
(`p1161_resume_verify.json`, charged {3 / 699 / 0} including the
partial-state read below).

## Per-width outcomes

Transplants (Arm E perts, width changed only; centre jets
identical by construction): footprint 0/300 at every width;
offsets w=0.0015: 221/384 (worst -956.71), w=0.002: 218/384
(worst -401.46), w=0.0025: 209/384 (worst -260.54), w=0.003:
216/384 (worst -1535.59). Width alone does not cure interiors;
it trades depth between addresses. At transplant the offset
radii around the four centres read 26/26 bad directions — the
interior disease is total, not marginal.

Search (w = 0.0025 only, per Amendments A-1161-1/2): two deep
blocks (390-candidate cap, 9 radii) improved scores
-22643 -> -19580 and -20446 -> -16768, still 6-7 of 9 radii bad;
six sweep-0 blocks at centre 24.2036185899 (195 cap, 7 radii)
ended at best scores -11123..-16645 with 4-6 of 7 objective
radii bad. The partially searched state read on resume
(`partial_sweep0_c1`): offsets 209 -> 204 (all five cured states
near centre 1) but footprint 0/300 -> 4/300 — centre
24.2036185899 itself bad at betas 1.035-1.045, worst -62.77.
The block objective reads beta = knot only; intermediate-beta
footprint states are invisible to the search and are traded
away. Search stopped by Amendment A-1161-3 (below); widths
0.003/0.002/0.0015 were never searched, and the reserve rule
would have refused them at cap >= 99 after the registered
w = 0.0025 sweeps in any case.

## The structural floor (deciding anatomy)

23 near-knot offset states are bad with min_mm and n_bad_f64
**bit-identical** across the EC record and all four transplants:
24.2161185899 (6 betas), 24.2411185899 (3), 24.251473929 (12,
min_mm ~ -53.97 at every beta), flank offsets 24.254309295 and
24.2553092949 (beta 1.045). Correction supports reach at most
24.2126185899 + 0.003 = 24.2156185899; the morph at those radii
(deleted standing path, no correction support) is invariant
across the whole construction family. At w = 0.0025 a further
7 states (24.2151185899, exactly at the support edge) are
invariant; at w = 0.003 that radius is reachable but the
transplant reads 12/12 bad there. Hence offsets floor at 23
(30 at w = 0.0025) before any interior is counted: P1 needs
0/384, P1p needs legacy <= 22. Both bars were unreachable as
charged. This is a registration-form defect (I-1161-3): the
acceptance set includes states the construction cannot reach,
undetected at registration and through two amendments. The
1159 priced completion this phase was charged from named
survivors "around the four left centres" — the far survivors
were already in Arm E's offset table (204 = 181 near + 23 far)
but were not separated by reachability.

Whether the far disease is deletion-caused (standing needle
writes zeroed at those addresses) or base/member disease is
not decided by any banked read: no standing-morph offset table
exists. That is the successor's stage-0 read.

## Search-form anatomy (reachable radii)

Even at reachable radii the registered search form is not
converging to clean: (i) per-block budget 195 candidates
against a 7-radius objective whose seed reads ~26/26 bad
directions at offset radii — Arm E's centre-only solves took
~1,500 evaluations/block; (ii) knot-beta-only objective trades
footprint for offsets (measured above); (iii) coordinate sweeps
never revisit a centre within a sweep while neighbours move,
and supports overlap neighbours at w >= 0.0015 (spacing 0.003).
Interior break depth at transplant scales down with width to
w = 0.0025 then up (worst offset -956.71 / -401.46 / -260.54 /
-1535.59): there is an interior-depth optimum near w = 0.0025
for Arm E perts, still three orders of magnitude from clean.

## Priced completion (successor, kill-test first)

1. **Stage 0 (decides the construction):** read the standing
   (undeleted) morph's offsets at the far radii
   {24.2151185899, 24.2161185899, 24.2411185899, 24.251473929,
   24.254309295, 24.2553092949} x 12 betas (72 screens) plus
   footprint guard states. If standing is clean there, the cure
   is restoration/repair of standing writes at far addresses,
   not new correction centres. If standing is bad there, the
   far addresses need their own correction centres
   {24.2156185899, 24.2406185899, 24.250973929, flank} added to
   the four left centres.
2. **Kill-test (one centre-knot, deep):** before any campaign,
   one centre (the worst reachable, or a far centre if stage 0
   demands it) at one knot, objective = centre + offsets +
   interiors + footprint-guard radii at knot AND adjacent
   footprint betas, budget ~1,500 candidates x ~21 states
   (~31.5k screens). Decides whether ANY pert holds centre,
   offsets and interiors together at w in [0.0015, 0.003], and
   measures evals-to-clean for honest campaign pricing. A
   Jacobian/LP form with the log-im objective (1159 Arms C/D
   lessons) should be priced against DE/Powell at the same
   kill-test.
3. **Campaign (only on kill-test pass):** all centres (4 or 8)
   x 6 knots, intermediate betas inside the objective,
   footprint guard states inside acceptance, interiors at mp,
   flank watch, guard radii, QS guard — priced from the
   kill-test's measured evals-to-clean, not extrapolated from
   Arm E. At DE/Powell rates measured here a full campaign is
   ~1M screens; it needs either the smarter solver or a fresh
   cap decision by the parent. No carry quoted beyond GRID
   strength until the TD certificate successor.

## Incidents

- I-1161-1: DE initial-population rescaling; seed row never
  evaluated exactly; five w=0.0015 blocks voided (4,455 screens
  stand). Amendment A-1161-1.
- I-1161-2: first coordinator killed by infrastructure
  rate-limit throttle mid-search; banked work intact; resumed
  coordinator verified at diff 0.0 before spending.
- I-1161-3: structural-floor registration defect (above);
  Amendment A-1161-3 stopped search and re-scoped to final
  evaluation on the best state.
- I-1161-4: killed block s0|24.2066185899|1.0 pre-charged
  1,365 screens, never banked; charge stands.
- Inherited p752 RuntimeWarning throughout; no deciding read
  affected (EC/resume diff-0.0 evidence).

Ledger not touched.
