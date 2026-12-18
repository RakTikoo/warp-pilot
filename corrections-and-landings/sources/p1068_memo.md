# Phase 1068 — THE β̇ REDESIGN — MEMO

**Charge:** ledger entry 2138 (phase 1066's posed
successor). **Verdict: R1 — THE β̇ CLUSTER IS GONE,
AND T = 100 CARRIES ON THE REDESIGNED PATH**
(detail in `p1068_verdict.json`; registration
`work/p1068_registration.md`; entry controls
`p1068_stage0.json`; construction
`p1068_construction.json`; QS record
`p1068_qs_record.json`; probes
`p1068_probes.json`; redesigned path
`p1068_path.json`).

**One-line anatomy:** batch 1 was rebuilt with its
turn-on segment placed so β = 1.125 sits at the
segment endpoint — slope posed exactly 0 at
construction, the design instant's state preserved
bit-exactly — and the cluster that alone priced the
pose's speed vanished at the first deciding probe:
at FAST the u = 0.5 debt went 26 → 0, and
T = 100.0, which the old path failed with 13 kills,
carries with debt 0 at all seven slices. The
redesigned path's T* bracket is already
**(31, 100]**, against the old path's
(151.71, 174.33]. What sets T* now is the one
remaining cluster, the inherited β″ address —
untouched, as designed: this phase changed one
variable.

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
  1018/1022/1032/1034/1066's TD reads. The QS leg
  is the governing extended form through the true
  frame. No continuum or interval claim is made by
  any number in this phase.

## Entry controls (stage 0) — ALL PASS, diff 0.0

REPRODUCTION class, same code path as 1066 (the
phase-local machinery is 1066's copied verbatim
with only spend plumbing redirected — diffs on the
face of `work/p1068_lib.py` / `work/p1068_td.py`;
the deciding modules are the shared files,
byte-identical). Banked targets loaded
programmatically from 1034's JSON records. Spend:
14 audits / 700 screens / 38 refined — 1066's
measured stage-0 spend exactly.

- **EC-1068-PATH:** the loaded OLD path equals
  `p1034_path.json`'s record exactly — 140 writes,
  max deviation 0.0, minimum turn-on width
  0.050000000000000044.
- **EC-1068-FAST:** T = 31 reproduces
  `p1034_audit.json` EXACTLY: debt_post_mp_total
  38; per-slice {u = 0.2113: 12, u = 0.5: 26,
  else 0}; per-slice debt_f64 equal at all 7
  slices with **u = 0.3 exactly 0**; per-slice
  Tier M nonvac float-equal at all 7 slices.
- **EC-1068-T174:** T = 174.3258108090082
  reproduces `p1034_tstar.json`'s probe summary
  EXACTLY: carries, debt 0 at all 7 slices,
  debt_f64 0 at all 7 slices.

## Stage 1 — the construction (pure algebra first)

Batch 1 identified from the record itself: writes
128–131 (sigma/da/dm/dS, centre 24.4656185899,
segment [1.12064, 1.1706400000000001]). Batch 1′
posed per the registered form (1034 registration
section 4): segment **[1.125, 1.175]**, jets
J′ = J / f_d with f_d taken through the path
machinery's own amp_factor at the design instant:

- **f_d = 0.9942064766833332** (u_d = 0.9128).
- **Assembly deviation at the design instant:
  0.0** — f_d·J′ reproduces J bit-exactly on all
  12 jet components (bar was ≤ 1e-11). The
  assembled state at β_d = 1.1706400000000001 is
  not approximately preserved; it is identical.
- **The slope, both registered read ways:**
  df/dβ of batch 1 at β = 1.125 was
  **3.801329212047223** (old); on batch 1′ the
  amp_derivs branch reads (0.0, 0.0, 0.0) for all
  four writes at β = 1.125, and A._smoothstep's
  derivatives at u = 0 are s1 = 0.0, s2 = 0.0
  exactly. The slope is 0 AT CONSTRUCTION, by
  segment placement — nothing was adjusted after
  any read.
- **JB at the kill radius** (the β-derivative jets
  at r = 24.4656185899, β = 1.125, the quantity
  β̇ couples to at the u = 0.5 slice): old path —
  sigma (0, −10.327, −244.303), a (0, −0.183,
  +305.463), m (0, −0.171, 0), S (0, +10.620,
  +117.121); new path — **exactly 0.0 in every
  profile and component**. Batch 1 was the whole
  of JB at that radius; the redesign removes all
  of it.
- **Grid dirty set, measured by float-exact spec
  comparison** (not assumed): exactly the 8
  pre-computed points {1.125, 1.15, 1.175, 1.1875,
  1.2, 1.225, 1.2332531754730547, 1.25}; the other
  20 grid points — including the design instant —
  have float-identical assembled specs. Minimum
  turn-on width on the new path:
  0.050000000000000044 (the floor holds).
- **Design-instant audit** (COMPARISON class as
  registered): debt **0**, Tier M nonvac
  **3.235841781729991e-14**, deviation from 1034's
  banked value **0.0** — the comparison landed at
  reproduction strength, as the bit-exact assembly
  said it must.

## Stage 2 — the new path's QS record: HOLDS

Fresh deciding audits (governing extended form,
true frame) at the 8 dirty points plus the design
instant; the 20 spec-identical points inherit
1034's banked audits (marked in
`p1068_qs_record.json`). **All 28 points: debt 0,
Tier M reposed.** Every fresh point's Tier M
nonvac is moreover float-equal to 1034's banked
value at the same β (3.2788369713287944e-14 at
1.125 down to 3.1667827864270554e-14 at 1.25):
the redesign moves nothing at Tier M anywhere on
the grid — the member's inherited attainer governs
at every point, and batch 1's re-placement does
not touch it. No neighbour break; nothing was
repaired (nothing needed repair, and repair was
forbidden by the charge in any case).

