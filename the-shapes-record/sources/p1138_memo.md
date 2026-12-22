# PHASE 1138 MEMO — THE GUARD-CONSTRAINED
# LADDER AT B1

**VERDICT: G1-STOP.** The guard degrades at
rung 1 of the guard-constrained ladder, and
under the registered precedence (registration
S.4 — any degradation at any rung is G1-STOP,
regardless of any earlier x10 crossing) the
ladder halts there. The constrained step did
exactly what it was built to do on the response
that was measured — kappa_dec . dlambda_c =
-1.26e-17, the certificate again in-model —
and the guard tripped anyway, by essentially
the same amount as in 1137. The constraint's
own response read was wrong at a named address
(S.3 below). The x10 question at B1 is not
decided: stopped at the first rung, not
failed. Rungs 2–5 were never read, and the
coefficient genus does not close (closure is
G1-FAIL's clause, which did not occur).

## 1. Entry controls (registration S.1)

All pass. EC-A1: identity (376 writes,
3 s_redesigns). EC-B: the B1 baseline
certificate reproduces 987's bank and 1133's
banked baseline at diff 0.0 (Lambda =
tau_3_Lrr = 124.23316547102235, floor_m =
-366.3800466848893, wrapper ==
cell_certificate); the seeded coupling
reproduction matches 1133's banked kappa for
all four writes {100, 109, 118, 127} on every
quantity at diff 0.0 (w100 at delta = 0.2
reproduces 128.72941810137127 exactly);
invariance exact (kappa(sampled_m) =
kappa(floor_D) = 0.0). EC-C: 1137's rung-1
reads reproduced through 1137's code path —
the certificate's tau_3 = 98.23873207047686 at
diff 0.0 (floor_m, B_m, sampled_m, the D leg
also at diff 0.0), and the guard re-read
reproduces 1137's filed deltas at diff 0.0 at
both scopes, in particular the gate dec delta
-0.11347820929151009, counts included. The
ladder's origin (1133's baseline) is therefore
on file reproduced, not merely cited.

## 2. Stage 0 — the DEC response and the
##    constrained step

THE RESPONSE (exact_at_radius987 at
irr:12.450973929, delta = 0.05 central
differences; the fresh baseline anchor equals
982's banked recount row at diff 0.0 at both
scopes):

kappa_dec,gate = (+0.053363161452013586,
+2.619437877560462, +6.786582582130052e-05,
-0.004279427156061999) over (100, 109, 118,
127) — dominated by w109, not by w100. At the
gate scope nec and wec carry the identical
vector (the binding margins coincide at that
radius); kappa_sec,gate = (-0.9440455924879254,
+5.267891294552882, +0.0024100764761403326,
-0.00276836264427871). kappa_dec,beta1 =
(-0.4895932534260883, +0.577774285278867,
-0.0032228972241465925, -1.5522023888777037)
(filed; the constraint is registered on the
gate scope, the scope that tripped).

TWO WARNINGS WERE ON FILE BEFORE THE LADDER
RAN, both registered in advance as flags, not
halts (registration S.2): (a) the rung-1
consistency control — the linear prediction
kappa_dec,gate . (scales_1137,rung1 - 1) =
+0.0235741792345227 against the reproduced
actual -0.11347820929151009: 121% relative
deviation, WRONG SIGN; (b) w100's
delta-stability — kappa_dec,gate(w100) =
0.053363161452013586 at delta = 0.05 but
0.31167157472029583 at delta = 0.2 (484%
relative difference), while the three-point
curvature at delta = 0.05 is tiny
(q_100 = -0.0013260038276285966). A smooth
response does not read this way; a min over 26
directions attaining on different branches
does.

