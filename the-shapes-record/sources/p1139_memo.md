# PHASE 1139 MEMO — THE RAY-SECANT GUARD AND
# THE STEP-FAMILY SEARCH AT B1

VERDICT: H1-FAIL. No guard-clean step exists
at rung 1 — the step family is exhausted at
the stated coverage (370 members scored by
direct reads, 0 guard-clean) — so the ladder
did not run, and the coefficient genus closes
on the member side with the combined
1133/1137/1138/1139 anatomy (S.5 below). The
guard clause was NOT modified anywhere in
this phase (a term of the charge). Spend:
0 audits / 204 screens / 274 refined against
caps 28 / 13,000 / 900.

## 1. ENTRY CONTROLS (all pass, diff 0.0)

EC-A1 identity (376 writes, 3 s_redesigns).
EC-B: the B1 baseline certificate reproduces
987's banked cell and 1133's baseline per leg
at diff 0.0 (Lambda = tau_3_Lrr =
124.23316547102235, floor_m =
-366.3800466848893, binding leg m); the
seeded coupling reproduction matches 1133's
banked kappa for all four writes on every
quantity (w100 also at delta = 0.2:
128.72941810137127); invariances exact
(kappa(sampled_m) = kappa(floor_D) = 0.0).
EC-C1: 1137's rung-1 build reproduces at
diff 0.0 (tau_3 = 98.23873207047686; gate dec
delta = -0.11347820929151009). EC-C2: 1138's
rung-1 build reproduces at diff 0.0 (tau_3 =
98.31371925740623; gate dec delta =
-0.11384881676945646; gate nec/wec =
-5.996325183721396e-05). The ray baseline
anchor equals 982's banked recount row at
irr:12.450973929 at diff 0.0 at both scopes.

## 2. THE RAY INSTRUMENT — THE BRANCH ANATOMY

Full-path certificates + per-direction guard
reads at lambda_100 in {1.0, 0.95, 0.9, 0.85,
0.8} on Ray C (1138's constrained proportions)
and Ray W (pure w100). Certificates track each
ray's own linear model throughout (deviation
at lambda_100 = 0.8: 0.13919 on Ray C — 1138's
filed figure — and 0.13953 on Ray W, both
0.11% of Lambda; floor_m at 0.8: -314.517937893375
(C), -314.58582897581704 (W)). The mechanism
was never the problem. The guard was, and the
ray reads now show exactly why.

GATE SCOPE, DEC MINIMUM (baseline
2.632792760609993, attaining direction 13):

Ray C deltas: 0.95: -3.7603699949428915e-06;
0.9: -1.500686728528322e-05; 0.85:
-0.033686983357851474; 0.8:
-0.11384881676945646.
Ray W deltas: 0.95: -0.002669815577385215;
0.9: -0.005342957918139213; 0.85:
-0.03381888306715064; 0.8:
-0.11402240513287465.

THE SWITCH: on BOTH rays the attaining
direction is 13 for lambda_100 in [0.9, 1.0]
and 19 for lambda_100 in [0.85, 0.8] — one
branch switch, between 0.9 and 0.85. The
beta1 scope shows no switch on either ray.

PER-SEGMENT MIN-SECANTS (per unit lambda_100):
Ray C: [1.0, 0.95] 7.52e-05; [0.95, 0.9]
2.25e-04; [0.9, 0.85] 0.6734395298113233;
[0.85, 0.8] 1.603236668232102.
Ray W: [1.0, 0.95] 0.05339631154770425;
[0.95, 0.9] 0.053462846815080026; [0.9, 0.85]
0.569518502980228; [0.85, 0.8]
1.6040704413144824.

Three facts the anatomy settles:
(i) Direction 13's branch is nearly flat
under the constrained proportions (secants
~1e-4) and declines at exactly the
central-difference rate under pure w100
(0.0534/unit — the kappa_dec read was right
ABOUT THIS BRANCH).
(ii) Direction 19's branch falls steeply and
accelerating (post-switch segment secant
1.603-1.604/unit on BOTH rays, identical to
0.05%): past the switch the fall is carried
by a branch whose decline is w100-driven and
insensitive to the other writes' proportions
at ladder compositions.
(iii) 1138's "~ +0.569 per unit lambda_100"
is identified: it is the [0.9, 0.85]
min-secant on Ray W (0.569518502980228) —
the average of the two branches across the
switch segment, not a slope of either. A
symmetric-difference response prices exactly
that average, which is why the constraint
built on it could not hold the level.
On the member's own ray (search control),
the same structure appears in t: gate dec
delta +0.011753422957311965 at t = 0.5
(attaining 13) falling to -0.11347820929151009
at t = 1.0 (attaining 19).

