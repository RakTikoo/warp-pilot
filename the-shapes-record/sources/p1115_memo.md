# Phase 1115 — MEMO: THE VARIATION-IN-
# OBJECTIVE KILL-TEST

Charged at ledger entry 2190 on 1113's S2.
Same device (cell-covering m-aimed writes,
CCW), same cells (KT-1/2/3 + the KT-C
doorway control), same pre-registered bar
((L) sampled_m defined and ≥ +5e-08, (G)
the D floor not spent past the cap
allowance, on the deciding mp read). Only
the ascent changed. Registration:
`p1115_registration.md` (the ascent's exact
form — objective, step rule, trust ladder,
cap/scale treatment — stated on its face
before any deciding read).

## Entry controls (stage 0)

- **EC-M1** pass: the base spec is 982's
  member spec, parsed-JSON identical (376
  writes + 3 s_redesigns).
- **EC-M2** pass at all four cells: this
  phase's baseline certificate reads
  reproduce `phase1113/results/
  p1113_baselines.json` (the primary
  record) with diffs 0.0 on sampled and B
  at every leg, None/inf patterns exact —
  inside 1113's comparison bars by the
  widest margin. The selection-by-rule
  re-run returns exactly the recorded
  cells. Each read cost 21 refined.
- **EC-F**: foreign spend files (phases
  1049, 1108, 1113) byte-identical at
  registration and at close.
- Working ranges and scales, measured at
  the entry reads per the registration's
  scale rule: KT-1 (s_m, s_D) = (1e-08,
  1e-08) [the absolute floor governs; the
  baseline m leg has no finite values];
  KT-2 (426.40638242629734,
  225.03984183642888); KT-3 (1e-08, 1e-08);
  KT-C (0.3729959862546109,
  0.7107586068464522). (G) lines:
  KT-1 −1.0000000000000683e-08; KT-2
  −247.54382601995644; KT-3 −1e-08; KT-C
  −0.7818344675310964.

## Surrogate calibration (stage 0, on the
## memo's face)

The ascent's proposal instrument is the
certificate's own B formula evaluated in
f64 over the certificate's read set (9
samples + 13-point stencil = 21 points),
via p1049_lib.point_f64_legs. Where the
mp B is finite, B̂ tracks it: relative
diffs 8.9e-10 (KT-C m), 1.2e-09 (KT-3 m),
1.3e-07 (KT-1 D), 6.8e-07 (KT-3 D),
3.3e-11 (KT-C D), and 2.7e-05 at KT-2's D
leg (the steep address — the known
f64/mp gradient spot). The instrument is
faithful where the field is smooth.

**The KT-2 fidelity note.** Neither
candidate definedness rule (all-EC-finite;
type-I ∧ all-finite) reproduces the mp
pattern at KT-2: the f64 read set starts
with 18 of 21 points defined and at least
one SAMPLE undefined (sample pt8,
r = 12.62, θ = π/4, reads non-Type-I /
non-finite in f64; the stencil centre and
one further stencil point also undefined),
where the mp route defines all 9 samples
and leaves only the stencil incomplete.
The point-level record: the cell straddles
the shelf cliff — f64 margins +2.17e-4 at
r = 12.58/12.60 against −426.58 / −427.38
at r = 12.62 (mp: −426.406), and one
stencil point reads −568.09. Per the
registration's fallback, rule A (1113's
all-finite rule) was used (both rules
score 3/4 cells; the mismatch is this
one). The consequence is nil for the
verdict: B̂_m = inf on both routes at
KT-2, the ascent runs MODE A there either
way, and every deciding read is the mp
route's. It is recorded because it is the
surrogate's known limit: at a
near-discontinuous address the f64 and mp
classifications of individual points
diverge, while the certificate-level
pattern (B = inf) agrees.

## The kill-test, cell by cell (stage 1)

At every cell the ascent stalled at
iteration 1 with ZERO accepted steps; the
only deciding read per cell is therefore
candidate A, the start state (candidates B
and C coincide with it). The stall
anatomies differ by genus and are the
phase's real content:

