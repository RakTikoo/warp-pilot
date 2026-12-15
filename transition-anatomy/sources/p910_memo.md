# Phase 910 — THE BUMP-CARRIER MINIMAX CAMPAIGN

## Verdict: R2 — THE TAIL PERSISTS

No endpoint reached the deciding requirement
(max deviation <= 3.0e-05), so no field is
realised. The campaign's floor is the h = 0.5
rung's L2 endpoint: **max deviation
7.473722801497352e-05 / RMS 2.136332761252685e-05**
(246,549 DOF), 2.49x the bar. Its audit state is
the campaign's second headline: at this field
every t0 face closes — the SEC closure face
that failed at ~1.6x deviation on 896's field
reads **set_sec_min +2.6744963345238636e-06,
closes_t0 TRUE** — and the realised audit fails
admissibility on exactly one face, the
all-instants grid SEC, by **-1.2369888084705957e-08**
at r = 10.121951219512194 (the innermost SET
radius), t = 2.7210589164957724. The wall W8c
stands, but its shape changed at the finer
carrier: what remains is a deviation leg at
2.5x the bar and a single grid face at 1.2e-08.

## Entry controls (SS1) — all PASS at diff 0.0

- EC-910-a: 846's assembled audit through 846's
  own path: delta_set_max 1.8464029986310550e-04,
  set_sec_min +3.8959143919193001e-05, Type-I 1.0,
  each diff 0.0.
- EC-910-b: 896's F1 h = 1.0 best field through
  896's own path: dev_max 0.00010756982496702892,
  dev_rms 2.7247109085881833e-05, each diff 0.0.
- EC-910-c: the F0 calibration projection
  returns dev_max 0.0003189973912086357, diff
  0.0, inside the recorded bracket
  [3.1900e-04, 3.7477e-04]. The instrument is
  the line's own, re-verified on the convicted
  family before any campaign read.

## Stage A — minimax at h = 1.0 (101,619 DOF)

Warm-started from 896's banked L2 field
(1.075698e-04). The q = 2 stage improved the
max 15.3% to **9.116866278040966e-05** (RMS
2.8244420205328415e-05), the maximum moving to
r = 19.634146341463413 with the second closure
radius at 8.91e-05 and a broad outer shoulder
(368 points above 5e-05, none above 1e-04).
Stages q = 4, 8, 16 each improved 0.0% and the
ladder stopped on the registered stall rule.
Inside every stage the weighted residual norm
fell monotonically while no accepted iterate
beat the incumbent max: at inner-LSQR-40
exactness, the weighted subproblem's Krylov
steps reduce the weighted cost along directions
that spill deviation onto fresh points faster
than they shave the shoulder. The h = 1.0
minimax floor under the registered instrument
is 9.12e-05, 3.04x the bar.

## Stage B — the h = 0.5 rung (246,549 DOF)

