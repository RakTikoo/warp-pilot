# Phase 1058 — THE INTERVAL-EXACT PHI: memo

Charged at ledger entry 2128. Cap 20,000 screens; final spend
**19,961 / 20,000** (stage 0 controls 2,570; stage 0 algebra 3,459;
stage 0c refinement 8,089; stage A 2,920; stage B 2,923 — the
append-only file `p1058_spend.jsonl` is the record). 0 audits,
0 refined. No ledger append.

## Entry controls — ALL PASS
- **C1** (1057's located reads, same path — the copied 1055
  instrument on 1054's state): interval 33 phi located
  **1.0000001995952121** (diff 0.0), interval 32 phi located
  **1.0000000786782** (diff 0.0), interval sigma located span max
  **1.7594256266130132e-17** (diff 0.0); scale ratios at 1057's
  levels exactly **1.001001001001001** at knots 31–34 (point reads).
- **C2** (1048's sample-row system, p1048_phi.build_M, 25×21):
  rank **20**, nullity **1** at rel threshold 1e-8 (spectrum in
  `p1058_stage0_controls.json`); M @ (1054 phi jets) max
  8.53e-14 — the state lies on the null line; M @ v max 5.09e-11.
- **C3**: the copied Evaluator is bit-exact against read_at at five
  radii (max |diff| = 0.0).
- **C4**: psi_zero from state data (proved).

## Stage 0 — the algebra: the solution set is {0} (dimension 0)
Per interval, E_phi = c0·F + c1·F′ + c2·F″ with (F, F′, F″) the
quintic Hermite interpolant of the interval's 6 jets and c_j fixed
background functions, extracted by unit-pattern true evaluations
(F = 1; F = r − r0; F = (r − r0)²/2). The all-coefficients-zero
system (Chebyshev coefficients of N_i per interval + the 7 knot
rows) was assembled and read three independent ways:

1. **Assembled system** (`p1058_stage0_system_v2.json`): rank
   **21**, nullity **0**; sigma_max 5.103e5, sigma_min **1.116**
   (rel threshold 1e-8; the spectrum is on the record).
2. **Containment (representation-free)**: every row of 1048's M is
   a point evaluation of some N_i or a knot row, so
   null(identity) ⊆ null(M) = span{v} (C2); and the true
   evaluation **E_phi(r_cmp; v) = −343.30814146899405 ≠ 0** at
   r_cmp = 4.69064073774038 (with E_phi(r_cmp; x54) =
   0.7278778605782956, digit-for-digit 1057's value). Hence v is
   not interval-exact and null(identity) = {0}.
3. **True grid maxima** (99-point true reads per interval): for
   v's profile, |E_phi| ≤ 5.9e-11 on intervals 29, 30, 31, 34 —
   v IS interval-exact there — and **1103.18 (interval 32) /
   1943.65 (interval 33)** at knot 33's intervals. For x54:
   ≤ 1.6e-13 off 32/33; 2.339 / 4.121 on 32/33.

**Anatomy.** The obstruction localises exactly at knot 33, from
both sides, as the swing suggested. Its mechanism is visible in
the coefficient functions: c0 = M_PHI² + XI·Rcal is ≈ 0.25 on the
quiet intervals but its Chebyshev content reaches **283 (interval
32) / 597 (interval 33)** — Rcal has a large, narrow spike at the
load knot, narrower than a quarter-interval (the knot-33-adjacent
pieces still carry c0 tails 352.9 / 444.0 at orders > 24 after a
4-piece split; Amendment A1). The sample-row null line cancels
E_phi at the 25 window points by balancing this spike against the
Hermite swing between them; on the intervals the balance does not
hold. **The unique interval-exact phi profile in this Hermite
genus and knot set is the zero profile.** It is in-box (interior)
and its coupling is decided by stage A's re-solve.

Per-interval residual groups for v (refined system): L2 norms
1.88e-11 / 2.14e-11 / 1.60e-11 on intervals 29/30/31, **553.29
(interval 32), 1052.08 (interval 33)**, 3.59e-11 on interval 34 —
the same localisation.

## Stage A — construction: THE WINDOW BANKS
Construction: phi = the zero profile (the stage-0 solution);
sigma verbatim from 1054's state (constant branch); psi at its
proved zero; chi re-solved per knot (Gauss–Newton, min-norm from
1054's chi jets, true point reads) so the held scales sit at
1057's posed levels. Pre-solve scales with phi = 0 (chi
untouched): {31: 0.43495629593737345, 32: 0.4333267039714846,
33: 4.829348395847369, 34: 0.445077642110473} — within ~1e-7 of
the bracket-manifold content (the null-line phi's T_xi at the
posed t carried ~1e-7 of scale). Attained after the re-solve:
residuals **−1.29e-12 / −1.28e-12 / −4.18e-12 / −1.34e-12**
against L. Dust scales with phi = 0: ~5e-16 at 29/30/35 (caps
~2.4e-6) — in caps by nine orders.

Verification at deciding strength (`p1058_stageA.json`):
- interval phi, **located: 0.0 exactly on every interval** (true
  evaluations of an identically zero numerator);
- interval sigma, **located span max 1.7594256266130132e-17**
  (interval 29; all others ≤ 2.9e-18);
- psi **0, proved**; max knot EOM **1.73e-29** (point);
- scales at the posed levels (point, band ±2e-3, attained
  ~1e-12); scale_bad **FALSE**; dust in caps.
**Every gate clause passes. The state is BANKED**
(`p1058_window_banked.npz`) — the first all-clause window state
at located strength in the arc, at the honest (construction's
own) levels. Its sampled-layer margin record: worst hinge
margin −8544.959101912798, n_bad 10, eom_bad 0 (sampled
strength; the margin question is stage B's, not the bank gate's).

## Stage B — INCOMPLETE at the assembly (incident I-1058-1)
The margin LP (1041's form via 1054's staged machinery, adapted:
start = the banked state, targets = the posed levels, per-sector
EOM hard at bar, scale equalities hard) was started with 2,962
screens of headroom. The assembly's measured cost is ~3,616
screens (sweep + analytic rows + scale gradients 1,141; the FD
margin Jacobian 99 per point × 25). **The cap guard tripped
inside the FD loop at point 18/25** (projected 20,060 > 20,000).
The partial Jacobian existed only in process memory and is lost;
no partial LP was run (a partial-row LP is not the registered
form). **The margin trade is NOT DECIDED and NOT REFUTED.**
Priced remainder (`p1058_stageB.json`): one full assembly 3,616
+ LP/frontier (pure algebra) + one candidate true sweep ~500 ≈
**~4,200 screens** in a phase whose cap has room, starting from
the banked window directly.

## Incidents
- **I-1058-1** (stage B, above): under-budgeted assembly start;
  the guard did its job; the loss is the unbanked partial
  Jacobian. Successor phases should bank assembly rows
  incrementally.
- **Amendment A1** (stage 0): intervals 32/33 rebuilt as 4
  pieces × degree-32 Chebyshev after the whole-interval
  degree-64 representation failed to resolve the c0 spike
  (tails 149.5 / 166.7 at orders > 40). The stage-0 conclusion
  does not rest on the representation (routes 2 and 3 above are
  representation-free), and the refined assembled system agrees
  (rank 21, sigma_min 1.116).

## Verdict
**W1's bank half + W5 for stage B** — stated in full in
`p1058_verdict.md`: interval-exact phi exists (uniquely, the
zero profile); the window BANKS at located strength; the margin
trade is not decided (stage B incomplete at the assembly, cap
guard; remainder priced at ~4,200 screens). 1037's trade remains
posed — now, for the first time, with its premise (a banked
all-clause window at honest levels) actually in hand.
