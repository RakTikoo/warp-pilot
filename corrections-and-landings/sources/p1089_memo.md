# Phase 1089 — THE SUB-FAST DESCENT — MEMO

**Charge:** ledger entry 2161 (phase 1086's priced
successor, charged by the parent; the schedule-set
question settled by the charge — schedules below 31
are this phase's probe registrations). **Verdict:
J1 — A FIRST FAILURE IS FOUND AND ATTRIBUTED:
T = 19.84 FAILS WITH 8 POST-MP KILLS, ALL
QS-ATTRIBUTED; T\* ∈ (19.84, 24.8], RATIO 1.25;
THE SETTER IS NAMED** (detail in
`p1089_verdict.json`; registration
`work/p1089_registration.md`; entry controls
`p1089_stage0.json`; the descent
`p1089_descent.json`).

**One-line anatomy:** the path that 1086 left
carrying at every registered schedule carries the
first sub-FAST probe (T = 24.8) without a single
f64-bad event, and fails the second (T = 19.84) at
a NEW address — not the old BDR slice, which reads
debt 0 at the faster schedule — but at slices
u = 0.5 (β = 1.125) and u = 0.6 (β = 1.17064),
direction 17, at four radii r ≈ 24.116–24.166 just
inside the old kill radius, where the moving pose
breaks Type-I (mp-confirmed) while the frozen
state at the same points is clean with QS margins
of only ≈ +3.7e-06 — every kill is TD-only, and
the new setter's QS floor is ~3.3× thinner than
the BDR cluster's was.

## Scope receipts (on the face, as charged)

- **V-a′:** all TD reads are in the CENTRE-FIXED
  frame. No verdict here transfers to a
  translating pose.
- **996 receipt:** a TD carry is a LEGALITY
  statement, not persistence; 982's member's
  equilibrium question is inherited, not
  addressed.
- **Gate-69 inheritance:** the pose is built on
  982's member, whose continuum defence Gate-69
  REFUSED (entry 2041). Every instant inherits
  the comb. **Gate-70 is not engaged.** The TD
  leg's scope is Tier D (192 radii × 26
  directions, 7 slices) — SAMPLED strength, the
  strength of 1018/1022/1032/1034/1066/1068/
  1081/1086's TD reads. No continuum or interval
  claim is made by any number in this phase.

## Entry controls (stage 0) — ALL PASS, diff 0.0

REPRODUCTION class, same code path as 1086 (the
phase-local machinery is 1086's copied verbatim
with only spend plumbing redirected, caps
changed, identifier renames, header provenance,
and one added loader — verified by normalised
diff at registration: in the lib, the caps lines,
the header, comment prose in the inherited-loader
section, and the added `load_path1086` are the
only non-rename differences; in the td module,
header prose only). Spend: 14 audits / 700
screens / 0 refined — the registered expectation
to the unit.

- **EC-1089-PATH:** the loaded object equals
  `p1086_path.json`'s record exactly — 140 writes,
  max deviation 0.0, minimum turn-on width
  0.050000000000000044.
- **EC-1089-FAST:** T = 31 reproduces
  `p1086_probes.json`'s T31.0 entry EXACTLY:
  carries True, debt_post_mp_total 0, per-slice
  post-mp debt 0 and debt_f64 0 at all 7 slices.
- **EC-1089-T100:** T = 100.0 reproduces the
  T100.0 entry EXACTLY: carries True, debt 0 at
  all 7 slices.

## Stage 1 — the descent (in order)

- **PROBE 1, T = 24.8 — CARRIES.** debt_post_mp
  total **0**; per-slice post-mp debt 0 at all 7
  slices; debt_f64 0 at all 7 slices — not one
  f64-bad event to adjudicate. Slice β values
  1.0 / 1.016746824526945 / 1.04077 / 1.125 /
  1.1706400000000001 / 1.2332531754730547 / 1.25.
