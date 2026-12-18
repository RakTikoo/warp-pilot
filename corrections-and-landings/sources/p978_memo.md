# Phase 978 — THE SPLINE-NATIVE MC BUILD — Memo

**VERDICT: D3 INCOMPLETE.** The spline-native build
form is built and validated end-to-end (every entry
control passes), but the doorway build is REJECTED at
builder acceptance: at 10 of the 17 dense-cluster
design radii the pointwise scans return no feasible
jet — they return box-edge jets — and Hermite
interpolation through those jets breaks the areal
cone across both clusters (min A −485.7 after the
full amendment budget). No accepted build exists, so
the decided/dense reads (stages 2–5) did not run.
Feasibility at the failing radii is NOT decided
absent — the failure is of the design-data scan form,
not a bound on the class (976's discipline).

DESK: NO DATA CONTACT.

## The dense-read headline

The dense read did not run — it is defined on the
built state, and the build was rejected at profile
level before any state existed to read. The seed's
dense baseline stands, re-verified this phase through
the new carrier's empty form (stage 0, EC-978-4) and
976's EC-976-2: at β = 1 the seed carries 441 bad
points over 17 radii in the two clusters
[4.2775, 4.3025] and [4.6775, 4.6900]; at β = 0 it is
clean. 976's localization of the MC debt (3 sample
radii + 2 dense clusters) stands, sharpened below.

## What was built (the form)

Build form **p978-spline-native-mc**
(`phase978/work/p978_lib.py`): the four profiles
(χ, δa, δm, δS) are carried directly as quintic
Hermite spline carriers — each knot's data IS the
12-component jet field at that design radius; the
equivalent scipy PPoly is derived in closed form.
No bump representation and no fit anywhere. The δS
carrier is identically zero (961's doorway targets
carry δS ≡ 0 exactly, verified). The audit form,
decision math, mp exact route (carrier-jet evaluation
substituted for bump-jet evaluation) and FD-form
reads are 961's, mirrored; the decision rule is 965's
uniform form. Spend accounting in ONE append-only
ledger (`p978_spend_ledger.jsonl`), mirrored after
every stage.

## Entry controls — ALL PASS (stage 0)

- **EC-978-3** (design targets): 961's 42 banked
  doorway targets reproduce through
  `p961_design.eval_candidates` at max score diff
  **0.0**, all feasible, min score 1.0070616118471705
  at r = 4.5406185899.
- **EC-978-1** (the carrier against 964's banked
  spec): the spec's realized 12-jets are reproduced
  at all 60 window radii at max scaled diff
  **8.88e-16** (bar 1e-9); the PPoly cross-check on a
  0.00125 grid agrees at ≤ 1.71e-13 scaled.
- **EC-978-2** (the exact route): (a) the f64
  delegation reproduces 961's banked D3 at diff
  **0.0**; (b) at the five EC-D radii the carrier's
  mp route, 961's bump mp route and the banked counts
  agree exactly — (26, 26, 26, 0, 0) — with identical
  bad-direction sets.
- **EC-978-4** (the FD-2 baseline): the empty carrier
  reproduces 961's banked recount over the window
  (3.95, 5.15) exactly at both scopes; doorway zone
  subtotals 74 (gate) / 78 (β1), matching the banked
  four-zones table.

**Incident A-978-1 (disclosed; registered as an
amendment in `p978_registration.md`):** EC-978-1
FAILED on stage 0's first run and caught a
coefficient bug in the new basis before any deciding
read used it — the second-derivative basis entry
H2[4] carried −36t where differentiation gives −24t,
in both the f64 and mp transcriptions (d2 read low by
12·t·a1_right/h at every interior point). Fixed; the
corrected basis was verified independently (finite
differences reproduce H1/H2 at noise level in both
transcriptions; all six knot conditions exact unit
vectors); stage 0 re-ran in full and passed. The
first run's spend (60 screens / 469 refined) stands
charged in the ledger.

## The design (stage 1)

66 knots: 4 zero-jet boundary knots (support
[4.03, 5.04] — both marginal radii 4.0156185899 and
5.0509739290 outside it, their jets the seed's by
construction), the 42 banked targets, 17
dense-cluster representatives, 3 amendment knots.

Cluster scans (961's stage-1 form; one registered
re-scan on failure): **feasible (score ≥ 1) at 7 of
17** — 4.2775, 4.29, 4.2925, 4.3025, 4.6775, 4.68 at
score 2.0; 4.69 at 1.168. **Infeasible at 10 of 17**,
even after the larger re-scan: cluster 1 —
4.28 (−46,432), 4.2825 (−138,277), 4.285 (−54,839),
4.2875 (−15,365), 4.295 (−35,491), 4.2975 (−137,558),
4.3 (−271,771); cluster 2 — 4.6825 (−16,026,861),
4.685 (−5,142,391), 4.6875 (−27,931,373). The three
amendment radii (4.68875, 4.29125, 4.28875) all
scanned feasible at 2.0 — feasibility in r is jagged
at the 0.00125 scale inside both clusters.

