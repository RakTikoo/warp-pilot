# PHASE 926 — MEMO: THE FINALIST ASSESSMENT (924's terminal member)

VERDICT: A1 — THE ASSESSMENT MAPS THE GAP.

The β = 1 legality block passes in full at both spacings under the standing determinations (the shell under the C-10 governing reading, the second path in its re-posed form). β = 0 defends under the governing (extended) form. Every rung from 0.1363 to 1.0 fails, and every failure at every rung and in the gate check is a classification-leg failure: THE SOLE FAILING FAMILY IS THE DENSE STEP UNDER THE EXTENDED FORM. The member is NOT defended at β = 1 and NOT FTL-legal; Gate-69 does not fire.

SUBJECT: 924's carried member (build form p924-terminal-composition; banked at phase924/results/p924_member_carried.json; the input record phase924/results/p924_handoff.json).

ENTRY CONTROL (E-926-2): PASS. The member was rebuilt through its own build path (924's constructor) and every banked value reproduced at diff 0.0: the state lists, the legs and objectives against both 924's comp block and the member record, the round signature (canonicalised), floors905/911/915/924, beta1_debt {28, 0, 28, 2}, the gate map (step 0.9978070175438597, bad 26, ext blocks), the shell per-h reads and the eigenvalue summary (clause clears).

THE β = 1 LEGALITY BLOCK (standing form; per spacing, raw -> standing):
- h0.0375: raw pass True; standing pass True
  - per_ec_min_gt_0: value {'dec': 8.552357655935216e-08, 'nec': 8.552357655935216e-08, 'sec': 8.319272177164567e-08, 'wec': 8.552357655935216e-08} vs bar None; raw True; standing True
  - second_path_per_ec_gt_0: value {'dec': 8.534571817790107e-08, 'nec': 8.534571817790107e-08, 'sec': 8.31408473906876e-08, 'wec': 8.534571817790107e-08} vs bar None; raw True; standing True [re-posed: governing 8.314091781330238e-08 (both (signs agree))]
  - shell_sampled_nec_min_gt_0: value 8.64808833562819e-09 vs bar None; raw True; standing True [C-10 governing: eigenvalue 8.552357655935216e-08 at r = 3.9999999999999996; sampled 8.64808833562819e-09]
  - typeI_frac_eq_1: value 1.0 vs bar None; raw True; standing True
  - worst_over_floor_ge_3: value 4.049501558675956 vs bar None; raw True; standing True
- h0.01875: raw pass True; standing pass True
  - per_ec_min_gt_0: value {'dec': 8.539029203920475e-08, 'nec': 8.539029203920475e-08, 'sec': 8.315388894943352e-08, 'wec': 8.539029203920475e-08} vs bar None; raw True; standing True
  - second_path_per_ec_gt_0: value {'dec': 8.534580810600909e-08, 'nec': 8.534580810600909e-08, 'sec': 8.314091781330238e-08, 'wec': 8.534580810600909e-08} vs bar None; raw True; standing True [re-posed: governing 8.314091781330238e-08 (both (signs agree))]
  - shell_sampled_nec_min_gt_0: value 8.638902472043114e-09 vs bar None; raw True; standing True [C-10 governing: eigenvalue 8.539029203920475e-08 at r = 3.9999999999999996; sampled 8.638902472043114e-09]
  - typeI_frac_eq_1: value 1.0 vs bar None; raw True; standing True
  - worst_over_floor_ge_3: value 4.063952614267916 vs bar None; raw True; standing True
Legality block, both spacings, standing form: PASS = True. Raw second-path sign agreement: True; legal_full_common_bars: True.

THE SHELL (Task 5, C-10): the sampled statistic reads 8.638902472043114e-09 (worse spacing h0.01875, attaining r = 3.9999999999999996), inside the C-10 band; the governing eigenvalue statistic reads h0.0375 8.552357655935216e-08, h0.01875 8.539029203920475e-08 — the clause CLEARS under the governing reading (and the sampled statistic clears too). Consistency: the re-run sampled minima and the eigenvalue minima reproduce the entry shell bank and 924's comp eigenvalue bank at diff 0.0 at both spacings; 0 non-Type-I points in the shell mask at either spacing (Type-I completeness, no waiver).

THE SECOND PATH (Task 6, re-posed): signs agree between h0.01875 and h0.009375 on every EC; governing worst 8.314091781330238e-08 > 0 — the clause PASSES in its re-posed form.

THE SWEEP (Task 3; the SAME FIXED VECTOR; Tier M per rung):
- β = 0.0: Tier M 2.1117312348542942e-07; dense step 1.0; defended (monitor) True; failing legs: none; defended under the governing form: True
- β = 0.1363: Tier M 2.1587227421150733e-07; dense step 0.9978070175438597; defended (monitor) False; failing legs: ['dense_step_typeI']; defended under the governing form: False
- β = 0.25: Tier M 2.1587044709584167e-07; dense step 0.9978070175438597; defended (monitor) False; failing legs: ['dense_step_typeI']; defended under the governing form: False
- β = 0.5: Tier M 1.6146488640255197e-07; dense step 0.9977226720647774; defended (monitor) False; failing legs: ['dense_step_typeI']; defended under the governing form: False
- β = 0.75: Tier M 1.1273966341247422e-07; dense step 0.997638326585695; defended (monitor) False; failing legs: ['dense_step_typeI']; defended under the governing form: False
- β = 0.9: Tier M 9.326804260485234e-08; dense step 0.997638326585695; defended (monitor) False; failing legs: ['dense_step_typeI']; defended under the governing form: False
- β = 1.0: Tier M 8.315388894943352e-08; dense step 0.997638326585695; defended (monitor) False; failing legs: ['dense_step_typeI']; defended under the governing form: False
First failing rung: 0.1363. Cross-checks (reported, not gating): {'sweep_b0.1363_tierM_vs_gate_asis_diff': 0.0, 'sweep_b0.1363_tierM_vs_gate_nanaware_diff': 4.699833988888796e-09, 'sweep_b0.1363_dense_step_vs_gate_deciding_diff': 0.0, 'sweep_b1.0_tierM_vs_legs_diff': 0.0}.

THE GATE-SCOPE CHECK (β = 0.1363, clause by clause):
- tier_M_ge_0: value 2.1117244022261854e-07 vs bar 0.0; pass True
- set_counts_zero_both_spacings: value {'h0.01875': 0, 'h0.0375': 0} vs bar None; pass True
- set_typeI_eq_1_both_spacings: value {'h0.01875': 1.0, 'h0.0375': 1.0} vs bar 1.0; pass True
- dense_step_eq_1: value 0.9978070175438597 vs bar 1.0; pass False
- dense_refined_eq_1: value 1.0 vs bar 1.0; pass True
- dense_worst_nanaware_ge_0: value 2.1117244022261854e-07 vs bar 0.0; pass True
- ratio_min_ge_3: value 6.1808988206818745 vs bar 3.0; pass True
- round_read_defended_flag: value False vs bar None; pass False
- dense_step_complete_extended_form: value 445 vs bar 0; pass False
Failing: ['dense_step_eq_1', 'round_read_defended_flag', 'dense_step_complete_extended_form'].

THE EXTENDED FORM (Task 4; decided debt, fixed-baseline counting):
- gate scope: zones {'band_left': 91, 'band_right': 103, 'cf_17p4': 103, 'doorway': 74}; out-of-block 74; TOTAL DECIDED 445 (bar 0)
- beta1 scope: zones {'band_left': 93, 'band_right': 104, 'cf_17p4': 104, 'doorway': 78}; out-of-block 78; TOTAL DECIDED 457 (bar 0)
The fresh recount reproduces 924's banked recount at diff 0.0 on every decided radius (consistency PASS); all five guards pass; out-of-block holds at both scopes. The doorway zone residue is the sub-ramp interior; the pair zones are their edge radii; the out-of-block total includes the genuine cluster shell (52 per scope). Per-radius tables: p926_recount.json; zone anatomy: p926_debtmap.json.

THE β = 0 EXTENDED READ (E-926-9): fired = True; decided debt at β = 0: 0; unexplained negatives: 0; β = 0 defends under the governing form: True.

DEFENDED DETERMINATIONS: β = 1 lattice form False; β = 1 governing form False; β = 0 governing form True; gate scope False. The member is defended at β = 0 only. NOT FTL-legal; Gate-69 registration does not fire.

SPEND (E-926-10): 30 audits / cap 150; 3885 screens / cap 20000; 396 refined evals / cap 4000. Fence: 0.75 h of 96 h.

DESK: NO DATA CONTACT.
