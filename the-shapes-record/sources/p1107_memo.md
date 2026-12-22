# PHASE 1107 — MEMO: THE WIDER CARRIER FAMILY (stage-0 kill-test)

**VERDICT: N2 — the conserved signature persists in the wider family.** The
best deciding true read moves floor_D from −3.4616015095535164e-06 to
−3.4311416138355643e-06 — a ×1.0089 movement, the plateau rate — at held
amplitude with 0 undefined legs. The ×1.25 materiality bar (−2.7692812076428133e-06)
was never approached: in 780 design evaluations no state even reached the
checkpoint band. The rotation record shows why: in the wider family, as in
the old one, every gain at a cell group is paid at another. The plateau is
deeper than the carrier genus at this base; the zone's local record is
complete, and the continuum-first design (phase 1108, charged in the same
ledger entry) is the line.

## What was asked

Charged in ledger entry 2181, on Rakshit's direction ("Do what's best that
keep physics constraints that we have made"). 1102/1106 decided the
ZONE-G plateau of the certificate-in-loop campaign (1099: floor_D
−3.4616015095535164e-06) is structural in the five-jet j0-only carrier
family: gains at one cell group are paid by another — a conserved-quantity
signature — and re-weighting the rows only rotates the binding address.
This phase kill-tested a RICHER carrier family: can it gain at a cell
group without paying at another — floor_D past the ×1.25 bar at held
amplitude (sampled_D ≥ 1e-08 at cells 4/5) with 0 undefined legs, on a
true read? Caps 3,000 screens + 1,200 refined. All physics constraints
stood unchanged and are named on the registration's face (no-exotic
standard; EPS = 1e-06; the extended form; the continuum discipline
F = 1e-08 via that_mp987; D3n sign and definedness on the mp route; the
claim gate). The family (registration: THE FAMILY): three trains in the
lineage write atom — train A (the inherited train, coordinates relative
to the start train), train B (BROAD: same centres, twice the width —
aimed at conserved term T2, the level↔variation lock), train O (OFFSET:
centres shifted by half the lattice spacing, onto the stencil's own
radial lattice — aimed at T1, the intra-stencil radial variation's
addressability) — 216 coordinates, full jets j0/j1/j2, with the omission
rule (an all-zero B/O write is omitted, so the zero state IS the start
state). The pose was 1102's row set verbatim (313 rows, two-sided band,
surrogate-B rows in-loop); only the family changed.

## Entry controls (all REPRODUCTION class, diff 0.0, all PASS)

- EC-A: joint-bank JSON round-trip identical; the enriched family's zero
  state is parsed-JSON identical to the start spec through 1102's path
  (the omission rule verified); dv107 / dv1733 / dv6 shapes (72,) each.
- EC-START: the start state (1099's best AMP-true, gidx 1733) reproduced
  through that_mp987 — 47 fields compared, 0 nonzero diffs (floor_D
  −3.4616015095535164e-06, floor_proper −0.9321581762026733, 0 undefined).
- EC-1106: 1106's deciding read of the gidx-6 re-aimed state reproduced —
  47 fields, 0 nonzero diffs, including floor_proper = −inf and the
  record's own undefined count (2: the m legs at cells 4/5, whose B reads
  +inf; compared by equality, per the registration).
- EC-F: 16 foreign phases' spend files unchanged; own advance exactly
  {0 audits, 0 screens, 366 refined, 0 f64 points} (the two reads).

## Stage A — anatomy and premise probes (steering strength)

At the start state (surrogate): floor_D −3.4611742527519965e-06 (the
surrogate tracks the true read to 4.3e-10, inside the lineage band),
floor_proper −0.9321672691574171. The B decomposition confirms 1102's
anatomy on this base: SAFETY·tay binding at all 10 cells on the D leg,
radial share of tay 0.930–0.992 zone-wide (0.991 at cells 4/5); the band
cap is not touching (touched-set D3n max 4.3835607350699926e-07 < 1e-06).
The frozen scale table came out IDENTICAL to 1102's (313 scales, 0
diffs; FM bars and MG refs equal) — recorded; the fresh table governed.

Premise probes (per unit amplitude, Δ at cells 4/5, from dv = 0):
- P-A (train A, uniform j0 σ): Δsampled −7.93e-07, ΔB +0.0140 — the old
  train's uniform motion spends level and buys B.
- P-B (train B, uniform j0 σ): Δsampled +2.10e-08 (the only positive
  level response of the three), ΔB +0.00676 — exchange ratio
  |ΔB|/Δsampled ≈ 3.22e+05. The broad train responds in level where the
  narrow train cannot, but at this direction the floor still loses
  (Δsampled − ΔB < 0): the width change softens the lock, it does not
  break it at the uniform direction.
- P-O (train O, centre write at r = 2.655, j0 σ): Δsampled −7.55e-07,
  ΔB +0.0105 — the offset centre write hurts at positive amplitude.

## Stage B — the pose (780 evaluations, exact f64 merits)