Cross-checks on the record: at 4.6875 (976's
near-vacuum pit) this phase's scan fails at
−2.79e7, the same wall 976's independent continuation
scan hit (−2.79e7) — the one radius where two scan
forms agree on failure. At several cluster-1 radii
the forms disagree (976's continuation reached 2.0 at
radii adjacent to this phase's failures), so
feasibility there is scan-form-dependent and NOT
decided.

## The build — REJECTED at acceptance (E-978-5)

The infeasible knots' returned jets sit at the scan
box edges (c1 at the 3.0 edge, c2 at ±45, cv at the
0.8 edge at the pit radii; knot A minimum 0.709).
Hermite segments between feasible knots and box-edge
knots drive the areal function deeply negative:
acceptance reads min A = **−1218.19** (pass 0),
−699.78, −496.24, **−485.68** after the three
registered amendments (worst point r = 4.67875, at
the cluster-2 edge); 311 grid points (0.00125 grid)
sit below the 0.15 floor across (4.1075, 4.8875).
1 + χ stays positive (min 0.399) and trapping is
never approached (max 2m/r = 0.140) — the cone's A
face alone refuses. **EC-978-5 (the join) PASSES**:
max jet diff outside the support exactly 0.0, edge
jets the imposed zeros — the form's join is exact;
the rejection is the cone, driven by design data, not
by the carrier.

Contrast with 964/976, on the record: there the
design data was feasible at every sample and the
failure was inter-sample oscillation of a bump fit.
Here the basis is exact by construction (EC-978-1),
and the failure moved one step earlier — the design
data itself is not feasible at the cluster radii in
the scan form used. The bump basis was not the only
disease; the cluster radii are genuinely hard design
points.

## Why D3, not D2

E-978-9 admits D2 only on a structural closure with
its deciding read. None exists: the scans are
evidence, not a closure (976's discipline); the two
scan forms disagree at cluster-1 radii; the carrier
form is validated at every control. What is decided:
(a) the spline-native form reproduces banked records
exactly and joins exactly; (b) the 961-form
population scan does not produce feasible design jets
at 10 of the 17 cluster radii; (c) no build through
box-edge jets can satisfy the cone. What is not
decided: whether feasible jets exist at those radii
(a continuation scan is the obvious undecided route),
and a fortiori anything about the MC class.

## Priced next mechanisms (for the parent)

(i) **Continuation design scans in the spline-native
build**: produce the cluster design jets by radial
continuation (976's stage-1e prescription form —
warm-start each radius from its feasible neighbour),
then rebuild through the same carrier. The three
amendment scans show feasible jets exist at
0.00125-offset radii inside both clusters, so
continuation has anchors on both sides of every
failing stretch except the pit. Cost scale: this
phase's stage 1 spent 12,662 screens on the
population form; a continuation stage is the same
order (~10–20k screens).
(ii) **A deciding feasibility study at the pit**
(4.6875, with 4.6825/4.685): two scan forms agree on
failure at −2.8e7; a larger-population / exact
jet-space read at that radius is the deciding read
for whether cluster 2 is feasible at all in the
12-dim jet space.
(iii) 976's fallback (i) (the sequential per-radius
wide-basis build) remains priced with the parent,
not fired.

## Spend (cumulative, the single ledger)

Audits 0 / 120 · screens 12,781 / 250,000 · refined
937 / 8,000. Includes stage 0's defective first run
(60 / 469, disclosed above) and a 1-screen/1-refined
library smoke test. No cap approached; no deciding
read was taken with the defective basis; no other
phase's records were touched.

## Files

- `phase978/work/p978_registration.md` (E-978-1..10,
  A-978-1)
- `phase978/work/p978_lib.py` (build form
  p978-spline-native-mc)
- `phase978/work/p978_stage0.py`, `p978_stage1.py`
  (stages 2–4 scripts written, not run — gated)
- `phase978/results/p978_stage0_entry.json`
  (all controls, incl. the FD-2 baseline
  `p978_seed_window_decided.json`)
- `phase978/results/p978_stage1_design.json`
  (design data, scan log, acceptance reads)
- `phase978/results/p978_spec_doorway.json`
  (the REJECTED build's carrier record — banked as a
  record, NOT a member)
- `phase978/results/p978_spend_ledger.jsonl`,
  `p978_spend.json`
- `phase978/results/p978_memo.md`, `p978_verdict.json`