## 3. THE STEP-FAMILY SEARCH — EXHAUSTED, NO
##    CLEAN MEMBER

Family (registration S.3): dlambda over
{100, 109, 118, 127} with dlambda_100 = -0.2
and kappa_L . dlambda = -0.9 * Lambda * f1
(f1 = 0.23124963775067173; linear tau_3
target 98.37717841040849); dimension 2,
parametrised by (a, b) = (dlambda_118,
dlambda_127) with dlambda_109 solved.
1137's member is in the family (E2 residual
exactly 0.0, scored verbatim as the control,
diff 0.0); 1138's member sits at a 0.06%-of-
Lambda shifted target and is covered by
Ray C instead.

COVERAGE: coarse grid G x G (G = {-0.4,
-0.25, -0.15, -0.08, -0.04, -0.02, -0.01, 0,
+0.01, +0.02, +0.04, +0.08, +0.15, +0.25,
+0.4}; 225) + the member control (1) +
refinement at the best cell's quarter
offsets (8; round 2 posed none) + the
boundary extension, triggered on both axes
(strips to -0.8 in a and in b, 120; corner
square 16 — see I-1139-2). TOTAL SCORED:
370. Every score is a direct
exact_at_radius987 read on the candidate's
own build at both scopes; no candidate was
scored by interpolation.

OUTCOME: 0 guard-clean. Best candidate:
(a, b) = (-0.8, -0.8), gate dec delta
-0.04266695368041873. Worst: (0.4, 0.4),
-0.1691557548257534. The two tried members
sit at -0.11347820929151009 (1137) and, on
its own ray, -0.11384881676945646 (1138).

THE FAILURE IS ONE KEY, ONE SCOPE, ONE
BRANCH: the gate DEC minimum attains on
direction 19 in 370 of 370 candidates; dec
is the minimum-delta key in 370 of 370; gate
nec/wec/sec are non-decreasing in 370 of
370; 218 candidates fail ONLY on gate dec
(beta1 fully clean, gate nec/wec/sec clean).
The only count failures in the region are at
the positive-b edge — (0.15, 0.4), (0.25,
0.4), (0.4, 0.4) put direction 19 genuinely
bad at beta1 (mp_bad = [19], dec -0.000136
to -0.000980, counts 0 -> 1) — the same
branch, breaking outright where the family
pushes the other way.

