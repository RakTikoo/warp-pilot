# PHASE 444 RUN RECORD — F-P69-1a: THE FITTED CROSSING

Executed 2026-11-27 by the Phase 444 coordinator, per ledger entry
1168 and `work/p444_registration.md` (filed before any computation).
Approval on the record: Rakshit, specifically, 2026-11-27 13:44 PT.
Interpreter: `~/workspace/warp-pilot/venv/bin/python` (numpy 2.5.5,
scipy 1.18.1 — the Phase-166 pin, frame of record). float64
everywhere. ALL computation on the VM; the registered pool fallback
was not needed (generation walls below were VM-acceptable) and no
pool run was disturbed or used.

## 1. What was executed (the item as registered, no redesign)

F-P69-1a (Phase 69, P69-1's registered follow-up): generate GF
blocks at h = 0.0078125 (Q baseline and Q2) and re-run P69-1's S1
certification at that setting, decided by clauses (i)–(v) of
CHECKPOINT69's phase certification rule, verdict in one of §P69-1's
four fixed forms. Object, extraction (S1 ODE-derivative assembly),
fit model (M1 + registered variants), cuts, and bars inherited
unchanged from P69-1.

## 2. Controls (all run BEFORE the new rung was believed)

- C-1: the ORIGINAL `phase69/p691_check.py`, unmodified, against
  the stored JSONs: **ALL PASS (33 checks)**.
- C-2: (G0) re-derivation (`work/p444_g0.py`, a verbatim copy of
  `p691_g0.py` with only the output path redirected):
  ρ_const = −0.022745503555538192 and ρ_flat =
  −0.030870801291118338 nat/m⁴, **rel. diff. 0.0 each**; flat
  Fewster–Eveson gate passes; sign checks pass; amended T2
  closed-form check ≤ 5.5×10⁻¹³ (the original's own figure).
  G0_pass = True. Output: `results/p444_g0.json`.
- C-3: stored-ladder re-derivation (`work/p444_controls_main.py`, a
  verbatim copy of `p691_main.py` with only the results path and
  output name redirected; its G0 input is the C-2 output): every
  deciding read of the stored record recomputed and diffed —
  **84 comparisons, worst rel. diff. exactly 0.0, zero failures**
  (all ladder rungs × both controls × cuts {2, 3, 4.5, 6}; the
  discrete-propagator second path at E h0.125 / H h0.03125 / C69;
  both ε-shift perturbations; (D-x); (D-β) Δ(0.45); (D-sub)
  identically 0.0 on both controls). Output:
  `results/p444_controls.json`; summary:
  `results/p444_controls_summary.json`.
- C-4: generator bitwise control: the inherited generator
  (`phase66/p661_gf.py`, `gf_blocks_const`, md5
  3001bc3d95e369beb7e3dc763064a3e2) regenerated the stored constp
  H2 block (h = 0.015625, Q baseline, L = 200): **blocks, XI and KP
  BITWISE EQUAL** to `phase69/gf_p66/gf7_constp_H2_h0.015625.npz`
  (regen wall 140.4 s). The site convention and generator are
  exactly the inherited ones.

## 3. Block generation (the kernel build)

Driver `work/p444_gen.py`, calling `gf_blocks_const` unmodified,
saving to `phase444/gf_p444/` under the inherited naming
convention. Six blocks, all at h = 0.0078125, L = 200, grid
N = 51,201; provenance (rebuilt — §5) in
`results/p444_block_provenance.json`:

| tag | (dξ, dk⊥) | shape | wall (VM) | md5 |
|---|---|---|---|---|
| constp_H3 | (0.075, 0.12) | (81, 51, 7, 7) | 245.6 s | 1a339e609fcbcca6f8fedb8d269e5ca9 |
| constm_H3 | (0.075, 0.12) | (81, 51, 7, 7) | 253.6 s | 5d04d2d5b9c6800daa09dadd2e3cb8d7 |
| flat_H3 | (0.075, 0.12) | (81, 51, 7, 7) | 162.3 s | 52ae568a10c03cbacba42211f111f653 |
| constp_Q2 | (0.01875, 0.03) | (321, 201, 7, 7) | 2470.4 s | 5e7722ea65a36ec9926b4eab763e2d82 |
| constm_Q2 | (0.01875, 0.03) | (321, 201, 7, 7) | 2643.5 s | e928396a3fad3cfb90e3648671af5b97 |
| flat_Q2 | (0.01875, 0.03) | (321, 201, 7, 7) | 2016.5 s | b95660fa76f18f00c3b2ddba30c358ab |

("H3" continues the H1/H2 tag line for Q-baseline H-axis blocks;
configs from `p661_gf.CONFIGS`: constp β = +0.45 xsite 0, constm
β = −0.45 xsite 0, flat β = 0 xsite 100.)

## 4. The rung run

Driver `work/p444_main.py`; read machinery `phase69/p691_lib.py`
(md5 5a726fa9234c5492b3d3c31c84c85464) UNMODIFIED. Reads per the
registration §5: the relative ε-ladder ε/h ∈ {0.5, 0.75, 1, 1.5, 2,
3, 4} at both Q settings × both controls, cuts {2, 3, 4.5, 6}, M1
full + finest-four fits, M1–M6 variants at cut 6; the
discrete-propagator second path at both settings; the ε-shift
perturbation class ε/h ∈ {0.75, 1, 1.5, 2, 3, 4, 6} at both
settings; the fixed-ε = 0.125 diagnostic. Output:
`results/p444_results.json`. Checker `work/p444_check.py`:
**ALL PASS (45 deciding checks)**; prediction tests printed
separately in its output and in the memo.

## 5. Incidents and amendments (disclosed on the face)

- INCIDENT (provenance race, repaired): the generation driver was
  run as parallel per-tag processes, each doing a read-modify-write
  on the shared provenance JSON; the merged file retained only
  part of the entries. The BLOCKS were never affected (each driver
  wrote only its own .npz). The provenance was rebuilt from the
  block files on disk (md5 and shape re-read from each file) with
  wall times taken from the per-tag generation logs; the repair is
  noted inside `results/p444_block_provenance.json` itself, and
  the checker re-verifies every block's md5 against its file.
- No amendments to the item, the bars, the ladder, or the clause
  forms were made. The clause (iii) scaling-route class (exponent
  band [1.4, 2.1] all-fit / [1.8, 2.1] last-two) was stated in the
  registration (§6) BEFORE solving, from P69-1's stored classes.
- Environment note (no numerical content): an environment shim
  line ("M keys: 25 missing: []") appears at the head of this
  phase's run logs; it is not emitted by any programme code, and
  control C-3's exact 0.0 re-derivation of the full stored record
  on the same machinery establishes that it touches nothing.

## 6. Files

`work/p444_registration.md`, `work/p444_g0.py`,
`work/p444_controls_main.py`, `work/p444_gen.py`,
`work/p444_main.py`, `work/p444_check.py`;
`results/p444_g0.json`, `results/p444_controls.json`,
`results/p444_controls_summary.json`,
`results/p444_block_provenance.json`, `results/p444_results.json`,
`results/p444_run_record.md`, `results/p444_memo.md`;
`gf_p444/` (the six blocks); `CHECKPOINT444.md`.