Block 1 (S1–S5, the enrichment's coordinates) completed all five sweeps
in 715 evaluations; the checkpoint stage was VACUOUS (no state reached
the surrogate bar; recorded, not a failure). Block 2 (S6 A-J0, then
S7/S8) stopped at the registered MAXEVAL of 780 total evaluations, part
way through S6 — the budget operating as registered; S7/S8 were not
reached (a scope note, not an incident: the enrichment's own coordinates
had the full registered run in block 1, and block 2's question — whether
the inherited coordinates add anything — was already being answered by
S6's partial run: nothing it found displaced the block-1 best).
Incumbent merit 9.7490 → 7.8384. The best surrogate floor_D among
AMP-true non-start states in all 780 evaluations was set at gidx 15 —
an early train-B uniform-j0 probe — at −3.4311799839948323e-06, and was
never beaten. The incumbent path itself spent floor_D down to
−6.80e-06 (surrogate) healing outer rows: the merit's cheapest
reductions at the plateau are never at the centre.

## Deciding reads (true route, that_mp987)

| state | floor_D | sampled_D 4/5 | B_D 4/5 | floor_proper | undef | DEFINED | AMP | MAT1107 |
|---|---|---|---|---|---|---|---|---|
| start (1099 gidx 1733, EC-START) | −3.4616015095535164e-06 | 8.206836295635186e-08 | 3.541201e-06 | −0.9321581762026733 | 0 | ✓ | ✓ | ✗ |
| gidx 15 (best surr floor_D) | **−3.4311416138355643e-06** | 8.288180085242753e-08 | 3.5140234146879917e-06 | −0.9319245670617177 | 0 | ✓ | ✓ | ✗ |
| gidx 422 (best surr floor_P) | −1.800910550229476e-05 | 1.744643037338212e-07 | 1.8183569806028582e-05 | −0.5748701314966412 | 0 | ✓ | ✓ | ✗ |
| gidx 772 (final incumbent) | −6.799746372919107e-06 | 1.7444050717865315e-07 | 6.97418688009776e-06 | −0.9708830150655421 | 0 | ✓ | ✓ | ✗ |

The best read improves floor_D by +3.05e-08 (×1.0089 of the deficit) —
the plateau rate (1102's re-aim moved ×1.028). It is 6.62e-07 short of
the bar. The floor_P read is the conserved signature in a single row:
the m side's best gain (floor_proper −0.932 → −0.575) was bought by
spending the D side fivefold (floor_D −1.80e-05, B_D ×5.2).

## The rotation record (from the design log; full record in p1107_reads.json)

R-best (the zone-minimum's improving path, 4 steps): every step that
gained at a group paid at another — gidx 2 gains cells36/27/18, pays
cells45 (−1.44e-07); gidx 5 gains cells45 (+2.86e-07), pays cells36/27/18;
gidx 11 pays cells45, gains cells36/27/18; gidx 15 (the best state) gains
cells36/27, pays cells45 (−7.3e-08). Net over the whole path: +3.0e-08.
R-inc (the incumbent path, 86 steps) shows the same exchange at larger
amplitude throughout: e.g. gidx 189 pays cells45 −1.26e-06 against gains
cells36 +7.28e-07 / cells27 +4.89e-07; gidx 341 gains cells45 +6.31e-07
paid by cells36 −4.54e-07 / cells27 −1.84e-07. No step in either record
gains at a group without paying at another beyond the ±5e-09 flat band.
The wider family rotates the payment exactly as the old family did.

## Verdict reasoning

N1 fails on its deciding clause: no true read meets MAT1107 (the best is
×1.0089 against the ×1.25 bar), with DEFINED and AMP met everywhere —
the failure is pure plateau, not definedness or amplitude loss. N2's
terms are met on both of its stated grounds: the best true read's
movement is at the plateau rate, AND the rotation record shows gains
paid for group-by-group across 780 evaluations in a family that
genuinely changed the registered conserved terms (train B's width
halved the stencil argument; train O put centres on the stencil
lattice; the premise probes measured the changed responses). The
plateau is therefore deeper than the carrier genus at this base — it is
not a property of the five-jet j0-only family, of the bump width, or of
the centre lattice. Per the charge, the zone's local record is complete:
1084's bank (floors, no amplitude) and 1099's best (amplitude,
floor_D −3.46e-06) remain the two standing records, and no state at the
zone holds both. The continuum-first design at zone scale (phase 1108)
is the line; nothing in this phase's record prices a wider-family
campaign, and none is recommended.

## Incidents

- I-1107-1 (monitoring only, no phase impact): during stage 0, the
  coordinator's wait-loop shell was SIGTERM'd (service restart) and the
  /tmp console log was lost. The stage-0 process itself completed and
  banked its record (p1107_stage0.json, all controls pass; spend advance
  exactly as registered). No spend, record or verdict is affected; later
  stages logged into the phase's own results directory.
- I-1107-2 (machinery fix, before any deciding read): the first draft of
  the checkpoint/reads clause vector counted a leg as undefined only
  when its sampled or B was None; 1106's record shows the deciding
  route also counts B = +inf legs as undefined (its own
  n_undefined_cell_legs = 2). The DEFINED clause in p1107_checkpoint.py
  and p1107_reads.py was corrected to read the true read's own
  n_undefined_cell_legs before the checkpoint and reads stages ran.
  EC-1106 was unaffected (its compared fields included the record's own
  count, and the B values compared by equality). All three deciding
  reads report 0 undefined under the corrected clause.

## Spend

| unit | spent | cap |
|---|---|---|
| audits | 0 | — |
| screens | 2,870 | 3,000 |
| refined | 915 | 1,200 |
| f64 points (internal budget) | 286,944 | 300,000 |

Stage split: entry controls 366 refined; anatomy 15 screens (4
evaluations); design 780 evaluations (2,855 screens); checkpoint 0;
reads 549 refined (3 reads). No guard stop fired in any stage; block 2
ended on the registered MAXEVAL. 1084's bank stands untouched; nothing
was banked by this phase (no N1 read).

## Files

- p1107_registration.md — the charge, the family, the conserved terms,
  the bars and their extremes check.
- p1107_stage0.json — entry controls.
- p1107_anatomy.json (+ p1107_scales.json in work/) — stage A.
- p1107_design_log.jsonl, p1107_design_state.json (work/) — stage B.
- p1107_checkpoint.json — the vacuous checkpoint.
- p1107_reads.json — deciding reads, clauses, rotation record, verdict.
- p1107_verdict.md — the verdict sheet.
