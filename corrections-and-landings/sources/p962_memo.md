# Phase 962 — THE HIGHER-D CONSTRUCTION — memo

**Verdict: D2 — THE JET PASS DOES NOT EXTEND TO A MEMBER.**
No member is banked. Build form p962-hd-dilaton (KK dilaton
sector: g_E = exp(2σ)·g_member, audited SET = the 4D
Einstein-frame total). The σ-unset cross-form control holds
(build962 with σ unset reproduces 943's terminal member
exactly, max diff 0.0), and every jet search in the campaign
was feasible — the failure is entirely in realisation and
composition, and it is anatomical, not marginal.

## The interruption and the recovery (on the face)

The original coordinator ended without a final report. When
the recovery opened (2026-12-16 ~03:0x UTC), the results
directory held the entry, stage-1 and stage-2 records
complete, stage 2b partial — and a detached process from the
original campaign was still running: it banked
`p962_stage2b.json` at 2026-12-16 03:14:45 UTC, about a
minute into the recovery session. The recovery then
(1) verified every banked record by direct read and by
re-running its entry controls through the same code path
that produced it, (2) resumed the campaign from the
verified state, and (3) landed this verdict. Verification
record: `p962_recovery.json`. No ledger append was made.

**Verification outcomes.** V1 (entry, EC1–EC6): PASS — state
recovery equal; σ-unset cross-form max diff 0.0; from-jets
max diff 0.0; adapted batch 1.73e-18; 954's HD jet
reproduced (min D3 +3.5589868290470505, worst margin
+0.002315965378159923); EC5/EC6 reproduced digit-identically
by a direct stage-0 re-run. One drift on the face:
`p962_stage0.py`'s settled-sums tail still unpacks 3-tuples
from `settled_table()` where the current lib returns
2-tuples — a leftover of the mid-campaign EC-962-7 uniform
adoption; the settled baseline is carried by stage 0b,
whose re-run PASSED (1,627 radii; gate 885 / β1 957; dust
band 629/697 over 45 radii). V2 (stage 1): PASS — realised
jet, Φ span and all six sampled span reads reproduced
(NaN-aware). V3 (stage 2): PASS — final zone read and all
three primary search verifies reproduced exactly.
V4 (stage 2b): VERIFIED with a sample addendum — the banked
zone read was computed on the stitched sample (30 doorway
radii) by a process started before the EC-962-7 lib update
reached it; on the shared radii the re-read reproduces it
exactly, and under the governing uniform sample the same
construction reads one additional bad radius
(lat 4.3156185899, §4 below). No banked record was void.

**Recovery repairs.** (a) `p962_stage3.py` read shelf
levels from a `shelf_meta` list the member state does not
carry; repaired to the state's (x1, x2, level) tuples —
band_right level 0.054987060766240214, cf level
0.06170069522063065, cross-checked against the lineage.
(b) Stage 3's own run, after this repair, banked band_right
rounds 0–2 and then crashed inside cf_17p4's DE search
(scipy RuntimeError, 2026-12-16 04:07 UTC); the recovery
continuation (`p962_recovery_continue.py`) re-ran cf_17p4
cleanly, threaded from the banked band_right spec.
(c) `p962_stage5.py` references `X.R_STAR`, which
`p962_lib` does not define (the constant is
L906.R_STAR = 4.5156185899); the floors assembly used it
from there. (d) Cap stewardship: the design stages' decided
reads consumed the refined budget (mp adjudication at
26 directions per bad radius); band_right was allowed to
finish its banked rounds, and band_left / deep were not
designed (see §6) so the cap was never breached. Final
spend: **audits 31/180, screens 4,717/85,000, refined
4,936/5,000**.

## 1. The lead global question — the span headline

Stage 1 realised 954's doorway jet (σ1 = −4.645,
σ2 = −59.86, host (dm1, da1, da2) = (+0.0585, −0.0196,
+59.96)) as one write per profile over the span
[4.26, 4.71]. The realised jet at R0 matches 954's jet.
**Φ over the span: min 0.2605817094659542 (at r = 4.4195),
max 1.251115665433089 (at 4.26) — inside the fiber band
[0.25, 4.0]. For the single write, Φ boundedness under a
strong fiber gradient HOLDS.** But the span read at β=1
totals 333 bad directions over 30 radii: the wide write
clears only its centre radii (mid 4.2906185899 and
irr 4.300973929 read 0 bad, doorway DEC margin
+0.0023129269882704584 at the centre) and fails across the
rest of its own span. As registered, the multi-write
construction was the doorway's deciding form — and on the
constructed member Φ leaves the band at both ends, with
both extremes inside the doorway span itself:
**Φ_min = 0.07568030784628355 at r = 4.2805,
Φ_max = 2.6482271621516014 at r = 4.2895** (F8, §5).