## Stage 3 — the deciding probes (Tier D)

**PROBE FAST (T = 31), new path:** debt_post_mp
total **12** (old path: 38). Per slice: u = 0.5:
**0** (old: 26 — the β̇ cluster is gone, at the
schedule where it was largest); u = 0.2113: 12
(old: 12); all other slices 0, u = 0.3 included.
QS attribution of the 12 kills: all at
r = 24.2656185899, all TD-only (qs_bad False),
QS margins +0.012255942521271317…
+0.012281648815671481 — the banked β″ band
(+0.01226…+0.01228). The surviving FAST debt is
the inherited β″ cluster, numerically the same
cluster as on the old path, at the address this
phase did not touch.

**PROBE T100 (T = 100.0), new path:** **CARRIES**
— debt 0 at all 7 slices, debt_f64 0 at all 7
slices (old path: debt 13, every kill the β̇
cluster). No attributions were needed.

**Verdict R1**, both clauses at their strongest
form: the u = 0.5 cluster is not materially
reduced but ABSENT at FAST (0 < 26), and
T = 100.0 carries outright (the alternative
clause — debt collapsing to the β″ cluster only —
did not need to fire). The mechanism attribution
of 1032/1034/1066 is confirmed by removal: pose
the slope to zero and the cluster the slope priced
ceases to exist, at every schedule probed, while
the untouched cluster stands unchanged beside it.
1034's pattern — repairs moving the binding
constraint — is here broken in the registered way:
the constraint was removed at construction, not
repaired after the fact, and the constraint that
replaces it (the β″ cluster) is an inherited
address with its own banked anatomy, not a
side-effect of this redesign.

## The successor (R1's registered consequence)

**The full T* bisection on the redesigned path**
(`results/p1068_path.json`). The bracket already
stands at **(31, 100]** from this phase's two
probes; the bisection's only setter is the β″
cluster (heals ∝ 1/T²; banked clean by T = 98 on
the parent path, but FAST here reads its full 12 —
the descent decides where in (31, 100] it lets
go). Priced from this phase's measurements:
entry controls = reproduction of the two probes
banked here (14 audits / ≈ 700 screens /
≤ 50 refined); geometric bisection of (31, 100]
to ratio ≤ 1.3 ≈ 3 probes (55.7, then ≈ 41 or
≈ 74, then one more) at 7 audits / ≈ 350 screens /
≤ 40 refined each plus attribution screens
(≤ 12 per failing probe): **total ≈ 35 audits /
≈ 1,800 screens / ≤ 200 refined** in a fresh
envelope. What it would settle: the pose's fastest
carrying schedule on a path whose β̇ defect is
removed — T* against the β″ healing scale alone.

## Incidents and spend

- **I-1068-1 (driver defect, disclosed):** stage
  1's first run crashed on a TypeError in the JB
  report formatting (length-1 arrays passed to
  float()) — after the algebra values were
  computed but BEFORE any spend was charged or
  any record banked. The formatting was fixed and
  the stage re-run; no deciding read was repeated,
  lost, or altered. (The p752 RuntimeWarning in
  the logs is inherited machinery noise, present
  across the pose phases.)
- Stage 2 wall time ran long on three audits
  (β = 1.1875, 1.225, 1.25; ~4–6 min each in
  tierm's attainer-verification loop); the refined
  cost stayed at the uniform 124 per deciding
  audit. No guard stop, no cap approach.
- **Spend: 46/60 audits, 9,027/30,000 screens,
  1,166/3,000 refined** — inside caps. By stage:
  stage 0: 14 / 700 / 38; stage 1: +2 / 847 / 124
  (cumulative 16 / 1,547 / 162); stage 2: +16 /
  6,768 / 992 (32 / 8,315 / 1,154); stage 3: +14 /
  712 / 12 (46 / 9,027 / 1,166). One append-only
  spend file, `results/p1068_spend.jsonl`, in this
  phase's own directory (path verified at
  registration), with the QS scratch
  `results/p1068_spend_qs.json` mirrored by
  sync_qs after every QS audit; the guard was
  consulted before every audit and probe and
  inside every slice loop.

## Files

- `results/p1068_path.json` — the redesigned path
  (140 writes; batch 1′ at indices 128–131).
- `results/p1068_stage0.json` — the entry controls
  (all pass, diff 0.0).
- `results/p1068_construction.json` — f_d, the
  assembly deviations, the slope reads, the JB
  report, the dirty set, the design audit.
- `results/p1068_qs_record.json` — the 28-point
  record (9 fresh, 19 inherited, marked).
- `results/p1068_probes.json` — FAST + T100 on the
  new path, with the FAST attributions.
- `results/p1068_spend.jsonl`,
  `results/p1068_spend_qs.json` — the spend files.
- `results/p1068_stage0.log` …
  `p1068_stage3.log` — the run logs.
- `work/p1068_registration.md`, `work/p1068_lib.py`,
  `work/p1068_td.py`, `work/p1068_stage0.py` …
  `work/p1068_stage3.py`, `work/p1068_verdict.py`.

*Standing reminder: this is a pose-form,
centre-fixed-frame, legality-only result on Tier D,
on a member whose continuum defence stands refused.
It removes, at construction, the one repair
side-effect that priced the pose's speed, and
re-brackets T* at (31, 100]; it defends nothing,
banks no new member, and engages no gate.*