THE CONSTRAINED STEP (registration S.3):
A = [kappa_L ; kappa_dec,gate], rank 2;
cos theta = -0.0448933322336595 (theta =
1.6157047524760335 rad — the two response
vectors are nearly orthogonal, kappa_L being
w100-dominated and kappa_dec w109-dominated,
so the constraint is nearly free in the
minimum-norm geometry). dlambda_c =
(-0.8674069017406624, +0.017670632731006712,
+2.5447470412366614e-05, -0.0001047147408394293);
checks: kappa_L . dlambda_c =
-111.80984892392011 = -0.9 Lambda exactly;
kappa_dec . dlambda_c = -1.255365837818624e-17.
||dlambda_c|| = 0.8675868809872588 vs 1137's
||dlambda_full|| = 0.8667121678455607 (+0.1%).
Single-write curvature exposure along the full
step: -0.0005010082764797927 (an estimate,
cross terms unmeasured, as registered).
FEASIBILITY: POSITIVE — a guard-clean
direction of the required size exists on the
measured response, and the ladder poses it:
lambda_100(f = 1) = 0.13259309825933763, just
above the deepest rung, so f(rung 5) =
1.0006837601339664 with tau_3_pred =
12.34686542982324 <= Lambda/10 =
12.423316547102235 (the comparison-direction
slip in the stage-0 record's summary boolean
is incident I-1138-1; the deciding quantities
were filed correctly alongside it).

## 3. The ladder — rung 1 (the only rung read)

Scales: lambda_100 = 0.8, lambda_109 =
1.0040743583422143, lambda_118 =
1.0000058674816539, lambda_127 =
0.9999758556818883 (f = 0.23057229496174336
along dlambda_c). Full-path certificate,
wrapper == cell_certificate:

| quantity | measured | linear prediction | deviation |
|----------|----------|-------------------|-----------|
| tau_3_Lrr | 98.31371925740623 | 98.45291200530828 | 0.13919 (tol 1.24233) |
| B_m | 196.73351995928974 | 197.01201526377585 | 0.27850 (tol 2.48596) |
| floor_m | -314.517937893375 | -314.7964331978611 | movement +51.86210879151429 from baseline |
| sampled_m | -117.78441793408527 | invariant | diff 0.0 exactly |

IN-MODEL on every
clause, as in 1137: the smooth coefficient's
response tracks its linear model at the first
rung of both ladders (0.11% of Lambda both
times). The D leg is again bit-identical to
baseline.

THE GUARD (the stop). Affected scope,
computed mechanically: irr:12.450973929 only.
Deltas of min_margins_f64 against 982's banked
rows (linear predictions from the constrained
step in brackets):

| scope | nec | wec | sec | dec | counts |
|-------|-----|-----|-----|-----|--------|
| gate (beta = 0.1363) | **-5.996e-05** [~0] | **-5.996e-05** [~0] | +0.2399611716487402 [+0.21027247632073257] | **-0.11384881676945646** [~0] | 0 -> 0 |
| beta1 (beta = 1.0) | +0.00033734687733089075 | +0.00033734687733089075 | +0.140363055917462 | +0.021513574745647857 | 0 -> 0 |

The gate scope's DEC key falls 2.632792760609993
-> 2.5189439438405365, and nec/wec fall by
6.0e-05 — degradations under the registered
guard form, so the ladder halted and the
verdict is G1-STOP. Before the STOP was
banked, the guard was re-read in a fresh
process (stage 2): every delta and count
reproduces the filed rung-1 guard at diff 0.0,
both scopes. The stop rests on a reproduced
deciding read.