## 2. The doorway — value drift (the joint-realisability failure)

Both registered realisation methods ran. Stage 2
(diagonal, per-centre): all three primary searches
feasible (min D3(1.0) = +2.55 / +3.35 / +3.76); four zone
reads rotated the failing set without ever clearing it
simultaneously. Stage 2b (coupled cluster solve): all
five cluster searches feasible (min D3(1.0) +2.28 to
+12.14, worst margins +0.30 to +0.63), and the coupled
jet-correction drove the measured derivative-jet errors
to 1e-8 (cluster A) and 0.0143 (cluster B). The decided
zone read on the 2b construction: gate 26 (settled 126),
β1 76 (settled 130) on its banked sample; on the uniform
sample β1 97 (the extra radius is §4).

The searches control only DERIVATIVE jets. A write's value
at its own centre is zero by construction, but its
neighbours' tails set the jet VALUES at each target
radius, and the searches' perturbation model holds
σ = 0 at the solved radius. On the built 2b state the
measured values are: σ(4.29) = +0.4850400189416628
(Φ = 2.638), σ(4.2906185899) = +0.48220953406976796
(Φ = 2.623), σ(4.69) = +0.323570669964952,
σ(4.6906185899) = +0.32157833187317547,
σ(4.700973929) = −0.24776311983658278. The realised metric
at the very radii the jets were solved for is therefore
not the metric the searches verified: at β=1,
lat 4.29 and mid 4.2906185899 each read **25 of 26
directions genuinely bad** (mp-governed; the f64 deciding
form concurs: 25 bad dirs at pert = 0), while
irr 4.300973929 — where the tail sum happens to give
σ ≈ +0.0044 — reads clean. irr 4.700973929 reads 26 bad
at both scopes in EVERY construction (stage 2 all rounds,
stage 2b, and it sits inside the write supports' edge
region with settled 0): a standing guard break of the
doorway writes. F7 alone survives (§5): the doorway
threshold at R_STAR stays gone on the final construction.

## 3. The S-redesign zones — the ramp trade

band_right (redesign [15.84, 16.14] at shelf_br's level,
ramp 0.09): both primary searches feasible (min D3(1.0)
+17.97 / +0.82, worst margins +0.94 / +0.18); the diagonal
correction converged cleanly (15.35 → 2.39e-04). Round 0
cleared the plateau targets but left on-lattice 15.94 at
24 bad (β1); two re-solve rounds at 15.94 (both feasible
in model form) fixed it — **targets_clear = True at
round 2**. cf_17p4 (redesign [17.39, 17.69] at shelf_cf's
level): both searches feasible with the campaign's
strongest jet passes (min D3(1.0) +39.62 / +37.57, worst
margins +0.65 / +0.64), correction converged in two
rounds (5.4e-03 → 4.1e-07), **targets_clear = True at
round 0**.

But in each zone the redesign's own ramps are new
transition interiors, and nothing writes on them: each
zone reads **338 decided bad points at gate AND 338 at
β1 — 13 radii × 26** (the window's left and right ramp
radii plus the pair-irr addresses 15.950973929 /
16.050973929 resp. irr 17.500973929) — against 104
(band_right) and 52 (cf_17p4) settled points cleared at
the plateau. The redesigns move the zones' debt from the
plateau onto their own ramps and more than triple it.
Guard (a) fails wholesale in both zones.

## 4. The σ-spline tail face

On the 2b construction, lat 4.3156185899 — outside every
write support, clean on the host member (min margins
+2.03e-07) — reads **21 directions bad at β1**,
mp-governed: Type-I true, NEC/WEC/DEC +5.97e-07, but
**SEC = −4.39e-07**. The cause is representational: σ is
carried on a cubic spline over the grid, and the coupled
writes' σ″ spline tail at that radius is +6.357e-06,
against +5.2e-09 for the diagonal construction (which
reads clean there). The dilaton's curvature tail alone
breaks SEC at a radius no write touches.

## 5. Floors (E-962-7), on the final construction

