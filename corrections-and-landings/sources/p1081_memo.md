# Phase 1081 — THE T* BISECTION ON THE REDESIGNED PATH — MEMO

**Charge:** ledger entry 2151 (phase 1068's posed
successor). **Verdict: B1 — THE BRACKET CLOSES AT
(35.88735758884336, 41.54523982933913], RATIO
1.157657 ≤ 1.3, T* NAMED INSIDE IT; EVERY KILL
β″-ATTRIBUTED; NO B2 EVENT** (detail in
`p1081_verdict.json`; registration
`work/p1081_registration.md` with Amendment A1;
entry controls `p1081_stage0.json`; probes
`p1081_probes.json`).

**One-line anatomy:** the redesigned path's fastest
carrying schedule is T* ∈ (35.89, 41.55] — against
the old path's (151.71, 174.33], a ~4.3× faster pose
at the bracket's upper end — and the bracket is set
by the one inherited cluster exactly as registered:
the β″ address at u = 0.2113, r = 24.2656185899,
whose kills heal 12 → 4 → 0 across the bisection
with a per-direction defect that scales as 1/T² to
~2%, putting the model crossing at T ≈ 37.6,
inside the measured bracket.

## Scope receipts (on the face, as charged)

- **V-a′:** all TD reads are in the CENTRE-FIXED
  frame. No verdict here transfers to a translating
  pose.
- **996 receipt:** a TD carry is a LEGALITY
  statement, not persistence; 982's member's
  equilibrium question is inherited, not addressed.
- **Gate-69 inheritance:** the pose is built on
  982's member, whose continuum defence Gate-69
  REFUSED (entry 2041). Every instant inherits the
  comb. **Gate-70 is not engaged.** The TD leg's
  scope is Tier D (192 radii × 26 directions,
  7 slices) — SAMPLED strength, the strength of
  1018/1022/1032/1034/1066/1068's TD reads. This
  phase charged no fresh QS audit; the QS leg is
  1068's banked record. No continuum or interval
  claim is made by any number in this phase.

## Entry controls (stage 0) — ALL PASS, diff 0.0

REPRODUCTION class, same code path as 1068 (the
phase-local machinery is 1068's copied verbatim
with only spend plumbing redirected, caps changed,
identifier renames, and one added loader — diffs on
the face of `work/p1081_lib.py` / `work/p1081_td.py`;
the deciding modules are the shared files,
byte-identical). Banked targets loaded
programmatically from 1068's records. Spend:
14 audits / 700 screens / 12 refined — 1068's
priced stage-0 figure exactly.

- **EC-1081-PATH:** the loaded redesigned path
  equals `p1068_path.json`'s record exactly —
  140 writes, max deviation 0.0, minimum turn-on
  width 0.050000000000000044.
- **EC-1081-FAST:** T = 31 on the redesigned path
  reproduces `p1068_probes.json`'s T31.0 entry
  EXACTLY: carries False, debt_post_mp_total 12,
  per-slice {u = 0.2113…: 12, else 0}, per-slice
  debt_f64 equal at all 7 slices (the 12
  adjudications repeat with the same mp margins).
- **EC-1081-T100:** T = 100.0 reproduces the
  T100.0 entry EXACTLY: carries True, debt 0 at
  all 7 slices, debt_f64 0 at all 7 slices.

## The bisection (stage 1) — in order

Bracket (lo, hi] = (31, 100] at entry (both
endpoints stage-0 reproductions). Three geometric
probes, as registered:

| probe | T | result | debt | bracket after |
|---|---|---|---|---|
| 1 | 55.67764362830022 | CARRIES | 0 | (31, 55.6776…] |
| 2 | 41.54523982933913 | CARRIES | 0 | (31, 41.5452…] |
| 3 | 35.88735758884336 | FAILS | 4 | (35.8873…, 41.5452…] |