ANATOMY — WHERE THE CONSTRAINT's READ WAS
WRONG. The two ladders' rung-1 builds share
dlambda_100 = -0.2 EXACTLY (the rungs are
parameterised by lambda_100). The constrained
step cut the companion travel hard —
dlambda_109 from +0.0130740435156842 (1137) to
+0.0040743583422143 (1138), a 3.2x cut, exactly
the compensation the measured kappa_dec called
for (w109's +2.619 response was to offset
w100's step). The DEC drop did not shrink: it
grew slightly, from -0.11347820929151009 to
-0.11384881676945646 (a change of
-0.00037060747794637). Therefore the drop is
carried by w100's own step, and w100's true
DEC response along the ladder's one-sided
travel is ~+0.569 per unit lambda_100
(-0.1138 over -0.2) — ten times the
delta = 0.05 central-difference read
(+0.0534) and nearly twice even the
delta = 0.2 read (+0.3117), which averages
both sides of lambda = 1. The centre radius's
DEC level is the minimum over 26 directions;
stepping lambda_100 DOWN attains that minimum
on a branch the symmetric differences do not
price (stepping UP does not buy the level
back — the delta-instability and the failed
consistency control are the fingerprints, and
both were filed before the ladder ran). A
constraint is only as good as the response it
is built on: the symmetric-difference response
of a branch-switching minimum is not a
response the ladder travels along. This is
the level/variation coupling of 1113/1115 in a
fourth seat, now with its mechanism named: not
merely a level the step spends, but a level
whose spending rate is one-sided.

THE GENUS's STANDING (stated per G1-STOP's
clause). The coefficient genus does NOT
close. What the combined 1133/1137/1138
anatomy now decides: (a) B1's coefficient is
genuine, smooth, and tracks its linear model
on the certificate side at the first rung of
both the unconstrained and the constrained
ladder (deviation 0.11% of Lambda both times;
floor_m moving +52.0 / +51.9 in the model's
direction); the x10 fall itself has never
been contradicted by any certificate read.
(b) What blocks the transfer is not the
coefficient but the GUARD quantity: the centre
radius's DEC level, whose response to the
dominant write is one-sided and
branch-switching, so neither an unconstrained
step (1137) nor a step constrained on a
symmetric-difference response (1138) can hold
it. (c) Two honest qualifiers stand as in
1137: nothing is anywhere near breaking at
the guard radius (post-step DEC min-margin
+2.5189439438405365, n_bad 0, mp_bad 0 — the
member's registered-audit-set defence is
intact in every break sense), and the beta1
scope passes outright. What binds is the
registered no-key-decreases clause, applied as
registered, in both phases. NAMED FOR ANY
SUCCESSOR's REGISTRATION (not charged here):
the DEC response must be measured ONE-SIDED
along the ladder's own ray (secant reads on
the step direction itself, at ladder scale),
or the guard quantity re-posed per-direction
(constrain the attaining direction's margin
rather than the 26-direction minimum), or the
guard clause itself re-registered with a
materiality floor — the third is a clause
question for the parent, not an instrument
fix. This memo does not price the by-stratum
campaign — the charge prices it only on
G1-PASS.

END STATE AND DECIDING CERTIFICATE: with no
guard-clean rung, the end state is the
baseline build (registration S.5) and the
EC-B baseline certificate serves as the
deciding certificate (Lambda =
124.23316547102235, floor_m =
-366.3800466848893, p1138_stage0.json). The
adjacent cell [12.46, 12.50], read at that end
state, matches 987's banked cell exactly
(wrapper agrees) — the locality control holds.

Gate-69 clause (3) stands exactly as refused;
nothing in this phase touches the comb beyond
the B1 cell and its guard radius.

## 4. Spend and incidents

Audits 0 / 28; screens 8 / 13,000; refined
124 / 900 (stage 0: 82 — EC-B 61, EC-C
certificate 21, the DEC response at screens;
rung 1: 21 + the guard's f64 points; stage 2:
21 adjacent + the guard reproduction). One
append-only spend ledger
(p1138_spend.jsonl), mirrored after every
stage and rung; the cap guard read the
cumulative file inside every loop and before
every sweep.

Incident I-1138-1: the stage-0 feasibility
summary boolean 'ladder_reaches_f1' was coded
with its comparison inverted (it tested
whether f = 1 is reached only AT the deepest
rung's lambda_100). The deciding quantities
were filed correctly in the same record —
f(rung 5) = 1.0006837601339664 >= 1,
tau_3_pred(rung 5) = 12.34686542982324 <=
Lambda/10 — so the ladder did pose the x10
point and no read, rung, or verdict was
affected. The corrected reading is carried in
S.2 of this memo and in the verdict record.

Incident I-1138-2: stage 0's DEC response read
is delta-unstable on w100 (kappa_dec,gate =
0.053363161452013586 at delta = 0.05 vs
0.31167157472029583 at delta = 0.2) and its
rung-1 consistency control deviated 121% with
the wrong sign. Both were filed and flagged
before the ladder ran, exactly as registration
S.2 pre-registered (flag, not halt — the
per-rung guard is the deciding read for the
constraint's adequacy, and G1-STOP is the
verdict form that names this failure). No
deciding read was truncated, skipped or
substituted; the guard's rung-1 read is the
deciding evidence and it is reproduced.

Deliverables: p1138_registration.md,
p1138_stage0.json, p1138_rung1.json,
p1138_stage2.json, p1138_verdict.json, this
memo, p1138_spend.jsonl (+ per-stage spend
files); work/ carries the phase library and
stage scripts. No other phase's records were
touched; the ledger was not appended by this
phase.
