# FTL Programme — Phase 444 CHECKPOINT (ground record)

**Status:** CLOSED (2026-11-27 — F-P69-1a executed exactly as
registered; verdict below).
**Work dir:** `~/workspace/warp-pilot/phase444/` — registration +
drivers in `work/`; results in `results/`; generated GF blocks in
`gf_p444/` (six blocks, h = 0.0078125, provenance in
`results/p444_block_provenance.json`).
**Charge:** ledger entry 1168 (NEW_PHYSICS_LEDGER.md). Approval on
the record: Rakshit, specifically, 2026-11-27 13:44 PT ("Go for
it") — the item stood in decision debt as F-P69-1a awaiting that
approval.
**Theme: THE FITTED CROSSING** — one rung of h-refinement,
registered by Phase 69's P69-1 in 2026-11, deciding whether the S1
subtraction assembly certifies at (G2′)-grade.
**Parent records:** `../phase69/CHECKPOINT69.md` §P69-1 (the item,
clauses (i)–(v) of the phase certification rule, the four fixed
verdict forms) and its §"P69-1 — VERDICT" (RESIDUE DIES WITH THE
STENCIL — BAR NOT REACHED; F-P69-1a registered with its
predictions); `../phase69/results/p691_memo.md`,
`p691_run_record.md`; code `../phase69/p691_lib.py` (used
unmodified), `p691_g0.py`, `p691_main.py`, `p691_check.py`.

## VERDICT (fixed form of CHECKPOINT69 §P69-1)

**RESIDUE DIES WITH THE STENCIL — NEW EXTRACTION CERTIFIED AT
(G2′)-GRADE** — at h = 0.0078125 × Q2 (the certified setting,
stated verbatim in `results/p444_memo.md` §2), clauses (i)–(v)
ALL PASS, clause (iii) by its scaling route; the Q-baseline
setting at the same h passes all clauses identically (concurring
setting). **GATE REFERRAL: because certification rests on clause
(iii)'s scaling route, the claim goes to a gate in landing order
before any quotation (ledger entry 1168); this phase quotes it
nowhere as settled and launches no successor (P69-4's unlock is
downstream of the gate).**

Deciding reads (cut Λ = 6, M1, nat/m⁴): ρ_const =
+0.0021872193691532577, ρ_flat = +0.00150444790136911 at Q2;
ρ_const = +0.0021876718021029413, ρ_flat = +0.001504735714403376
at Q baseline — both below the 5×10⁻³ bar (factor ≈ 2.29), clause
(ii) ratio 1.454 ≤ 3, clause (iv) agreement 1.11%, clause (v)
second path +0.002186935471354777 (ratio 0.99987) at Q2.
Extended ladder strictly falling over six rungs (Q baseline,
const): 0.579278 → 0.305942 → 0.107626 → 0.031618 → 0.008487 →
0.002188; exponents all-fit 1.6436 / last-two 1.9559 (Q baseline),
1.7972 / 1.9267 (Q2) — the h² class; fitted crossings
0.0119–0.0129 vs the registered ≈ 0.0118. Registered predictions
tested: ρ_const measured 4.0% below the last-two prediction
(+0.002279), 24.7% below the all-fit (+0.002906); ρ_flat measured
+0.001504, just below its predicted band [+0.0016, +0.0019]
(−6.0%) — reported on the face; no clause is touched by it.

Controls (before the rung was believed): C-1 original
`p691_check.py` ALL PASS (33); C-2 (G0) re-derived EXACT (rel.
diff. 0.0 both controls); C-3 the full stored P69-1 ladder
re-derived — 84 comparisons, worst rel. diff. exactly 0.0; C-4
the inherited GF generator reproduces a stored block BITWISE.
Phase checker `work/p444_check.py`: ALL PASS (45 deciding
checks).

Execution facts: all computation on the VM (programme venv,
Phase-166 pin, frame of record); the registered pool fallback was
not needed and no pool run was used or disturbed. Block
generation walls (VM): Q baseline 245.6 / 253.6 / 162.3 s
(constp / constm / flat); Q2 2470.4 / 2643.5 / 2016.5 s.
INCIDENT DISCLOSED: the parallel generation drivers raced on the
shared provenance JSON (read-modify-write), losing part of the
entries; the blocks were never affected; the provenance was
rebuilt from the files on disk + the per-tag logs, the repair is
noted inside the provenance file, and the checker re-verifies
every block md5. No amendment to the item, bars, ladder, or
clause forms was made; the clause (iii) scaling-route exponent
class was stated in the registration before solving.

Neighbouring items (status notes only, per the charge):
F-P69-1b's registered premise ("if F-P69-1a's rung is not run")
lapses — the rung is run and certifies; 1b stands registered and
uncharged, its object (the high-(ξ, k⊥) discretisation term)
unchanged. F-P69-2a is not part of this approval or charge and is
unaffected in registration.

C12: a subtraction-certification result on a pre-existing designer
configuration; no transport claim; no row priced by this item.

THREE GOALS: (1) FTL drive/mechanism — instrument work only: the
route-A subtraction behind the programme's stationary price items
certifies at (G2′)-grade at the stated setting (gate-referred);
no drive or transport claim. (2) Functional wormhole — no throat
read; the tube price line is among the items gated behind this
certification, otherwise untouched. (3) Best subluminal record —
no content.

**DESK: NO DATA CONTACT.**

Files: `work/p444_registration.md`, `work/p444_g0.py`,
`work/p444_controls_main.py`, `work/p444_gen.py`,
`work/p444_main.py`, `work/p444_check.py`;
`results/p444_g0.json`, `results/p444_controls.json`,
`results/p444_controls_summary.json`,
`results/p444_block_provenance.json`, `results/p444_results.json`,
`results/p444_run_record.md`, `results/p444_memo.md`; `gf_p444/`
(six blocks). No ledger append, no successor launch, no user
contact — the coordinator's report returns to the parent agent.