WHY THE FAMILY CANNOT COMPENSATE: the two
equalities pin the strong channel. The
solved dlambda_109 varies only within
[0.0105, 0.0146] over the entire searched
region (the parametrisation's arithmetic) —
w109, the one write with a large DEC
response, is not in the family's gift. The
free writes (118, 127) do move the level —
the gate dec delta improves monotonically
toward negative a and b across the whole
region — but weakly and with a decaying
gradient (~0.11/unit in b near the centre;
~0.072/unit in a and b together between
(-0.4, -0.4) and (-0.8, -0.8)): the
compensation raises the whole directional
bundle at the radius (at the best candidate
all 26 directions sit below the baseline
minimum, in a tight band -0.0384 ..
-0.0427), and its top stays below the
baseline minimum. Labelled extrapolation at
the corner's local slope: the delta reaches
zero only near (a, b) ~ (-1.4, -1.4), where
the rung-1 scales 1 + a, 1 + b cross zero —
outside the searched region and outside any
operative step family. At the extreme
corner a second small failure also appears
(beta1 nec/wec -0.008004941979328328 at
(-0.8, -0.8)): the corner is not clean in
any case. The exhaustion claim is bounded
to the searched region, stated in
p1139_search.json; the family outside it is
not claimed exhausted.

## 4. LADDER, END STATE, DECIDING READS

The ladder did not run: its registered
precondition (a guard-clean rung-1 step) was
not met. End state = the baseline build.
Deciding certificate: the EC-B baseline
certificate (tau_3_Lrr = 124.23316547102235,
floor_m = -366.3800466848893), per
registration S.5. Adjacent cell [12.46,
12.50] at the end state matches 987's banked
cell exactly (wrapper agrees with the lib).
The bar (tau_3 <= Lambda/10 =
12.423316547102235, guard clean at every
rung) is not met. Floor_m's movement: no
rung was read; at the ray endpoints floor_m
stands at -314.517937893375 (Ray C) and
-314.58582897581704 (Ray W) at lambda_100 =
0.8, stated for the record. No by-stratum
campaign price is filed (the charge prices
it only on H1-PASS).

## 5. THE CLOSING ANATOMY (combined
##    1133/1137/1138/1139)

1133 found B1 is the comb's one smooth
coefficient stratum (kappa delta-stable,
invariances exact). 1137 showed the
coefficient responds in-model (0.11% of
Lambda) and the floor moves +52.012 in the
model's direction — and that the step spends
the centre radius's DEC level. 1138 showed
the spend is not compensable through the
central-difference response: the level is a
branch-switching min, and the compensation
was priced on the wrong branch. 1139 read
the response along the rays themselves
(branch switch between lambda_100 0.9 and
0.85; the falling branch w100-carried at
1.60/unit, insensitive to the ladder's
proportions) and searched the full
two-dimensional family of equivalent rung-1
steps at the coverage stated: EVERY member
spends the gate DEC level, through the same
branch (direction 19 attains in 370/370),
with the strong compensation channel
(w109) pinned by the family's own defining
equalities and the free channels an order
too weak at every searched amplitude.

CLOSING FORM (exact): at B1, on 982's member
in the build980 form, the coefficient step
necessarily spends the centre DEC level in
every member of the searched step family —
the level/variation coupling in guard form.
THE COEFFICIENT GENUS CLOSES ON THE MEMBER
SIDE. What remains open, by the standing
anatomy and untouched by this phase: the
heartland has no write handle in this build
form at all (1133) and is reachable only via
a changed base; the doorway stratum is a
kink population, not a coefficient. The
materiality-floor question — whether the
guard clause should carry one — is the
parent's to pose to Rakshit with this
evidence, per entry 2216's disposition;
this phase takes no position on it beyond
the evidence above. Nothing in this phase
relaxes any registered standard.

## 6. INCIDENTS

I-1139-1: the member-of-record control was
scored with 1137's filed dlambda verbatim:
the solved-parametrisation build reproduces
it only to ~1 ulp in dlambda_109 /
dlambda_118, which moved the f64 guard
deltas off diff 0.0 by <= 1.3e-14. The
filed step's E2 residual is exactly 0.0 —
it is an exact member, and scored verbatim
its deltas reproduce 1137's at diff 0.0.
No deciding read affected (every other
candidate is scored on its own build;
cleanliness is a direct read, not a
comparison).

I-1139-2: coverage completion — the
registered boundary extension posed strips
of <= 60 candidates per direction; where
both axes triggered, the 16-point corner
square {-0.5, -0.6, -0.7, -0.8}^2 was also
scored, since the strips alone leave the
trend's endpoint (the region's best
candidate, as it turned out) unscored. The
exhaustion claim in S.3 is stated against
the region actually searched.

## 7. SPEND AND DELIVERABLES

Spend: 0 audits / 204 screens / 274 refined
against caps 28 / 13,000 / 900 (stage 0:
103 refined; rays: 147; search: 3 refined
of mp adjudications inside
exact_at_radius987 at the positive-b edge,
204 screens cumulative; end-state reads:
21). Deliverables in phase1139/results/:
p1139_registration.md (pre-registered),
p1139_stage0.json (entry controls),
p1139_ray.json + per-point ray records
(the ray instrument and branch anatomy),
p1139_search.json + p1139_search_grid.jsonl
(the family search: coverage, outcome, all
370 scored candidates), p1139_winner.json
(null winner), p1139_stage2.json (end-state
reads), p1139_verdict.json, p1139_memo.md,
p1139_spend.jsonl. No ledger append made —
this memo and the verdict record are the
verdict source.
