# Phase 1154 — The Fringe Campaign

**VERDICT: C2 PARTIAL. Exactly one of stages 1/2 fails —
stage 2, the interval check. Stages 1, 3 and 4 pass.
The 1153 repair holds across the fringe's β range and
under the member's own audit, and its hairlines are
bought to depth; but the window BETWEEN the lattice
radii is non-Type-I on the bare member itself, and one
write flank breaks a margin inside its own support.**

Charged at ledger entry 2245 on 1153's G1 PASS.
Registration: `phase1154/results/p1154_registration.md`
(written before any phase-1154 spend; construction
order EC → 3 → 1 → 2 → 4 stated on its face so every
stage read the final write set; VM-serial election
stated — the pool tree lacks this lineage's
directories). Spend: **{20 audits / 25,458 screens /
4,836 refined}** against caps **{200 / 200,000 /
20,000}** — inside on every axis; no guard stopped or
was softened; no pickle anywhere.

---

## 1. Entry controls — all pass at diff 0.0

EC-A (1153's β = 1.045 acceptance table, repaired
member with 1153's writes) and EC-B (1152's bare
β = 1.045 table), each at the registered sample of
4 radii × 26 directions: **0 mismatches on every
recorded field** (p1154_entry_controls.json). EC-C,
stage 4's first tranche: the bare member's recount at
both scopes reproduces 982's banked stage-6 per-radius
rows (n_bad and min_margins_f64, 1,627 radii × 2
scopes) at **diff 0.0** — the recount path is verified
and the registered reproduction noise of exactly 0.0
is confirmed by read, not assumed.

## 2. Stage 3 — hairline depth: PASS, no weaknesses

The DE instrument (1153's fallback form, depth
objective; the LP path not used, per 1153 §3's anatomy
as registered) improved all five sub-target radii on
true f64 reads, and the deciding mp acceptance table
at β = 1.045 (p1154_acceptance_beta_1.045.json)
confirms every one:

| radius | min D3n, 1153 set | min D3n, final set |
|---|---|---|
| 24.2486185899 | +6.69e-16 | **+4.63e-09** |
| 24.2456185899 | +1.40e-14 | **+3.76e-09** |
| 24.2186185899 | +2.27e-14 | **+1.14e-09** |
| 24.2246185899 | +7.28e-14 | **+3.28e-09** |
| 24.2546185899 | +2.38e-13 | **+3.09e-09** |

The target — min D3n ≥ +1e-11 at **every** fringe
radius — is met: the shallowest fringe radius in the
final set is 24.2516185899 at +1.385e-11. **No named
weaknesses.** Guards held: (a) worst defined margin in
the acceptance table +1.06e-07, nothing negative;
(b) edge + clean radii reproduce their bare values at
diff 0.0 on every field. No radius regressed against
1153's table (all non-target radii reproduce it
exactly), so the registered repair iteration never
fired. The final set (76 writes, 5 perts amended) is
banked at p1154_writes.json.

## 3. Stage 1 — β coverage: PASS

Full window tables on the final repaired member at
β ∈ {1.02, 1.03, 1.06, 1.08} (mp, dps 30):

- **Fringe radii: 0 negative-D3n directions at all 19
  radii at all four β.** The repair is not a
  single-β tuning; it holds across and beyond the
  fringe's range (the onset at r\* was β ≈ 1.017–
  1.022; the tables span 1.02–1.08).
- **No defined margin negative anywhere in any
  table** — fringe worst defined margin declines
  with β (+4.27e-07 at 1.02 → +1.47e-07 at 1.08,
  attaining at 24.2486185899) but never crosses.
- Edge radii (reported, not barred): unchanged,
  21–26 negative dirs at every β — the β-persistent
  edge disease, untouched by design.