Final ratio 41.54523982933913 / 35.88735758884336
= 1.157657 ≤ 1.3. **T\* ∈ (35.88735758884336,
41.54523982933913].**

Probe 3's 4 kills, every one β″-attributed under
the registered rule (slice u = 0.21132486540518708,
radius 24.2656185899, qs_bad False): directions
4, 9, 12, 17 at β = 1.016746824526945, QS margins
+0.0122559…+0.0122656 (the banked band), TD
margins −0.0012184…−0.0001280. No kill at any
other slice, radius, or with qs_bad True, at any
probe; probes 1–2 had no kills to attribute.
**No B2 event.** The β″ attribution of
1032/1034/1066/1068 survives its fourth
independent test: the redesigned path changed
batch 1 only, and the cluster at the untouched
address behaves exactly as its banked anatomy
says — same address, same slice, same QS band,
healing on schedule.

## The healing curve (the successor's input)

Post-mp debt at the β″ slice against T, this path:
T = 31 → 12; T = 35.887… → 4; T = 41.545… → 0;
T = 55.678… → 0; T = 100 → 0 (the last two are
probes 1 and EC-1081-T100). Per-event defect
(qs_mm − td_mm, the TD depression of the margin at
the kill address) at the four directions killed at
both failing reads:

| dir | defect (T = 31) | defect (T = 35.887…) | ratio |
|---|---|---|---|
| 4 | 0.0164887 | 0.0123936 | 1.3304 |
| 9 | 0.0173955 | 0.0132107 | 1.3168 |
| 12 | 0.0172366 | 0.0130670 | 1.3191 |
| 17 | 0.0176859 | 0.0134744 | 1.3126 |

Pure β̈ (1/T²) scaling predicts the ratio
(35.887…/31)² = 1.3402; the measured 1.313–1.330
sits ~2% below it — the defect is β̈-dominated
with a small β̇ (1/T) admixture, as the anatomy
expects (β̈ peaks at this slice; β̇ does not
vanish there). Extrapolating the worst direction
(dir 17: defect 0.0134744 against its QS margin
0.0122559 at T = 35.887…) on the 1/T² law puts
its zero-crossing at **T ≈ 37.63** — inside the
measured bracket, consistent with all five
schedule reads. This is a model statement about
the bracket's interior, labelled as such; the
bracket itself is the measurement.

## The successor (B1's registered consequence) — priced