Final construction: 36 writes + 2 S-redesigns
(spec: `p962_spec_working.json`; stage records
`p962_stage5.json` with provenance on its face).

- F1 (β=1 legality block): FAIL. f64 audit form over all
  1,627 radii: per-EC minima NEC −26,885.03,
  WEC −42,307.74, SEC −26,885.03, DEC −69,058.09;
  Type-I fraction 0.9793390383433407. The decided totals
  are also nonzero (F2).
- F2 (decided debt 0): FAIL. Assembled decided totals
  **gate 1,409 / β1 1,548** against the settled baseline
  885 / 957 — the construction is worse than its host.
  Zone split (gate/β1): doorway 26/97, band_right
  338/338, cf_17p4 338/338, band_left 78/78
  (settled-standing), dust band 629/697
  (settled-standing), cluster 0/0 (verified on the
  final construction), deep/oob 0/0.
- F3 (on-lattice debt 0): FAIL at β1 — lat 4.29 reads 25;
  4.69, 15.94, 16.04 read 0; 2.64 and 12.59 are
  settled-standing 0 (their zones were not designed;
  σ tails there measure exactly 0.0). Gate lattice
  total 0.
- F4 (Tier M > 0): FAIL. Tier M (f64 audit form)
  gate −62,005.18 / β1 −69,058.09. Shell clause
  (sampled NEC min, shell zones): gate −55,809.37 /
  β1 −101,899.25.
- F5/F6 (scripted weaker forms): FAIL with the block.
- **F7 (doorway threshold gone): PASS.** At
  R_STAR = 4.5156185899, β = 2.0, exact mp read on the
  final construction: Type-I (L2) true, DEC min
  (repaired) +4.897647256233822e-07, all margins
  positive (NEC/WEC/DEC +4.898e-07, SEC +3.877e-07).
- F8 (fiber faces): FAIL. Φ ∈ [0.0757, 2.6482] against
  [0.25, 4.0]; σ finite everywhere (Phi2 holds);
  support-edge values: |σ| max 0.4858, |σ′| max 35.22
  (spline/overlap values at write edges, quoted per
  guard (b)'s spirit).

Recount provenance: stage 5's scripted full recount
(1,627 radii × 2 scopes, mp-governed) could not complete
within the refined cap after the design stages' decided
reads; the totals above assemble the banked decided zone
reads with the settled-standing zones, and the doorway
reads carry over to the final construction EXACTLY —
the measured jet deltas (σ, σ1, σ2, a1, a2, m1, S1, S2)
between the final and stage-2b builders at all seven
doorway addresses are 0.00e+00, and the σ tails at every
band and band_left settled-bad radius are exactly 0.0.
Stage 5's f64 audit passes (block, Tier M, shell), F7
and F8 were run in full on the final construction.
Stage 6 (acceleration path) was not run: no member.

## 6. Not run, and why

band_left and deep design passes: not run — the refined
cap (4,936/5,000 spent) was consumed by the decided
reads of the zones that did run. Their settled counts
stand (band_left 78/78; the dust band 629/697 — the band
was in any case never a 962 design target beyond the
deep edge radii, and no registered stage writes on its
interior). Both remain chargeable under a fresh cap
allocation; nothing about their jet-level feasibility
is decided by this campaign either way.

## 7. What stands, and the reopening conditions

What stands: 954's separation is real at jet level in
this build form — every one of the campaign's searches
was feasible (doorway ×8 incl. re-solves, band_right
×2 + 2 re-solves, cf_17p4 ×2), several by wide margins,
and Φ boundedness holds for the isolated doorway write.
The class is not bounded by 962; the BUILD FORM's
realisation machinery is what failed, at four named
faces. Reopening conditions, one per face:
(i) value-aware realisation — the search must constrain
jet VALUES (σ at the target radii) jointly with the
derivative jets, which needs a build-form extension
admitting value-carrying σ profiles (a write's value at
its own centre is identically zero in the current bump
form, so value control today is only available
indirectly through neighbour tails);
(ii) ramp co-design — a redesign's ramp radii must enter
the target set with their own writes, or the redesign
window must be widened until its ramps land on
already-written addresses;
(iii) compact-support σ — evaluating σ analytically
(like the a/m/S profiles) instead of through the grid
spline removes the σ″-tail face outright;
(iv) a fresh cap allocation for the band_left and deep
design passes, whose jet-level feasibility is still
open.