**KT-1 (MODE A; start key (10,
−0.00429) — 10 of 21 points defined).**
The LP, lifting the min margin over the
defined read points with the D floor rows
at line_D, promises t* = +1.62e9 …
+1.04e11 (normalised; the step direction
is fixed, the promise scales linearly
with ρ across the whole ladder — the
signature of a linearisation with no
validity radius). All 5 true trials are
guard-rejected: each spends floor̂_D
past line_D ≈ −1e-8. Compare 1113: its
ascent ACCEPTED the corresponding step
(it policed the sampled D level, which
rose to +3.10) and landed at sampled_m
−865.419 with floor_D −89,169.7. The step
that creates definedness at this address
does so by spending D variation — visible
only when the variation is the policed
quantity. Deciding read (mp): sampled_m
None, (L) ✗; floor_D −6.827741134345824e-22
= baseline, (G) ✓. **Bar fails.**

**KT-2 (MODE A; start key (18,
−1.33228) — the neighbourhood min,
−568.09 at a stencil point, is deeper
than the sampled level).** The LP
promises t* = +0.0261 … +1.1165 across
the ladder — modest, plausible numbers,
unlike KT-1's — and all 5 true trials
STILL break the D floor line (−247.54,
allowance 22.50) on the true field. At
the cliff address the FD gradients are
taken across a near-discontinuity; the
linearised D floor is not a model of the
true one at any radius tried. Deciding
read: sampled_m −426.40638242629734,
B_m = inf (the baseline reproduced),
(L) ✗; floor_D −225.03984183632403,
(G) ✓. **Bar fails.** (1113's ascent
moved this cell's level by +319 and
still failed both clauses; this ascent
cannot move it at all without breaking
(G) — the two failures are the same wall
read from opposite sides.)

**KT-3 (MODE B; start key (21,
−0.34176), φ_m = −0.34176, φ_D = 1.0).**
Two distinct first-order facts:
(i) FORM 1 (the joint step) has
t* ≡ −0.0 at every ρ: posed jointly, the
m floor and the D floor admit NO common
first-order gaining direction at the
hairline cell — the min() objective's
linearisation is identically flat.
(ii) FORM 2 (m floor alone, D floor rows
at the line) has t* = +6.34e8 …
+4.06e10 — the m floor's linearisation is
unboundedly optimistic — and all 5 true
trials break the D floor line. Form 1's
own trial steps at ρ ≥ 0.25 additionally
lose definedness (trial key (19, …)).
Deciding read: sampled_m
−1.872642766418902e-10, B_m
3.230309550041663e-09, floor_m
−3.4175738266835535e-09 (all the
baseline), (L) ✗ (G) ✓. **Bar fails.**
1113's KT-3 read "no admissible first
step under the cap, at the sample level";
the floor-level read is stronger: the
coupling is not a guard artefact — posed
in the objective itself, the two floors
still admit no joint first step.