- Clean radii: Type-I at 1.02/1.03; at 1.06 they pick
  up 4 negative dirs each and at 1.08, 6 — with all
  defined margins positive. Attribution reads
  (p1154_stage1_attribution.json) show the **bare
  member reads bit-identical at those radii**
  (diff 0.0, both β): this is the member's own
  fringe spreading past the window's fringe block as
  β grows — not write-caused (the writes' supports
  end 0.0026 short of those radii), and outside the
  bar's fringe-class Type-I clause. It is recorded
  here as anatomy: the fringe's territory grows with
  β, and at β ≳ 1.06 it reaches radii this campaign
  never targeted.

## 4. Stage 2 — the interval check: FAIL

The 24 lattice midpoints at β = 1.045, read on the
repaired member (barred) and the bare member
(anatomy), p1154_offsets_beta_1.045.json. The failure
has two anatomically distinct parts:

**(A) The member's fringe lives in the intervals.**
19 of the 21 non-excused offsets are non-Type-I on
the repaired member — 2–4 negative directions each,
D3n −1.3e-15…−6.2e-14, every defined margin positive
(+2.0e-07…+1.3e-06): the same hairline character as
the bare lattice fringe had. And at 23 of 24 offsets
the repaired and bare reads are **bit-identical**:
the writes change nothing between the centres (their
±0.0002 supports reach none of those points). The
member's field is non-Type-I *between* the radii
1153 repaired, exactly as it was *at* them. This is
the programme's central lesson — point-solved,
interval-broken, the Gate-69 comb's character —
measured directly inside the window at deciding
strength, on the bare member, for the first time.
Centre writes treat the fringe's lattice shadow; the
fringe itself is a continuum phenomenon in this
window. (The 3 excused edge-interior offsets are
full-strength non-Type-I on both members, D3n to
−3.5e+02 — the edge disease also extends between
its radii. One offset, 24.2591185899, is Type-I on
both.)

**(B) One write flank breaks a margin inside its own
support.** Offset 24.25480929495 is the single
midpoint that falls inside a write support (0.00019
from both 24.2546185899 and 24.255, whose centres are
only 0.00097 apart). There the repaired member is
Type-I at all 26 directions (D3n +3.146) but carries
**SEC margin −21.82 at every direction**
(NEC/WEC/DEC −1.97), where the bare member reads
+7.30e-07. A targeted read on **1153's original
write set** at the same point
(p1154_stage2_flank_anatomy.json) gives worst defined
margin **−6.36**: the flank break is native to the
1153 set — its acceptance read lattice radii only,
so no earlier phase could have seen it — and this
phase's stage-3 depth purchase at 24.2546185899
deepened it ~3.4×. The depth was bought at the
centre, against a guard that watched the centres;
the flank paid. This is the 1147/1148 flank anatomy
recurring at one address, now inside the fringe
write family itself.

Stage 2 therefore fails on both its clauses: the
Type-I clause (19 non-excused offsets) and the
margin clause (one in-support offset at −21.82).

## 5. Stage 4 — the member re-audit: PASS

965's uniform recount form (p980_lib.
exact_at_radius980, the body 982's stage 6 ran) over
the 905 extended set (1,627 radii) at all seven
defended rungs, bare and repaired
(p1154_recount.json, banked rung by rung):

- **Totals: 0 decided-bad at every rung, both
  members** — gate and beta1 reproduce 982's banked
  0/0 exactly; no radius's n_bad differs anywhere.
- **Class-(ii) keys: no decrease.** The per-rung,
  per-EC-key global min margins are identical
  (0.0, vacuum attainment) bare vs repaired at all
  seven rungs.
- The only changes anywhere in the audit set are
  margin **increases** at exactly 3 sample radii per
  rung — the fringe centres that coincide with
  extended-set radii (incl. 24.2156185899,
  24.2406185899) — 12 key-values per rung, all
  increases. Zero mp adjudications fired on either
  member (no radius flagged at any rung).

The absolute guard does not trip. The writes are
invisible to the member's registered defence except
where they improve it.

## 6. The verdict and the priced repair