The pose line's next question is the β″ cluster
itself. Two genera, both priced by direct analogy
with their parent phases' measured stage costs
(to be fixed at the successor's own registration):

**(a) By-construction redesign, 1068's genus.**
The defect couples β̈ to the path's second
β-derivative jets (JBB) at β = 1.016746824526945,
r = 24.2656185899. The redesign identifies the
batch(es) centred at that radius whose turn-on
segments contain the slice β with S″ ≠ 0 there,
and re-places the segment so the slice sits where
the JBB contribution vanishes (a segment endpoint,
S″ = 0, or the midpoint u = 0.5, S″ = 0), the
design instant preserved by the J/f_d device —
1068's construction verbatim, one address over.
Price by 1068's measured stages: entry controls
≈ 14 audits / 700 screens / ≤ 50 refined;
construction algebra 0; the QS record over the
dirty set (the moved segments live at early β, so
the dirty grid points are the early rungs; bounded
by 1068's stage 2) ≈ 16 audits / ≈ 6,800 screens
/ ≈ 1,000 refined; deciding probes (FAST, T100,
and the sub-bracket descent) ≈ 21 audits /
≈ 1,100 screens / ≤ 60 refined. **Total ≈ 51
audits / ≈ 8,600 screens / ≈ 1,100 refined.**
What it settles: FAST's only debt on this path is
this cluster, so if the coupling is removed at
construction, T = 31 carrying outright is the
live outcome, and T* then falls to the next
setter — which no current read names, because no
other slice shows any debt at FAST. The gain is
NOT bounded by the √-law below; the coupling is
removed, not absorbed.

**(b) Fattening, 1034's genus.** Raise the QS
margin floor at the address from 0.0122559 to
≥ 0.0176859 (×1.442 — FAST's worst measured
defect), so the defect is absorbed at the margin
instead of removed. On the measured healing law
the crossing moves by 1/√1.442: **T\* ≈ 37.6 /
1.201 ≈ 31.3** — FAST nearly carries, but the
defect remains and still prices every faster
schedule. Price by 1034's measured fattening
stages: a targeted search at the address, QS
re-verification of the affected grid
neighbourhood, and the same probe set — a
comparable envelope, **≈ 45–55 audits /
≈ 8,000–9,000 screens / ≈ 1,000 refined**.

The parent phase's pattern is worth naming on
the record: 1034's repairs MOVED the binding
constraint; 1068's construction REMOVED one, and
the constraint that replaced it was an inherited
address with its own banked anatomy. Genus (a)
repeats the construction move at the address
this bisection has now priced to the direction.

## Incidents and spend

- **I-1081-1 (registration drafting defect,
  disclosed; Amendment A1):** the pre-probe guard
  in registration section 3 was carried over from
  1068's stage-3 guard (7 audits / 400 screens /
  400 refined) without rescaling to this phase's
  refined cap (300), making it unsatisfiable.
  Stage 1's first launch stopped before probe 1
  having spent NOTHING (the stop is preserved on
  `p1081_probes.json`); Amendment A1 corrected
  the soft guard to 50 refined (≥ 4× the worst
  measured probe cost — FAST's 12 adjudications —
  with every probe at T > 31 where the defect is
  weaker) before any bisection read ran. The
  binding protection was never the soft guard:
  `charge1081` charges before every slice pass
  and every adjudication at 1-unit granularity
  and raises on cap exceed (entry 2132), and it
  was in force throughout. No cap, bar, bracket
  rule, attribution rule, or verdict clause
  changed; no deciding read was repeated, lost,
  or altered. (The p752 RuntimeWarning in the
  logs is inherited machinery noise, present
  across the pose phases.)
- **Spend: 35 audits / 1,754 screens / 16 refined**
  — inside caps (40 / 2,500 / 300), and on
  1068's pricing (≈ 35 / ≈ 1,800 / ≤ 200) to the
  audit. By stage: stage 0: 14 / 700 / 12;
  stage 1: 21 / 1,054 / 4 (three probes at
  7 audits / 350 screens each, probe 3's 4
  adjudications and 4 attribution screens). One
  append-only spend file,
  `results/p1081_spend.jsonl`, in this phase's
  own directory (path verified at registration);
  the QS scratch stayed at zero, as registered
  (no QS-route work was charged). The guard was
  consulted before every probe and inside every
  slice loop.

## Files

- `results/p1081_stage0.json` — the entry
  controls (all pass, diff 0.0) with both
  reproduced schedule summaries.
- `results/p1081_probes.json` — the three
  bisection probes with probe 3's attributions,
  the bracket's evolution, and the first launch's
  preserved envelope stop (I-1081-1).
- `results/p1081_verdict.json` — B1, the final
  bracket, spend vs caps.
- `results/p1081_spend.jsonl` — the spend file.
- `results/p1081_stage0.log`,
  `results/p1081_stage1.log` — the run logs.
- `work/p1081_registration.md` (with Amendment
  A1), `work/p1081_lib.py`, `work/p1081_td.py`,
  `work/p1081_stage0.py`, `work/p1081_stage1.py`,
  `work/p1081_verdict.py`.

*Standing reminder: this is a pose-form,
centre-fixed-frame, legality-only result on
Tier D, on a member whose continuum defence
stands refused. It closes the redesigned path's
T* bracket at (35.89, 41.55] and prices the β″
cluster's own construction; it defends nothing,
banks no new member, and engages no gate.*
