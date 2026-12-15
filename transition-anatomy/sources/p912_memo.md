# Phase 912 — THE JOINT FIT AND THE ADAPTIVE REFINEMENT

**Verdict: R2 — THE FLOOR FALLS FURTHER.**

The deviation floor of the bump carrier fell from
910's 7.473722801497352e-05 to **6.19341704628533e-05**
(the E2 enriched family, 792,801 DOF; coefficients
banked at `results/p912_coef_stageE2_best.npz`).
The R1 bar (max deviation ≤ 3.0e-05) was not reached,
so the carrier does not realise under the registered
standard. But the audit leg moved decisively: BOTH
audited endpoints of this phase are fully ADMISSIBLE
under 847's realised audit (846's form) — Stage D's
joint fit closed the single failing grid face at the
old floor, and Stage E's best field passes the whole
audit as it stands. On W8c, exactly one leg now
stands: the deviation number itself.

DESK: NO DATA CONTACT.

## Entry controls (all PASS at diff 0.0)

Record: `results/p912_ec.json`.

- EC-912-a — 846's audit through 846's own path:
  delta_set_max 1.8464029986310550e-04, set_sec_min
  3.8959143919193001e-05, Type-I 1.0 — diff 0.0.
- EC-912-b — 910's Stage B best field through 896's
  path: dev_max 7.473722801497352e-05, dev_rms
  2.136332761252685e-05 — diff 0.0.
- EC-912-c — audit_realised on the Stage B field
  reproduces 910's banked record at diff 0.0 on
  every deciding scalar (admissible False;
  set_sec_min +2.6744963345238636e-06; closes_t0
  True; grid worst_sec −1.2369888084705957e-08 at
  r = 10.121951219512194, t = 2.7210589164957724;
  closes_every_instant False).
- EC-912-d — the copied bump builder's jets are
  array_equal to 896's (max_abs_diff 0.0).

## Stage D — the joint fit (SS3 + Amendment A-912-1)

The registered GN form ran first (rounds 0–1,
`results/p912_stageD.json`) and STALLED, measured:
at every λ rung every trial step was cap-blocked
(trial dev_max 1.97e-04–2.31e-04 against the floor
cap) or cost-rejected; both rounds' audits re-read
the seed field unchanged. Two diagnostics
(instruments, not deciding reads) found the
anatomy: the augmented operator is adjoint-exact
(rel diff 8.6e-16 — no implementation error); all
257 active faces sit at ONE point (index 86, the
innermost radius — the assembled field's single
non-Type-I point, its margins sampled-filled at
every instant); the hinge's linear radius there is
~1e-07 in tensor units while the LSQR-40 step moves
the tensor ~1e-03, so the step degrades the margin
monotonically at every registered quartering. The
face is closable in principle — an exact local
correction putting point 86's carrier tensor on
the demand's lifts its grid joint margin to
+4.35e-05 — but the naive least-norm realisation
spills onto neighbouring points (dev 1.1585e-04,
over cap).

Amendment A-912-1 (filed in the registration
BEFORE the amended computation) replaced only the
step generator: an equality-constrained
least-squares solve in the local coefficient
subspace (192 coefficients, 11 neighbourhood
points), minimising the neighbourhood spill
subject to the point's comps moving a fraction α
of the way to the demand's. Accepted at α = 0.25,
first outer iteration: dev_max unchanged at the
cap (the global max sits at r = 19.39, untouched),
point 86's all-instant grid joint margin
+1.0887539652982192e-05, full scan clean.

Deciding audit of the Stage D endpoint
(`results/p912_audit_stageD_r2.json`; coefficients
`results/p912_coef_stageD2_best.npz`):

- **admissible TRUE**; delta_set_max
  1.9414506779241917e-04 (inside the 3.0e-04 cap);
  set_sec_min +1.2374781063051476e-05; set_dec_min
  +1.2374781063051476e-05; Type-I fraction 1.0
  (the correction also made point 86 Type-I at
  t = 0); closes_t0 True; grid worst_sec =
  worst_dec = worst_nec = +1.0663556888325929e-05;
  **closes_every_instant True**.

