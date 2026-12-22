# Phase 1240 — memo

**Line:** theorem line, methods campaign — the exact-D
re-separation, charged on 1238's K1p (entry 2416).
**Verdict: K1 PASS.**

1238 replaced the D side of the theorem line's joint
polynomial condition by an exact characterisation: on
each slice's block, D3n ≥ F holds if and only if
disc(B) − F·B_ij⁴ ≥ 0 for all nine block entries. The
old system carried a single *necessary* D polynomial
whose sandwich gap left states undecided — visibly the
(0,0) hairline states at L14, L17 and L18, which failed
truly on D while violating no polynomial condition.
1240 re-assembled the affected slices in the exact
system, re-ran the separation, and tested whether the
exact D conditions strengthen the carve.

## Entry controls — all pass

- **EC-EXACT:** the exact conjunction re-evaluated on
  1217's 9 structural blocks plus the 10 named hairline
  states (19 evaluations): **0 disagreements**.
- **EC-JOINT:** the old-D joint condition re-verified
  on 1222's 44 banked states: 10 pass / 34 fail, P_sec
  violated at 34/34 — the baseline reproduces.
- **EC-CARVE:** L15 box 5 at β = 1.0 reproduced
  EXCLUDED at Gram 28 under the old system (native
  route; verified, eig −2.87e-09, rel residual
  5.71e-10), centre read-back at **diff 0.0**.
- **EC-STACK:** cvxpy 1.10.0 / SCS / Clarabel present;
  SDPB absent, as banked.

Charge table and sub-cap accounting were stated on the
entry-control record before running (I-1226-1 /
I-1229-4 forms): fresh true reads at 1 refined each;
assembly, battery re-evaluation and solver work are
banked-record analysis / CPU, uncharged, solver
seconds recorded per attempt.

## Stage 1 — the re-separation

Seven slices re-assembled (margin side unchanged from
the owning phases' banked polynomials; D side = the 9
exact conjuncts), each verified against its banked
pool: **0 exact-D disagreements against banked true
reads, 0 label mismatches, joint nonvacuous
everywhere, basis-order gate worst 8.64e-11 against
the 1e-6 bar (I-1228-1). The halt rule did not fire.**

| slice | old class | exact class | pool |
|---|---|---|---|
| L14 β=1.0 | does-not-separate | **separates-completely** | 10 P / 1 F |
| L14 β=0.1363 | does-not-separate | **separates-completely** | 10 P / 1 F |
| L17 β=1.0 | separates-weakly (1222 letter) | **separates-completely** | 7 P / 4 F |
| L17 β=0.1363 | separates-weakly (1222 letter) | **separates-completely** | 7 P / 4 F |
| L18 β=1.0 | pool-one-sided-all-fail | pool-one-sided-all-fail | 0 P / 11 F |
| L18 β=0.1363 | pool-one-sided-all-fail | pool-one-sided-all-fail | 0 P / 11 F |
| L13 β=1.0 (control) | separates-completely | separates-completely | 6 P / 5 F |

L18's class name is unchanged, but its content is not:
under the old system only 10 of its 11 fails violated
a condition; now **11/11 violate** — the missing one
was the (0,0) state, caught below. The L13 control
reproduces its banked class exactly, as registered.

**The (0,0) dispositions.** At every slice the (0,0)
state fails truly on D (D3n < F) with all margins
positive, and the exact system now catches it on the
max-entry conjunct (B00) everywhere: conj_min
−6.38e-24 / −6.39e-24 at L14 (D3n 1.3486e-9 /
1.3703e-9), −5.91e-24 / −5.90e-24 at L17 (6.6497e-10 /
6.4951e-10), −1.84e-23 / −1.85e-23 at L18 (2.9330e-9 /
2.9808e-9), −1.00e-24 at the L13 control (1.2236e-10).
Under the old system these states violated no
condition at L14/L17/L18 (P_D = +9.14e-25 / +3.11e-25 /
+7.55e-24, inside the sandwich gap); at L13 the old
P_D already caught it (−1.61e-27), matching 1238's EC
finding. **No (0,0) state remains sandwich-undecided
anywhere on the map.** The (0,0) D-sandwich hairline
is closed as a polynomial-system matter; as true reads
the states fail on D, unchanged.

The margin side keeps its frame/spectrum scope note,
re-measured per slice and carried on each slice
record; 1240 does not touch that gap. L18's
certificate-side states carry healthy exact-D values
on the record (conj_min 217.28 at β = 1.0) — the
cert-side weight question's trigger is unchanged: no
banked CERT pass exists at the valley address.

## Stage 2 — the carve-strengthening test

