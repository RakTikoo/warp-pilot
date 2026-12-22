# PHASE 1337 — W-21-1 THE DE-SYNCHRONISED RETURN — STAGE-0 KILL-TEST

Registration: results/p1337_registration.md (parent charge,
ledger entry 2613). Design executed: phase1336/results/
p1336_memo.md §5. Plan: results/p1337_plan.json.

## VERDICT — BLOCKED: POSEABILITY (THE BLOCKING FACT)

**The builder cannot actuate the return placement
independently of r_m. No cycle read was taken; no bar
(K1p / K1p-attributed-static / K2 / between) was fired.**
This is the outcome the registration and the 1336 design
prescribe for exactly this finding: "if the builder
cannot actuate placement independently of r_m, report
that as the blocking fact — do not work around it"
(registration); "the kill-test reports that as its
blocking fact and W-21-1 reverts to the parent for a
builder decision — it does not silently become a
different pose" (1336 §5). W-21-1 is neither carried nor
killed: it is unposable in the current builder chain.

## THE BLOCKING FACT, IN THREE LEGS

**(1) Parameter audit (code).** The host builder,
p684_lib.SegregatedShift16P, takes exactly
z = (c[16], a[12], q, r_m, r_on, Δ) ∈ R^32 plus the band
(R_in, R_out) = (1.0, 29.0). The return window is
[r_m, r_m + Δ] (684's memo: "the concentrated return
[r_m, r_m + Delta]"), so its placement coordinates are
exactly (r_m, Δ) — there is no other input that touches
where the return sits. And r_m is not a placement dial
that happens to sit near the sign-balance point; it IS
the sign-balance radius, four times over in the source
chain: the tanh centre in
g0 = (rhohat^q)·tanh((r_m − r)/W_SWITCH)·mod; the
balance split g = where(r < r_m, g0, λ·g0) with
λ = −I_in/I_out split at r_m; the anchor of
F = where(r ≤ r_m, Fcum, Fcum − Fcum[−1]); and, via
span_hi = r_m + Δ, the end of the source spline's knot
span.

**(2) Chain algebra (already on the programme's
record).** 686 §5.3, sharpening L-20-4: "F is the
cumulative integral of g r^2 and g changes sign at r_m
BY THE CHAIN'S FORM (the tanh centre is r_m), so F is
extremised at r_m identically — no knot pose removes
F's maximum from r_m." The return is F's decay from
that peak (686 §5.2: "the return's shape is carried by
F's decay from its peak at r_m"). So the return's start
is at r_m for every member of the family, not just the
banked one — the coincidence W-21-1 exists to break is
a theorem of the builder's form, and a placement cycle
at held r_m is not a member of the family at all.

**(3) Coupling probe (measured here, charged).**
results/p1337_probe.json: 13 constructions — the banked
host plus one-at-a-time perturbations of q (±0.01),
r_m (±0.05), r_on (±0.05), Δ (±0.05), a_0 (±0.05),
c_0 (±0.05) — extracting F = −S′r²/k from the stored S
spline per build. Findings:

- argmax F (the return's start) − r_m = +1.193841e-04
  in all 13 rows, exactly constant (one builder-grid
  step of the spline-derivative read; the builder grid
  inserts r_m itself). The return start tracks r_m
  exactly, with no free offset.
- The return start moves ONLY under r_m perturbation,
  and then by exactly the perturbation (±0.05 → ±0.05).
- span_hi (the return's end) moves only under r_m and
  Δ perturbations.
- q, r_on, a_0, c_0 move neither the return's start
  nor its end.
- argmax |S′| sits at r_m − 0.025 in the base build —
  the |S′| peak at r_m up to the 1/r² tilt, as §5.3's
  algebra states.

The registered pose (1336 §5, from entry 1696) holds
"the full coefficient vector, the dead zone, Δ, and
the source's sign-balance radius r_m itself" fixed and
actuates only the return window's placement. Legs
(1)–(3) show the two coordinates that place the return
are precisely r_m and Δ: moving r_m drags the
sign-balance point with the return and preserves the
K2 coincidence identically; moving Δ is a span change
— the L-20-3 span dial, a different (static, posed-
behind) mechanism, and in any case a quantity the pose
holds. There is no third coordinate. The de-
synchronisation the item wants — sign-balance at r_m,
return displaced — is the decoupling that L-20-4 names
as a RE-POSE of the source, i.e. a builder change, and
even L-20-4's sharpening concedes F's maximum cannot
leave r_m inside this chain.

## ENTRY CONTROLS (results/p1337_entry_controls.json)

- **EC-A — RUN, PASS at diff 0.0.** The host, built
  from the banked best_round_vec, reproduces 684's
  EC-S3 failure record exactly: leaf-by-leaf comparison
  of the set_read legality block against
  p684_ecs3_failure.json gives n_diffs = 0 at both
  spacings (Type-I 0.8153846153846154 / 0.8136752136752137;
  shell NEC −6.343634202444824e-05 / −6.34370327047461e-05;
  per-EC minima; ratio 4.321176353512199). The host
  record is intact and current: poseability is the
  ONLY blocker. (results/p1337_eca.json.)
- **EC-B — NOT RUN**, recorded with its reason: it
  gates the cycle reads (TD static identity of the
  cycle instrument); the cycle cannot be posed, so
  the control's object does not exist.
- **EC-C — NOT RUN**, same reason: it validates the TD
  instrument's teeth for crossing-phase reads that
  cannot be taken. 616/622's teeth stand on 617's
  banked C-617-3 record, untouched.
- **EC-D — UNBUILDABLE IN THIS CHAIN.** Its static
  blocks at ρ = r_m ± 2 with r_m held need the same
  missing coordinate as the pose itself. EC-D's
  unbuildability is part of the blocking fact — and it
  also means the K1p-attributed-static attribution
  question cannot even be posed in this chain.

## PER-PHASE-CLASS ANATOMY

Not applicable — no phases were read (0 of 16). The
anatomy banked instead is the builder anatomy above:
the return window [argmax F, span_hi] =
[r_m + 1.19e-04 (grid), r_m + Δ], a function of
(r_m, Δ) only, with r_m the sign-balance radius by the
chain's form. The crossing/turning-point anatomy the
bars call for does not exist because the cycle does
not exist in this chain.

## SPEND vs CAPS

{1 audit / 15 screens / 0 refined} against caps
{20 / 60,000 / 3,000} — 1 audit + 2 screens for EC-A,
13 screens for the coupling probe, all charged through
the cap-guarded append-only spend file
(results/p1337_spend.jsonl) before execution. The
remaining budget is unspent by design: the deciding
reads were never charged because the pose they would
read cannot be constructed.

## CONSEQUENCE

W-21-1 reverts to the parent for a builder decision.
Its deciding read — one worst-instant placement cycle
at held margins on 684's host — requires a builder in
which the return placement is a coordinate decoupled
from the sign-balance radius (a source re-pose of the
L-20-4 kind, carried further than L-20-4's own
sharpening: not merely reducing |S′|(r_m) by saturation
but giving the return an independent placement the
chain can actuate in time). Whether to commission
that builder is the parent's call; this phase charges
no successor and re-poses nothing. The register item
W-21-1 stands OPEN, decided neither way, with its
blocking fact on the record. Nothing here touches
617/625/674 Arm B (their verdicts stand in their
categories), L-20-3/L-20-4 (static, still posed behind
their firing conditions), or 684's F3.

## SOURCES

- results/p1337_registration.md; phase1336/results/
  p1336_memo.md §1, §5; NEW_PHYSICS_LEDGER.md entry
  1696 (W-21-1 as posed).
- phase684/work/p684_lib.py (SegregatedShift16P source
  chain); phase684/results/p684_verdict.json
  (best_round_vec); phase684/results/
  p684_ecs3_failure.json (EC-A's comparison target);
  phase684/results/p684_memo.md (return window
  [r_m, r_m + Δ]).
- phase686/results/p686_ftl_successor_scoping.md
  §5.2, §5.3 (return = F's decay from its peak at r_m;
  F extremised at r_m by the chain's form).
- This phase: results/p1337_probe.json,
  results/p1337_eca.json,
  results/p1337_entry_controls.json,
  results/p1337_spend.jsonl.

DESK: NO DATA CONTACT