Stages 1, 3, 4 pass; stage 2 fails; exactly one of
stages 1/2 fails → **C2 PARTIAL** (registration §9,
charge entry 2245). The repaired member does **not**
bank as the standing member's successor candidate —
that consequence belongs to C1. The final write set
is banked as this campaign's record.

**The repair iteration the failure implies, priced
from this campaign's measured rates** (DE ≈ 531
screens/radius; one window table = 650 refined; one
offset table = 624 refined):

- *Kill-form (β = 1.045 only):* DE searches centred
  at the 19 bad non-excused offsets (≈ 10,100
  screens); joint re-solves at the 3 tight clusters
  whose supports overlap centres/offsets — with the
  in-support points inside the acceptance set this
  time (≈ 3,300 screens); verification = lattice +
  offset tables at β = 1.045 (≈ 1,274 refined).
  Total ≈ **{2 audits / 13,400 screens / 1,300
  refined}**.
- *Full form:* the kill-form plus lattice + offset
  coverage tables at β ∈ {1.02, 1.03, 1.06, 1.08}
  (≈ 5,100 refined), a quarter-point interval check
  (48 points ≈ 1,248 refined), and a full recount
  re-run (22,778 screens, 14 audits). Total ≈
  **{18 audits / 36,200 screens / 7,600 refined}**.
- *Named, not priced:* interval-spanning write
  widths (w ~ 0.0016) are a different family, not a
  dial on this one (1148's lesson); they would need
  their own kill-test. And any finite offset family
  leaves a finer grain unmeasured — the repair
  treats the midpoint grain and reads quarter-points
  as its own interval check; a continuum certificate
  for the window is a different instrument, not a
  bigger table.

## 7. Incidents

- **I-1154-1 (service restarts, twice).** A service
  restart killed the stage-4 recount process during
  the bare β = 0.0 rung and again during the repaired
  β = 0.9 rung. It resumed from banked rows both
  times; charged-but-unbanked radii were re-charged
  on resume (over-count ≤ 25 screens in total, the
  conservative direction; the spend file is the
  account of record). No deciding read was lost or
  duplicated — EC-C's diff-0.0 pass at both scopes,
  computed after the first restart, post-verifies
  the resume's integrity.
- **I-1154-2 (banking cadence patch).** Per-radius
  full-record dumps made the recount I/O-bound
  (~1 radius/s and worsening as the record grew past
  ~13,000 rows). The coordinator stopped the process
  (confirmed stopped), patched the dump cadence to
  tranches of 25 radii — still inside the
  registration's rung-by-rung banking floor — and
  relaunched; pace recovered to ~3 radii/s. No bar,
  read, or record format changed; the patch is
  commented in p1154_recount.py.
- **I-1154-3 (inherited RuntimeWarning).** The
  phase752 log warning appears throughout, as in
  every phase of this lineage; the diff-0.0 entry
  controls are the standing evidence it touches no
  deciding read.

## 8. Records

- Registration: `p1154_registration.md`
- Entry controls: `p1154_entry_controls.json`
  (EC-A/EC-B pass diff 0.0; EC-C inside
  `p1154_recount.json`, pass diff 0.0 both scopes)
- Stage 3: `p1154_stage3_search.json`,
  `p1154_writes.json` (final set),
  `p1154_acceptance_beta_1.045.json`
- Stage 1: `p1154_table_beta_{1.02,1.03,1.06,1.08}.json`,
  `p1154_stage1_attribution.json`
- Stage 2: `p1154_offsets_beta_1.045.json`,
  `p1154_stage2_flank_anatomy.json`
- Stage 4: `p1154_recount.json` (totals 0/0 at all
  seven rungs, both members; guard clean)
- Verdict: `p1154_verdict.json` — **C2 PARTIAL**
- Spend (append-only): `p1154_spend.jsonl` — final
  cumulative {20 audits / 25,458 screens / 4,836
  refined} vs caps {200 / 200,000 / 20,000}.
- The ledger was not touched by this phase.