DOF measured at build: 82,183 nodes x 3 fields
= 246,549 (the brief's ~8.4e5 was a node-scaling
estimate; the built union-of-stencils count is
the measured figure, as registered). Prolongation
of Stage A's winner by jet projection:
1.176227e-04. The L2 T-fit then reached
**7.473722801497352e-05 / RMS 2.136332761252685e-05**
— better than Stage A's minimax best, on
resolution alone. The IRLS ladder improved no
q stage past that endpoint (best = the L2
endpoint at every q; stall rule stopped the
ladder after q = 16). The floor's anatomy:
argmax at r = 19.390243902439025, with a flat
shoulder of near-max radii across the outer
edge and a mid band (15.244, 16.220, 14.756,
15.732, 14.024 all at ~7.0-7.3e-05); 887 of
6,642 points above 3.0e-05, 139 above 5e-05,
none above 1e-04. This is not a two-point tail
any more (896's h = 1.0 anatomy); at h = 0.5
the deviation is a broad plateau at ~2.5x the
bar, and the registered minimax instrument
does not move it.

## Stage C — F1b, the slaved variant (67,746 DOF)

Projection 9.800277e-04; L2 fit 1.996282e-04 /
RMS 9.587859e-05; IRLS q = 2 improved 4.2% to
a best of **1.912261029031534e-04 / RMS
9.128657476691381e-05**, later stages flat.
The anatomy is inverted against F1's: argmax
at the INNER edge (r = 10.853658536585366) and
6,616 of 6,642 points above 3.0e-05 — the
slaved field is off everywhere, not in a tail.
Its status audit (the registered rung's read):
admissible FALSE, set_sec_min -6.924074e-04,
closes_t0 FALSE, grid worst_sec -8.462402e-04.
The physical-status comparison the rung was
priced for: imposing the demand's own trace
relation on the carrier costs a factor ~2.6 in
max deviation against the free-Z family at the
same h, and the field is nowhere near either
bar. The slaved form is not a carrier at this
resolution.

## The floor's audit state (Stage B best field)

847's audit_realised in full
(p910_audit_stageB_best.json): admissible
FALSE, on one face. delta_set_max
1.941451e-04 (inside the 3.0e-04 cap);
closes_t0 TRUE with set_sec_min +2.674496e-06,
set_nec_min +4.244605e-06, set_wec_min
+1.237478e-05, set_dec_min +1.397802e-07,
set_rho_min +1.019338e-04; Type-I 0.999849
(the same single non-Type-I point fraction as
896's read); R_minus_c_max -1.057456e-04, the
sufficient condition holds; host faces close;
geometry_min +4.814560e-09. The grid: worst_nec
+6.790263e-07, worst_wec +1.066356e-05,
worst_dec +1.212539e-07, worst_rho +1.009625e-04
— all positive — and worst_sec
**-1.2369888084705957e-08** at t = 2.7210589164957724,
r = 10.121951219512194, so closes_every_instant
is FALSE by 1.24e-08 on that single face.
Against 896's SS5 read on the h = 1.0 field
(set_sec_min -5.4743e-05, grid worst_sec
-1.7398e-04), the closure deficit did NOT scale
at ~1.6x the deviation here: the finer carrier
closed the t0 faces outright at a HIGHER
deviation than the bar, and the surviving grid
deficit sits at the inner radius, not at the
closure shell — a different face from the one
896's Stage D was designed against.

## Stage D — not fired, on the registration

No endpoint reached max deviation <= 3.0e-05,
the registered trigger for the audit ladder's
joint fit (SS7; the brief's Stage D likewise).
The margin-aware joint fit is nested under
that trigger, and R1's form requires the
deviation bar in any case, so no joint-fit
read could have changed this verdict; none was
run. The best field's realised audit was run
and is reported above as the floor's audit
state (896 SS5's precedent: the audit read on
the overall best field regardless).

## Incidents

I-910-1: Stage A's first attempt continued
each IRLS substage from its LAST iterate. The
weighted acceptance lets the last iterate drift
in dev_max — banked lasts ran 1.46e-04 ->
2.80e-04 -> 1.10e-03 across q = 2/4/8 while
the incumbent best held at 9.12e-05 — and the
drifted starts starved the later stages of any
improving step. The attempt was killed after
the q = 8 bank; the continuation rule was
corrected to the incumbent best (the stage's
best-dev_max iterate — 876's sense of the
current point, whose subproblem solves were
trust-region controlled so end ~ best), and
Stage A restarted from the seed under the
corrected rule. The restarted run reproduced
the q = 2 best exactly (9.116866278040966e-05)
before the stall rule stopped it. Wasted spend:
1,981 banked screens + ~85 estimated for the
killed partial q = 16 substage (<= 1 GN step
plus stage reads, bounded by the bank
timestamps), counted in the campaign totals.
No deciding read of the corrected run was
affected.

## Spend

3 audits / 10,601 screens / 3 refined against
caps 15 / 16,000 / 20. Decomposition (screens):
entry controls 803; aborted Stage A attempt
2,066 (I-910-1); Stage A 2,642; Stage B 3,048;
Stage C 2,040; the two audit reads' field
constructions 2. Audits: EC-910-a, the Stage C
status audit, the floor's audit.

## What this decides and what it does not

Decided: the bump family's floor under the
registered minimax campaign is 7.473722801497352e-05
at h = 0.5 — the tail persists at 2.49x the
bar, as a broad plateau rather than a point
tail; the IRLS continuation inside the family's
GN, at the registered inner-LSQR-40 form,
improves the max only in its first stage at
h = 1.0 and nowhere else measured; the slaved
F1b form is refused as a carrier at h = 1.0 by
its own reads. Also decided, and new: the
closure faces are no longer the binding wall
at the finer carrier — the floor field closes
every t0 face and misses the grid on one face
by 1.24e-08 at the inner radius. Not decided:
whether a margin-aware joint fit at the h = 0.5
carrier closes that last grid face (its price
is now small and its target has moved — it is
a successor charge, and it cannot by itself
land R1 without the deviation leg); whether a
better-solved minimax (deeper inner solves
than the registered form) or an h = 0.25 rung
brings the deviation plateau down — the
plateau's flatness across two resolutions
(1.08e-04 -> 9.12e-05 -> 7.47e-05 over L2 /
minimax / finer-L2) prices those as slow
directions, stated as the campaign's reading,
not as a refusal of them.

DESK: NO DATA CONTACT
