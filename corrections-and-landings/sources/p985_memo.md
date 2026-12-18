# Phase 985 — THE CONTINUUM DESIGN

Charge: ledger entry 2041 (Gate-69's reopening condition), certificate
amendment entry 2044 (Amendment 985-A), frame amendment entry 2055
(Amendment 985-B, incident I-993-1). Coordinator phase (recovery
coordination — see I-985-1); NO ledger append. DESK: NO DATA CONTACT.

## Verdict: D2 — THE FLOOR IS BOUNDED (in the registered build family)

**Binding zone: the doorway [4.2, 4.9].** No member banks. Stage 6
refused assembly in its registered form (`p985_stage6.json`:
"doorway did not carry; no assembly"). The registered floor
**F = 1.0e-08** (design target F_t = 5.0e-08 at anchors, adjudication
guard 2.0e-08) is not attainable at the doorway by any realization in
the registered build family (the p982 native-analytic bump family),
although — this is the anatomy that matters — **pointwise jets
attaining the floor exist at every sampled radius of both failing
clusters**. The floor is not pointwise-bounded; the family's
realization map is. Three realization forms were tried and failed
with three distinct, measured signatures, all of them *between* the
design points — the exact disease Gate-69 was convened to catch, now
measured at the design stage instead of the gate stage.

## The doorway anatomy

**The bare host nearly carries.** On the v4 local acceptance sample
(41,328 samples: off-lattice radii × DIRS_C × β ∈ {0, 0.1363, 1.0}
plus spot betas), the unmodified host (943's member, empty spec)
shows only **22 decided-bad points**, every one at θ = π, every one
inside two narrow clusters: **C1 [4.2695, 4.3105]** and
**C2 [4.6695, 4.698]**. The doorway's continuum debt is confined to
~0.07 of radius in two windows.

**Pointwise feasibility is established.** Continuation marches at
0.0025 spacing with value-pinned 11-key searches against the analytic
jets found a feasible jet (verified continuum margin ≥ F_t, Type-I
in all of DIRS_C at β ∈ {0, 0.1363, 1.0}) at **21/21 radii of C1**
(worst margin_C 1.427e-07 = 2.85× F_t; cores reach 1.36e2) and
**16/16 radii of C2** (worst 4.158e-07). A shrink pass (v4.1, see
I-985-6) re-based the targets on the near-background feasible branch
where the ray allowed it; the shrunk branch is feasible at every C1
radius banked.

**Realization form 1 — the v3 block solve** (`p985_zone.py`;
banked in `p985_design_doorway_v2record.json` and
`p985_zone_doorway_v3.log`): searched anchor jets pinned at rows by
the per-centre-width block solve (assembled residual
1.4474210274784127e-08). Acceptance: round 0 — 341 decided bad;
round 1 — **405 decided bad, 159 unadjudicated**. The rows are
pinned; the state fails *between* rows.

**Realization form 2 — the v4 LS bump fit** (`p985_local.py`):
isolated bumps at the failing clusters, coefficients by least
squares against the march's feasible field. The fit residuals at the
march radii themselves are **~120 in scaled units** — with ≤ 5 wide
centres the target field is out of the basis span — and the dense
trajectory verify *worsens with every added centre*: C1 raw targets
−11.17 → −17.47; C2 raw −7.68 → −41.74 → −9.29e6 → −5.25e4;
C1 shrunk targets −11.05 → −36.07 → −61.76 → −1.93e3 → −1.58e3
(all five attempts). Round 0 closed: carries False, no writes banked.

**Realization form 3 — the dense-narrow square solve**
(`p985_fitlab2.json`, on C1's banked shrunk targets): centres at
every march radius, widths at spacing scale (982's Tier-B
structure). The square solve hits the targets essentially exactly
(residual 3.1e-10) **only with coefficients up to θ_max = 7.68e6**,
and its trajectory verify is **−9.4e7**. Truncated solves
(rcond 1e-8/1e-6, θ ≤ 3.9) cannot fit the field at all (residual
120.0, verify −1.0e3…−1.1e5). The full-span fine-grid verify lies in
[−0.66, −0.09] for *every* variant tried. Reading: the feasible jet
field lives in the near-null space of the bump map — carrying it
exactly requires cancelling coefficients of order 1e6–1e7, whose
inter-centre oscillation destroys the continuum margins the design
exists to protect. This is 980's lesson at the floor's scale (a
narrow bump's interpolant does not carry its derivatives) and the
sibling of 984's stage-2 bound (narrow writes' flanks
continuum-catastrophic; wide writes cannot represent the field).

**The certificate never ran.** No zone reached certification; the
certificate refined governor stands untouched (0 / 15,500). The
sampled discipline alone decided every zone read taken.

**The other zones were not designed.** In the registered order,
band_right, cf_17p4, band_left and deep take backgrounds built on
the doorway's writes (the `dwy+…` / `dwy` background forms). With
the doorway not carrying, their designs are not posable as
registered, and stage 6 refuses the assembly without the doorway.
Their pointwise ceilings (the 985 probe) were never the binding
question and are not re-litigated here.

## Reopening (priced, not run)

A build form whose interpolant carries its jets by construction —
984's reopening (ii), with 993's cartography pricing it: centre
accuracy was never the problem (984 matched island centres to
2.6e-11); **amplitude and flank control are the price**. Or centre
densification to the comb spacing under such a form. Either is a
new charge, not a 985 repair: 985's registered realization forms
are decided at the doorway, and the failure rule's follow-up
experiments (the shrink re-basing, the dense-narrow scan) were run
and are banked above.

## Amendment 985-B (entry 2055, I-993-1) — application record

Applied mid-campaign, before any deciding read of the resumed
campaign was taken:

- **Deciding route re-pointed.** In `p985_lib.py`,
  `that_mp985` / `classify_mp985` / `exact_at_radius985` now read
  Type-I/D3 through phase 993's rebuilt TRUE adapted frame
  (`_frame_mp_true`, every leg normalised in the wrapped metric);
  the certificate's point read is `point_mp985tf` (true frame) in
  `p985_cert.py`. Lineage originals remain as `*_lineage`. Margin/
  SET reads through the lineage route stand per ruling (2); the
  true frame is identical at σ = 0, so σ = 0 decisions are
  continuous with the campaign's earlier ones.
- **Controls** (`p985_framecheck.json`, `p985_framecheck2.json`):
  FC-1 σ = 0 identity exact (That diff 0.0, Type-I agrees). FC-2 as
  first posed failed its bar (mp-vs-f64 margin gap 4.699e-08 at
  r = 4.2906185899); the isolation read shows true-vs-lineage
  margins agree there to 3.797e-14 (σ = 2.168e-19 — the gap is the
  f64 route's evaluation noise at the doorway jets, not the frame).
  FC-2b, the frame-free control: at a wrapped point the true
  frame's eigenvalue set equals the mixed tensor g⁻¹Tcov's to
  **0.0**, while the lineage frame's deviates by 1.796e-03. FC-3
  certificate point functions identical at σ = 0. FC-4: the bare
  host has σ = 0 at every local round-0 flagged radius.
- **Flag annex** (`p985_frame_flag_annex.json`): **957 deciding
  reads flagged** for phase 998's re-audit — 955 zone-form doorway
  adjudications (v2 record, rounds 0–2, on σ-carrying states,
  through `decided_point985`'s lineage frame) and 2 EC-A(iii)
  control rows at r = 4.29 (σ = −2.168e-19, flagged per the
  ruling's letter with the value on the record). The v3 rounds are
  flagged as a class (counts 341/53 and 405/159; their per-point
  addresses were overwritten with the v3 design record). **30
  reads checked-and-clear** (σ = 0 exactly, including all 22 local
  round-0 adjudications). Nothing flagged was re-decided in 985.

## Phase 996 information (entry 2056) — receipt record

Received and recorded, per the parent's instruction; **985's
registered acceptance was not changed**. An E2 tracker
(`p985_e2track.py`, 996's β = 0 spherical form and normalisation)
was built and validated against 996's banked headline exactly:
sup|R_σ| = 252100.0009 at r = 4.29135, sup ratio 0.9999999999, on
982's member. No zone carried, so no zone E2 records exist; as the
design-level indicator, the doorway march targets' σ″ content
peaks at |σ2| = 90 (the search box edge) — against the member's
realized write-core σ″ of 252,090 — banked in the march sidecars.
Any member a successor banks will face the equilibrium screen in
turn; the σ″ inventory machinery is in place for it.

## Incidents

- **I-985-1 (recovery).** The original coordinator ended without a
  final report. The parent verified the banked state from disk and
  this recovery coordination resumed from the banks. On arrival,
  the supposedly dead doorway march process (PID 9544) was in fact
  alive and banking; it later died of I-985-2's crash, not SIGTERM.
- **I-985-2 (fit crash, repaired).** `p985_local.py`'s fit() died
  with `LinAlgError: 3-dimensional array given` after cluster 1's
  first complete march: the unit-bump evaluation returns length-1
  arrays and the fit appended them unextracted. Repaired by scalar
  extraction; no design quantity changed; the deterministic march
  reproduced its banked margins digit-for-digit across the repair.
- **I-985-3 (restart losses, repaired).** VM restarts killed the
  doorway process three more times; the march held its state only
  in memory. Recovery repair: per-radius march sidecars keyed by an
  exact background-jet fingerprint, plus pre-acceptance writes
  banking. Resumes after the repair were exact (sidecar preloads
  reported in the run logs).
- **I-985-4 (fitlab crash).** The first fit lab died on a singular
  metric inside `margins_traj985` thrown by a wild fit variant;
  its completed rows stand in its log. The second lab guarded its
  trajectory reads (singular ⇒ −inf).
- **I-985-5 (frame amendment).** I-993-1 / entry 2055 landed
  mid-campaign; applied as Amendment 985-B above, with the flag
  annex owed to phase 998.
- **I-985-6 (shrink repair).** The v4 march's raw targets include
  overshoot jets (margins to 1.36e2 where 5e-8 is required). The
  v4.1 shrink re-based targets on the smallest feasible scaling of
  each found pert. It improved the target field's character (several
  radii re-based at 0.05–0.5×) but did not cure the realization
  bound — recorded so the repair is not re-tried blind.
- **Accounting note.** The E2 validation control evaluated jets3
  over a ~30k-radius atlas without point-charging through the
  phase's spend path (~300 screens equivalent). All deciding work
  is inside the mirrored totals below; the omission is immaterial
  against every cap and is recorded here rather than silently
  absorbed.

## Spend (consolidated; one append-only file, `p985_spend.jsonl`)

| axis | used | cap |
|---|---|---|
| audits | 0 | 200 |
| screens | 130,697 | 200,000 |
| refined | 2,712 | 20,000 |
| certificate governor (refined) | 0 | 15,500 |

Within caps on every axis. Per-stage files: s0 11/148, probe
9,092/0, mpcheck 8/288, zone_doorway 10,267/2,250, local_doorway
104,667/22, diag 3,277/0, fitlab 1,694/0, fitlab2 1,681/0,
framecheck 0/4 (screens/refined).

## Files

`p985_registration.json` (+ Amendment 985-A in
`work/p985_registration.md`), `p985_entry.json`, `p985_probe.json`,
`p985_mpcheck.json` (+ addendum), `p985_design_doorway_v2record.json`
(v2/v3 zone form), `p985_zone_doorway_v3.log`,
`p985_design_doorway.json` (v4 local form, round 0),
`p985_march_doorway_4.2645_4.3155.json` /
`p985_march_doorway_4.6645_4.7030.json` (march sidecars, raw +
v4.1-shrink targets and perts), `p985_fitlab.json` (log rows),
`p985_fitlab2.json` (+ `p985_fitlab2_winning.json` — absent, no
variant cleared), `p985_framecheck.json`, `p985_framecheck2.json`,
`p985_frame_flag_annex.json`, `p985_stage6.json` (assembly
refusal), `p985_spend.jsonl` + per-stage spend files,
`p985_verdict.json`, this memo. Machinery: `work/p985_lib.py`
(Amendment 985-B block at its tail), `work/p985_local.py` (fit
extraction repair, march banking, v4.1 shrink),
`work/p985_cert.py` (true-frame point read), `work/p985_zone.py`,
`work/p985_continuum.py`, `work/p985_stage6.py`,
`work/p985_stage7.py` (written, not run — no assembly),
`work/p985_fitlab.py`, `work/p985_fitlab2.py`,
`work/p985_framecheck.py`, `work/p985_framecheck2.py`,
`work/p985_flag_annex.py`, `work/p985_e2track.py`.

DESK: NO DATA CONTACT. NO ledger append.