- **PROBE 2, T = 19.84 — FAILS, debt 8.** Per-
  slice post-mp debt: u = 0.5 → **4**, u = 0.6 →
  **4**, all other slices 0 (in particular the
  old BDR slice u = 0.2113 reads **0** at the
  faster schedule — 1086's construction holds;
  the descent's setter is a new address). The
  descent stopped here per the stop rule; probes
  3–5 (T = 15.872, 12.6976, 10.15808) were not
  run — the question they would have priced is
  answered from above by probe 1's carry.

**The 8 kills** (every one mp-adjudicated: the
f64 events are non-Type-I with mm non-finite and
im_over_scale 0.060–0.162; the mp adjudication
returns typeI_mp False for all 8 — genuine
Type-I breaks under motion, not f64 artefacts;
the adjudication count, 8 refined, equals the
kill count exactly):

| slice u | β | radii (all dir 17) | β̇ | β̈ |
|---|---|---|---|---|
| 0.5 | 1.125 | 24.1156185899, 24.1406185899, 24.150973929, 24.1656185899 | 0.023626512096774195 | 0.0 |
| 0.6 | 1.1706400000000001 | (the same four) | 0.021774193548387093 | −0.0018291493236212294 |

**QS attribution** (frozen-limit reads at the
same (β, radius, direction), 1 screen per kill):
**all 8 kills are TD-only** — qs_bad False at
every kill, QS margins positive throughout:
+3.862312563025248e-06, +3.767758156303721e-06,
+3.728643892232694e-06, +3.6734406080997197e-06
(u = 0.5, radii ascending) and
+3.7910265335695155e-06, +3.6944808122713608e-06,
+3.654503051552691e-06, +3.5980369181938837e-06
(u = 0.6). The frozen state at the setter's
points is legal but thin: ≈ +3.6–3.9e-06, against
the old BDR cluster's QS band
+0.0122559…+0.0122816 — ~3.3× thinner. At the
u = 0.5 slice β̈ is exactly 0.0, so the break
there is β̇-driven by algebra (the BDD channel
vanishes identically on that slice); at u = 0.6
both β̇ and β̈ are live. Which channel carries
the Type-I break is NOT read by this phase — it
is the successor's question (below).

**The bracket:** T\* ∈ **(19.84, 24.8]**, ratio
24.8 / 19.84 = **1.25** — the descent's step
ratio, as registered. Against the lineage: the
original 1034 path's bracket was (151.71,
174.33]; 1081 closed the redesigned path's at
(35.887, 41.545]; 1086 carried FAST outright
(T\* ≤ 31); this phase brackets the new path's
T\* inside (19.84, 24.8] and names its setter.
The crossing between 24.8 and 19.84 is sharp at
Tier D resolution: no f64-bad event at all at
24.8, 8 mp-confirmed kills at 19.84.

**Envelope note (on the face):** the
registration's envelope test (section 6) stated
that exactly three probes fit after the entry
controls under this phase's caps, and that
probes 4–5 would land as J3-incomplete if
probes 1–3 all carried. The descent in fact
stopped at probe 2 under the STOP RULE (a
failure), not under the guard — the envelope
never bound, no guard or cap stop occurred, and
the J2 and J3-incomplete branches are
unexercised. The un-run probes 3–5 need no
pricing: the bracket is closed from above by
probe 1's carry.

## What J1 settles, and what it does not