**KT-C (control; MODE B; start key (21,
−0.99999871)).** Stall at iteration 1:
form 1 predicts t* ≈ +1.0 (a full
normalised gain — the ascent expects to
close 1049's B_m wall in one step); its
true trials guard-reject at ρ = 1, 0.5
and DESTROY DEFINEDNESS at ρ ≤ 0.25
(trial keys (3, +2.40), (3, +1.01),
(8, −0.87) — the steps drive 13–18 of
the 21 read points undefined). Form 2
the same pattern. The deciding read
reproduces the baseline standing exactly
— sampled_m +4.815187755287713e-07,
B_m 0.3729959862546109, floor_m
−0.37299550473583537; (L) ✓ (G) ✓ — the
control is neither improved nor
degraded, and 1049's SEG-B B_m wall
stands against the variation-in-objective
form exactly where it stood against the
blind form.

## The anatomy, in one place

1113: a variation-blind LP moves — its
steps buy sampled level by spending
variation (KT-1's floor_D −89,169.7
under a rising sampled_D; KT-2's +319
of level with B_m = inf throughout), or
finds no step the sample-level cap
admits (KT-3). 1115: with the variation
carried in the objective and the
acceptance, the same device admits NO
step at any of the four addresses. The
bracket closes: the obstruction is not
the objective's blindness. It is that a
covering write's m and D responses —
level AND variation — are generated by
the same 12 jets at the same scale, and
the field's response to production-scale
jets is not first-order on ANY trust
radius on a 64:1 ladder (ρ = 1 …
0.015625): LP-promised gains of +1e9…
+1e11 (KT-1), +1.1 (KT-2), +4e10 (KT-3),
+1.0–2.0 (KT-C) invert on the true field
in every case, the failure arriving
through the D floor or through wholesale
loss of definedness. A first-order
ascent of either form has nothing to
climb at member scale. (A machinery
colour note, from the pre-run smoke
test at KT-3: 27.8% of the FD gradient
entries of F_m at the start state are
undefined — the ±h perturbations
themselves drive points non-Type-I.
The gradient field the LP consumes is
already a partial object at these
addresses.)

This is a structural closure of the
write-based genus at member scale, not a
tuning failure: the bar, the device, and
the cells were held identical across the
two ascent forms, and the two forms fail
in opposite, complementary ways at every
address.

## What survives, and the re-pose

What survives both kill-tests: the CCW
support device (definedness by
construction, confirmed at zone scale by
1108 and at member scale by 1113 — 1115
does not disturb it), and the full
member-scale pose of 1113 (1049's spec
carried to member scale, the scale-freeze
fix, the per-leg cap form).

Per the charge's K2 clause, the memo
confirms the remaining named route as
the re-pose: **the host-variables
builder construction** — the host's own
(a, m, S) PPoly carriers as design
variables, the one remaining variable
class whose stress signature is the
member's own full-structure field (the
laminate lesson, 1076/1078; named in
1113's price record as item (b), behind
the ascent this phase tested). Its
recorded price basis (1113, p1113_price
.json): a construction phase at 20
audits / 60,000 screens / 16,000 refined
(987's stage caps as basis), the
campaign skeleton behind it unchanged
(Tier 1: 28 audits / 175,323 refined /
41,566 screens; Tier 1+2: 1,403,823
refined; the member-wide completion
bound ~6.2M refined, stated as a bound),
and the stated ×2–3 solve-line risk
(host variables couple cells, so
per-cell solves become per-band joint
solves). Whether to charge it is the
parent's disposition; this phase prices
nothing new, because the genus it
tested is closed and the successor's
price already stands on 1113's record.

## Incidents

- **I-1115-1.** The first stage-1 launch
  was SIGTERM-killed mid-KT-1-iteration-1
  by the service restart that also
  killed phase 1114's stage 1 (its
  I-1114-2): no traceback, spend frozen
  at 1,806 f64 points. The stage was
  re-run from the top detached (setsid);
  the re-run reproduced run 1's start
  keys at every digit (KT-1 (10,
  −0.004294731926346483)) and completed
  in 878 s of wall time. Run-1 spend is
  inside the cumulative totals.
- The KT-2 surrogate-fidelity note
  (above, calibration section) — a
  recorded instrument limit, not an
  incident against any bar.
- Two pre-run machinery evaluations (a
  KT-2 point-level calibration probe and
  a KT-3 LP smoke test) were charged to
  this phase's own spend file and are
  inside the totals; both are recorded
  in the stage records.

## Spend

Stage 0: 0 audits / 3 screens / 84
refined / 210 f64 points. Stage 1
(cumulative at close): **0 audits / 73
screens / 168 refined / 7,254 f64
points** against caps 10 / 2,000 /
1,500 — the deciding reads cost exactly
the planned 84 refined (4 cells × 1 read
× 21; no alternates were distinct from
candidate A). Mirrors: `p1115_spend
.jsonl`; cumulative file `p1115_spend
_cur.json`, this phase's own throughout.