The grid face that 910 left failing by
−1.24e-08 is closed, at the same deviation floor,
by a stationary carrier change alone.

## Stage E — adaptive band refinement (SS4)

- **E1** (base h = 0.5 + h = 0.25 on 82,040 band
  nodes, plateau 13.5–17.0 + shoulder ≥ 18.9;
  492,669 DOF): warm start reproduced the floor at
  diff 0.0. L2 fit → dev_max
  7.131899245504147e-05 / RMS 1.6906904357213757e-05;
  above-bar points 3,217 → 520. The IRLS ladder
  (q = 2, 4, 8, 16; the stall rule stopped it
  before 32) improved NOTHING — best = the L2
  endpoint.
- **E2** (E1 + h = 0.125 on 100,044 core-band
  nodes, 14.0–16.5 + ≥ 19.0; 792,801 DOF): warm
  start diff 0.0. L2 fit → **dev_max
  6.19341704628533e-05 / RMS
  1.3597896466634638e-05**; above-bar points 279.
  The ladder again improved nothing; best = the
  L2 endpoint.

Anatomy of the new floor: every gain came from
the L2 fits; the IRLS ladder is measured dead on
this family at both enrichments (eight substages,
zero improvement — the weighted steps spill,
exactly 910's Stage A disease). The argmax
migrated inward as each band was enriched —
shoulder (seed) → plateau (E1) → the INNER radii
(E2's worst five radii are 10.12–11.10, argmax
r = 10.609756097560975, dev 6.19e-05; only 8
points remain above 5e-05) — a region no
enrichment band covered. The resolution trend on
the max is flattening (1.44×, 1.05×, 1.15× per
tier) while RMS falls steadily: the remaining
tail is localised, not global.

## The audit ladder (SS5)

No endpoint reached dev ≤ 3.0e-05, so the R1
ladder's joint-fit re-run did not fire. The best
field overall received its realised-audit read
(`results/p912_audit_stageE2_best.json`):

- **admissible TRUE**; delta_set_max
  1.835851698954247e-04; set_sec_min
  +4.087102713024938e-06; set_dec_min
  +1.39898225663056e-07 (point 86's sampled DEC —
  the same address as 910's grid face, now
  positive at t = 0 as well); Type-I fraction
  0.9998494429388738; closes_t0 True; grid
  worst_sec +2.1728218208499168e-07, worst_dec
  +1.3062888886623255e-07; **closes_every_instant
  True**.

## Incidents

- **I-912-1** — the registered GN step generator
  stalled (above). Disposition: Amendment A-912-1,
  filed before any amended computation; the
  problem statement, caps, acceptance reads and
  the deciding audit were unchanged.
- **I-912-2** — a VM/service restart killed
  Stage E mid-ladder (after the q = 4 substage
  was banked). Recovery was from the banks per
  the line's discipline: the spend counter was
  reconciled to the ladder's banked record
  (4,036 screens; the on-disk spend file was
  stale at 3,043), and the ladder's `_best`
  checkpoint — never written, because no substage
  had improved on the seed — was banked from the
  L2 endpoint the record names as best. No
  deciding read was affected: the resumed run's
  E1 final read reproduces the L2 endpoint's
  deviation exactly.

## Spend

6 audits / 7,676 screens / 6 refined, against
caps 15 / 20,000 / 20. All deciding reads
float64 exact; all entry controls diff 0.0.

## What this decides, and the posed successor

W8c's audit leg is closed at two deviation levels
(7.47e-05 with the joint fit's help; 6.19e-05
unaided). The realisation question is now a
single number: max deviation ≤ 3.0e-05 for a
field whose audit already closes. Posed
successor (not charged here): (i) an inner-band
tier (r ≈ 10.1–13.5) — the bands have chased the
argmax inward tier by tier, and the inner radii
are the last unenriched region; (ii) an
active-set exact minimax in place of the IRLS
ladder, whose spill failure is now measured on
three families; the A-912-1 local exact solve is
the proven step generator for margin-constrained
steps and can be pointed at the deviation active
set (279 points). Reopening condition for R1 is
unchanged: any endpoint at dev ≤ 3.0e-05 runs
the full ladder, both legs.