Settled: the new path's T\* lies in (19.84,
24.8]; its setter is a single radial cluster
(r ≈ 24.116–24.166, direction 17) seen on the
two adjacent slices β = 1.125 and β = 1.17064;
every kill is TD-only against a thin but legal
frozen state (QS ≈ +3.7e-06); the old BDR
address is NOT the setter at these schedules
(it reads debt 0 at T = 19.84). Not settled:
which TD channel carries the Type-I break (the
masked decomposition at a non-finite-mm point
needs its deciding statistic fixed first — see
the successor); whether a by-construction
placement can delete this cluster as 1068/1086
deleted theirs; the member's continuum defence
(Gate-69's refusal is inherited, unchanged);
persistence (the 996 receipt); anything about a
translating pose (V-a′).

## The successor (J1's registered consequence)
## — priced, not charged

**The carrier anatomy at the new setter** —
1085's form, with its statistic re-posed: entry
controls = this phase's two descent probes
reproduced (14 audits / 700 screens / 8
refined); IC-1 algebra at the attaining points
(uncharged; the ChannelSurface machinery is
inherited verbatim in `work/p1089_td.py`); then
masked single-point reads at the 8 attaining
points (2 slices × 4 radii, direction 17) over
1085's 14-mask set over {VJ, BDD, BDV, BDR,
DEV} — 112 reads at 1 screen each — reading
each mask's Type-I status and im_over_scale
(the deciding statistic at a Type-I break,
where min-margin telescoping has no finite
defect to decompose), with the u = 0.5 slice
(β̈ ≡ 0, BDD identically zero) read first as
the β̇-pure control. Total ≈ 14–21 audits /
≈ 850–1,000 screens / ≤ ~30 refined. What
follows is decided by its result, as 1085 →
1086 went: if one channel carries the break
and a placement exists whose vanishing factor
kills that channel at the setter's β values, a
by-construction redesign in 1086's genus
(envelope set by its dirty set, measured at
its own registration); if the break is spread
or no such placement exists, a fattening in
1034's genus at the new address — raising the
QS floor at r ≈ 24.116–24.166 from
≈ +3.7e-06 toward the old cluster's band
(×~3.3), its QS exposure to be re-measured at
its own registration. No bisection successor
is priced: the bracket already stands at the
descent's step ratio 1.25.

## Incidents and spend

- No incidents, no amendments, no guard stop,
  no cap stop, no deciding read repeated or
  lost. (The p752 RuntimeWarning in the logs is
  inherited machinery noise, present across the
  pose phases.)
- **Spend: 28 audits / 1,408 screens / 8
  refined** — inside caps (40 / 2,000 / 100).
  By stage: stage 0 = 14 / 700 / 0 (the
  registered expectation to the unit); stage 1
  = 14 / 708 / 8 (probe 24.8: 7 / 350 / 0;
  probe 19.84: 7 / 350 / 8; attribution:
  0 / 8 / 0). One append-only spend file,
  `results/p1089_spend.jsonl`, in this phase's
  own directory (path verified at
  registration), every line within caps. The
  guard was consulted before every probe
  (7 / 400 / 50, rescaled to this phase's caps
  at registration) and `charge1089` charged
  before every slice pass (1 audit / 50
  screens — the smallest registered read unit
  of the sweep), every adjudication
  (1 refined) and every attribution read
  (1 screen) — entry 2132.

## Files

- `results/p1089_stage0.json` — the entry
  controls (all pass, diff 0.0) and the
  reproduced schedule summaries.
- `results/p1089_descent.json` — the probes in
  order, the failing probe's full slice
  records, the kill identities and the QS
  attributions.
- `results/p1089_verdict.json` — J1, the
  bracket, the setter, spend vs caps.
- `results/p1089_spend.jsonl` — the spend
  file; `results/p1089_stage0.log`,
  `results/p1089_descent.log` — the run logs.
- `work/p1089_registration.md`,
  `work/p1089_lib.py`, `work/p1089_td.py`,
  `work/p1089_stage0.py`,
  `work/p1089_descent.py`,
  `work/p1089_verdict.py`.

*Standing reminder: this is a pose-form,
centre-fixed-frame, legality-only descent on
Tier D, on a member whose continuum defence
stands refused. It reproduces the banked
carries exactly, descends below the registered
schedule set under its own registrations, and
brackets the new path's speed limit at
(19.84, 24.8] with its setter named — a thin-
floored radial cluster at β = 1.125 / 1.17064
that motion alone breaks. It defends nothing,
banks no new member or path, and engages no
gate. The pose line's open question is now the
new setter's carrier, priced above.*