Boxes named on the record before the runs: **(a) L16
box 16** at both betas (banked Gram-45 exclusions,
τ_D-free certificates); **(b) L17 box 13** at β = 1.0
(banked Gram-28 exclusion with material τ_D =
2.146081704900761, from 1236's census). A machinery
control ran first: the exact system at L15 box 5,
β = 1.0 excluded at Gram 28 on a verified SCS
certificate (5.9 s; eig −5.24e-08, rel residual
1.58e-11) — the generalised 9-τ builder's route check.

**(a) L16 box 16 — no strengthening.** At both betas
Gram 28 failed on all three attempts (SCS
infeasible-inaccurate ×2; Clarabel
InsufficientProgress, rel residuals 0.360 / 0.0180),
and Gram 45 SCS verified, exactly as under the old
system (β = 1.0: 43.1 s, eig −2.4654e-07, rel residual
6.18e-10; β = 0.1363: 36.0 s, eig −2.4559e-07, rel
residual 6.45e-10; old: eig −2.4659e-07 / −2.4608e-07,
rel residuals 3.24e-10 / 3.65e-10). Centre read-backs
reproduce the banked 1224 reads at diff 0.0; the true
centre state fails on the SEC margin (−0.564). The τ
comparison explains the result: the old certificates
were τ_D-free (−9.27e-12 / −7.95e-11) and the new ones
are exactly as D-free — **all nine exact-D taus are
dust (≈ −9.42e-11 at β = 1.0, ≈ +7.08e-11 at
β = 0.1363)**. The exclusion is margin-carried; making
D exact cannot lower its degree, and it does not.

**(b) L17 box 13 — same degree, exact content.** The
first attempt (SCS, "solved") produced a certificate
that **failed independent verification** (Gram min
eigenvalue −1.52e-04, below the −1e-5 tolerance) and
was **rejected under the certificate rule**; Clarabel
then produced the verified certificate: EXCLUDED at
Gram 28 (2.5 s; eig −7.54e-10, rel residual 1.07e-9;
old: Clarabel Gram 28, eig −5.28e-10, rel residual
1.28e-9). No degree strengthening. The τ structure is
the finding: the material D weight the old certificate
placed on the single necessary condition (τ_D =
2.146081704900761) now sits on the nine exact
conditions, **spread essentially uniformly — τ ≈
2.0060638 on every conjunct** (per-conjunct
normalisation; the old τ_D was normalised by P_D's
own max coefficient, so the comparison is structural,
not unit-identical). The box's exclusion now rests on
the true D condition at the same degree. Centre
read-back: true state fails (SEC −0.6157, D3n
0.0989).

**Strengthening verdict, measured at both boxes:**
replacing the necessary D condition by the exact one
does not lower the Gram degree of any tested
exclusion. What the exact system buys is separation
completeness (stage 1) and certificate content
(stage 2b), not carve degree. A structural observation
across every verified exact-D certificate in this
phase (control included): the nine taus come out
essentially equal — the certificates use the
conjuncts symmetrically.

## Bars

- **K1 PASS** requires stage 1 complete on all four
  slices with classes restated exactly and no banked
  outcome changed, AND stage 2 deciding the
  strengthening question either way with τ structures
  compared. Both limbs are met on the record above.
- K1p and K2 are not the outcome; the halt rule never
  fired and the exact system verified on every pool.

## Spend and incidents

Spend **{0 audits / 0 screens / 4 refined}** against
caps {20 / 60,000 / 8,000}; stage-1 sub-cap usage
{0 / 0 / 1} against {6 / 20,000 / 2,000}. The four
refined charges are the EC-CARVE read-back and the
three stage-2 centre read-backs, each stated before
running.

- **I-1240-1** (setup, record-keeping): the first EC
  run crashed on a NameError in the sed-converted
  library (two leftover STAGE0_CAPS references);
  fixed and re-run in full before any charge. No
  deciding read affected.
- **I-1240-2** (stage-2 launch, record-keeping): the
  first stage-2 launch crashed at import (a path
  ordering fault in the new SDP module); no attempt
  had run, no charges made; fixed and relaunched,
  with the named-boxes record banked before any
  solver attempt in the successful run.

## Scope and what remains

The exact-D system is exact as a polynomial
characterisation of the D condition on the block; the
margin side keeps its frame/spectrum scope note.
Certificates are solver-strength statements about the
joint polynomial system on the named slices. Nothing
here certifies a state or defends a member.

The theorem line's map is now stated in the exact
system end to end at θ = π/2: separation classes exact
at L13–L18, both betas. The π/4 instances (1228/1234)
and the whole-box rule (1235, 190/192) remain stated
against the old system as banked; re-stating them in
the exact system is mechanical and uncharged. The
cert-side weight question stays behind its registered
trigger (a banked CERT pass at the valley address;
none exists). The multiplier-level formula remains
the formula question's reopening condition —
unregistered, unpriced. Nothing in 1240 reopens a
decided item.
