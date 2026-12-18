# PHASE 988 — THE CAUSALITY SCREEN — MEMO

Charged: ledger entry 2045 (Intake 52 — the eliminative-screen
rule). Object: 982's member (build form p982-hd-native-analytic;
943's member as host + 376 HD σ-writes + 3 S-redesigns), built
through the sound route `p987_lib.build_member()`. This is a
SCREEN at a stated scope, run in parallel with 984/985: a failure
would have eliminated the member as a drive candidate regardless
of the rung-1 fight; the pass below certifies nothing beyond the
screen's scope. NO ledger append (coordinator).

## VERDICT: X1 — SCREEN CLEAN at the stated scope

Scope: the member's carried domain r ∈ (0, 31.75] (builder grid
127,002 radii, r = 0 → 31.75), all angles, at the sampled states
β ∈ {1.0, 1.01, 1.0625, 1.25}, in the stationary comoving chart
of the build form, on the Einstein-frame metric. Not covered:
β > 1.25, time-dependent formation, multi-bubble configurations,
dynamical stability.

The metric (from `_tcov_mp987`): g₀₀ = −E (E = e^{2a}), g₀₁ =
−βS(r), g_ij = δ_ij + ψ n_i n_j with ψ = B − 1, B = 1/(1 − 2m/r);
Einstein frame gE = Φg, Φ = e^{2σ} > 0 finite, so the two frames
share one causal structure. Derived at registration and verified
numerically throughout: with u(r) = 2m(r)/r,

  g^tt = −1 / ( Φ (E + β²S² (1 − u cos²θ)) ),

so the whole screen turns on the master variable u(r).

## Entry controls (Stage 0 — all PASS)

- EC-988-a: sound-route radius read at the thin-SEC radius
  r = 2.5906185899, β = 1.0: n_bad = 0; SEC min =
  3.411783620131172e-14 — the banked value of entry 2039 at
  diff 0.0.
- EC-988-b: R_NUC (r = 24.2156185899), β = 1.0: exactly clean.
- EC-988-c: Φ range over the grid [0.9733984173224646,
  1.0261634034906297] = 982's banked F8 at diff 0.0, argmin/
  argmax radii matching.
- EC-988-d: this phase's metric assembly vs the sound route's
  own returned g: max abs diff ≤ 1.5e-16 (3 points). The dg
  transcription used by the geodesic fan vs the lineage's
  `analytic_derivs980`: ≤ 1.4e-24 at 8 points (5 exactly 0.0);
  corrected planar mp finite differences of dg: 2.2e-12 …
  4.7e-11 with clean h² scaling (see I-988-2 for why the first
  FD attempt read large).

## Task (a) — STABLE CAUSALITY: PASS at all four states

Dense scan (381,003 radii = grid + midpoints + irrational
offsets, analytic-form f64; extrema are profile reads, confirmed
through the mp route below):

- **u_max = 0.5479737825015497 at r = 20.251125**; 1 − u_max =
  0.4520262174984503. Zero radii with u ≥ 0.9, hence none ≥ 1.
- B ∈ [0.9999813262844217, 2.2122610620553846]; E ∈
  [0.28336231922540245, 285.3501236513145]; Φ ∈ [0.97335,
  1.02617] on the dense scan. All profile values and all jets
  finite on the domain.
- Interior: m ≡ 0, a = −0.6304382162087254 (const), S = 1 for
  r ≤ 0.5, so u → 0 at the centre.
- lapse² = Φ(E + β²S²(1 − u cos²θ)) attains its minimum
  0.290157 (β=1.0) … 0.291237 (β=1.25) at r ≈ 12.663, θ = 0 —
  g^tt ≤ −3.43 over the whole (r, θ, β) scan.
- Full mp inverse check (this phase's `metric_mp988`, jets
  through the sound route's carriers): 192 (β, r, θ) points,
  **all g^tt < 0**, range [−3.1219627786865316,
  −0.5417395325809689]; closed form vs mp max rel err
  2.856075025725411e-16.
- g₀₀ = −ΦE < 0 everywhere: ∂_t is an everywhere-timelike
  Killing field — no ergoregion. Spatial eigenvalues
  {Φ, Φ, ΦB} > 0 at spot checks.

t is therefore a global time function on the domain at each
sampled state: the states are stably causal, with the deciding
margin (1 − u ≥ 0.452) fat and β-independent in sign.

## Task (b) — HORIZON STRUCTURE: NO HORIZON; one observation

Deciding reads (analytic, dense grid):

- Null-cone x¹-extremes over 381,003 radii × 7 angles × 4 β:
  **zero front-tipping points (cmax ≤ 0), zero rear-tipping
  points (cmin ≥ 0) at every β.** cmax_min = 0.41728964068615815
  (β=1.0) → 0.41161947912900976 (β=1.25) at r = 15.84325, θ = 0;
  cmin_max = −0.1328513246999674 → −0.10862104944846668 at
  r = 2.61575, θ = 0.
- On-axis arrival integrals (coordinate time from the centre)
  are finite everywhere: front wall stack's outer edge
  (r = 24.2156185899) at t = 31.93 / 31.87 / 31.56 / 30.63;
  domain edge (31.75) at 45.42 / 45.35 / 45.05 / 44.11; rear
  edge at 127.85 / 128.62 / 132.64 / 147.16 (β = 1.0 / 1.01 /
  1.0625 / 1.25).
- Geodesic-fan corroboration (24 rays banked in
  `p988_fan_rays.jsonl`, interpolated jets + direct-carrier
  subset): on-axis exits match the analytic arrival times to
  < 1 (45.73 vs 45.42 at β=1.0; 44.19 vs 44.11 at β=1.25);
  rearward exits t = 126.3–144.3 vs analytic 127.9–147.2.

**The Everett–Roman control face is clean: the interior does
not lose causal contact with the front wall at any sampled
state.** Onset β for a horizon: none in the sampled set — in
this ansatz a horizon requires B → ∞ (u → 1) or E → 0 on the
domain, both excluded by β-independent margins (1 − u ≥ 0.452,
E ≥ 0.2834); the cone extremes move < 2% across β ∈ [1, 1.25].

OBSERVATION (named, not eliminative): tangential null rays
launched from the interior stall at r ≈ 12.63–12.65 and fall
back. Interpo
...[truncated 4657 chars]