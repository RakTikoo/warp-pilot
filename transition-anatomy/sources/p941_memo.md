# PHASE 941 — MEMO: THE FINALIST ASSESSMENT + THE β>1 RE-MAP OF THE TERMINAL MEMBER

VERDICT: A1 — THE ASSESSMENT MAPS THE GAP.

The assessment completes; its map departs from 935's pose as follows:
- some rung >= 0.1363 has no failing leg in lattice form (a stronger outcome than 935's pose)
- the beta = 1 rung passes its lattice legs in full and its monitor defended flag holds — the first member of the lineage to do so; its governing-form failure is the extended-form clause alone

SUBJECT: 937's carried member (build form p937-grand-composition-ana-cr; banked at phase937/results/p937_member_carried.json) — THE TERMINAL MEMBER. BASE DETERMINATION (E-941-1): 937's member (p937_member_carried.json; the terminal member) — 940 has not landed at Stage 0.

ENTRY CONTROL (E-941-2): PASS. The member was rebuilt through its own build path (build937) and every banked value reproduced at diff 0.0: the state lists against the member record, the legs and objectives against both 937's composition block and the member record, the round signature (canonicalised), floors905/911/915/923/924, beta1_debt {0, 0, 0, 0}, the gate map (step 1.0, bad 0, ext blocks all 0), the shell per-h reads and the eigenvalue summary (clause clears). No confirmation re-read is owed on this member: 937 ran its own confirmation at carriage (banked pass = True), quoted here.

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

THE SHELL (Task 5, C-10): the sampled statistic reads 8.638902472043114e-09 (worse spacing h0.01875, attaining r = 3.9999999999999996), inside the C-10 band; the governing eigenvalue statistic reads h0.0375 8.552357655935216e-08, h0.01875 8.539029203920475e-08 — the clause CLEARS under the governing reading (and the sampled statistic clears too). Consistency: the re-run sampled minima and the eigenvalue minima reproduce the entry shell bank and 937's banked eigenvalue read at diff 0.0 at both spacings; 0 non-Type-I points in the shell mask at either spacing (Type-I completeness, no waiver).

THE SECOND PATH (Task 6, re-posed): the sign reads at the footprint-clearing pair {h0.01875, h0.009375}; signs differ = False; governing worst 8.314091781330238e-08 (both (signs agree)) — the clause pass = True.

THE SWEEP (Task 3; the SAME FIXED VECTOR; Tier M per rung):
- β = 0.0: Tier M 2.1117312348542942e-07; dense step 1.0; defended (monitor) True; failing legs: none; defended under the governing form: True
- β = 0.1363: Tier M 2.1117244022261854e-07; dense step 1.0; defended (monitor) True; failing legs: none; defended under the governing form: False
- β = 0.25: Tier M 2.1587044709584167e-07; dense step 1.0; defended (monitor) True; failing legs: none; defended under the governing form: False
- β = 0.5: Tier M 1.5945314362054545e-07; dense step 1.0; defended (monitor) True; failing legs: none; defended under the governing form: False
- β = 0.75: Tier M 1.1133405962742858e-07; dense step 1.0; defended (monitor) True; failing legs: none; defended under the governing form: False
- β = 0.9: Tier M 9.21064844913992e-08; dense step 1.0; defended (monitor) True; failing legs: none; defended under the governing form: False
- β = 1.0: Tier M 8.211979711590172e-08; dense step 1.0; defended (monitor) True; failing legs: none; defended under the governing form: False
First failing rung (lattice form or monitor flag): None. Cross-checks (reported, not gating): {'sweep_b0.1363_tierM_vs_gate_asis_diff': 0.0, 'sweep_b0.1363_tierM_vs_gate_nanaware_diff': 0.0, 'sweep_b0.1363_dense_step_vs_gate_deciding_diff': 0.0, 'sweep_b1.0_tierM_vs_legs_diff': 0.0}.

THE GATE-SCOPE CHECK (β = 0.1363, clause by clause):
- tier_M_ge_0: value 2.1117244022261854e-07 vs bar 0.0; pass True
- set_counts_zero_both_spacings: value {'h0.01875': 0, 'h0.0375': 0} vs bar None; pass True
- set_typeI_eq_1_both_spacings: value {'h0.01875': 1.0, 'h0.0375': 1.0} vs bar 1.0; pass True
- dense_step_eq_1: value 1.0 vs bar 1.0; pass True
- dense_refined_eq_1: value 1.0 vs bar 1.0; pass True
- dense_worst_nanaware_ge_0: value 2.1117244022261854e-07 vs bar 0.0; pass True
- ratio_min_ge_3: value 6.1808988206818745 vs bar 3.0; pass True
- round_read_defended_flag: value True vs bar None; pass True
- dense_step_complete_extended_form: value 406 vs bar 0; pass False
Failing: ['dense_step_complete_extended_form'].

THE EXTENDED FORM (Task 4; decided debt, fixed-baseline counting; the comparisons stated zone by zone against 926's map on 924's member, 935's map on 933's member and 937's own recount):
- gate scope: zones {'band_left': 78, 'band_right': 103, 'cf_17p4': 103, 'doorway': 74}; out-of-block 48; TOTAL DECIDED 406 (bar 0). Against 926 (total 445): zone deltas {'band_left': -13, 'band_right': 0, 'cf_17p4': 0, 'doorway': 0}, out-of-block delta -26, total delta -39. Against 935 (total 419): zone deltas {'band_left': -13, 'band_right': 0, 'cf_17p4': 0, 'doorway': 0}, out-of-block delta 0, total delta -13. Against 937's recount (total 406): total delta 0 (the fresh recount reproduces 937's banked recount at diff 0.0 — consistency PASS).
- beta1 scope: zones {'band_left': 78, 'band_right': 104, 'cf_17p4': 104, 'doorway': 78}; out-of-block 52; TOTAL DECIDED 416 (bar 0). Against 926 (total 457): zone deltas {'band_left': -15, 'band_right': 0, 'cf_17p4': 0, 'doorway': 0}, out-of-block delta -26, total delta -41. Against 935 (total 431): zone deltas {'band_left': -15, 'band_right': 0, 'cf_17p4': 0, 'doorway': 0}, out-of-block delta 0, total delta -15. Against 937's recount (total 416): total delta 0 (the fresh recount reproduces 937's banked recount at diff 0.0 — consistency PASS).
All five guards pass in 937's form (incl. guard (c): the FD flags outside the A1 blocks are still exactly {mid 26, irr 26} and the decided cluster total is 26 per scope — mid 0, irr 26); out-of-block holds at both scopes. The doorway zone residue is the sub-ramp interior; the pair zones are their edge radii; band_left's zone is its analytic sub-ramp interior; the out-of-block total includes the genuine cluster irr radius (26 per scope) and the cluster mid radius's exact clear (0). Per-radius tables: p941_recount.json; zone anatomy: p941_debtmap.json.

THE β = 0 EXTENDED READ (E-941-9): fired = True; decided debt at β = 0: 0; unexplained negatives: 0; β = 0 defends under the governing form: True.

THE β>1 RE-MAP (Task (5), 927's form; 13 rungs; Tier M / FD failing points / decided failing points / novel FD / novel decided per rung):
- β = 1.0: Tier M 8.211979711590172e-08; FD 0 -> decided 0; novel FD 0 -> decided 0; span None; breaks: none; doorway row {'n_nonTypeI': 0, 'n_sig': 26, 'r': 4.5156185899}
- β = 1.0625: Tier M 7.774037249894948e-08; FD 12 -> decided 12; novel FD 12 -> decided 12; span [24.2156185899, 24.2656185899]; breaks: none; doorway row {'n_nonTypeI': 0, 'n_sig': 26, 'r': 4.5156185899}
- β = 1.125: Tier M 7.291058238512299e-08; FD 34 -> decided 34; novel FD 34 -> decided 34; span [24.2156185899, 24.3656185899]; breaks: none; doorway row {'n_nonTypeI': 0, 'n_sig': 26, 'r': 4.5156185899}
- β = 1.1875: Tier M 6.858486734696522e-08; FD 51 -> decided 51; novel FD 51 -> decided 51; span [24.2156185899, 24.4156185899]; breaks: none; doorway row {'n_nonTypeI': 0, 'n_sig': 26, 'r': 4.5156185899}
- β = 1.25: Tier M 6.469549989781441e-08; FD 79 -> decided 79; novel FD 79 -> decided 79; span [24.2156185899, 24.5156185899]; breaks: none; doorway row {'n_nonTypeI': 0, 'n_sig': 26, 'r': 4.5156185899}
- β = 1.3125: Tier M 6.11849741035067e-08; FD 101 -> decided 101; novel FD 101 -> decided 101; span [24.2156185899, 24.5656185899]; breaks: none; doorway row {'n_nonTypeI': 0, 'n_sig': 26, 'r': 4.5156185899}
- β = 1.375: Tier M 5.800446466358219e-08; FD 123 -> decided 123; novel FD 123 -> decided 123; span [24.2156185899, 24.6156185899]; breaks: none; doorway row {'n_nonTypeI': 0, 'n_sig': 26, 'r': 4.5156185899}
- β = 1.4375: Tier M 5.511246731108087e-08; FD 145 -> decided 145; novel FD 145 -> decided 145; span [24.2156185899, 24.7156185899]; breaks: none; doorway row {'n_nonTypeI': 0, 'n_sig': 26, 'r': 4.5156185899}
- β = 1.5: Tier M 5.2473665692525806e-08; FD 168 -> decided 167; novel FD 168 -> decided 167; span [24.1656185899, 24.7656185899]; breaks: none; doorway row {'n_nonTypeI': 0, 'n_sig': 26, 'r': 4.5156185899}
- β = 1.625: Tier M 4.783897271555055e-08; FD 215 -> decided 213; novel FD 215 -> decided 213; span [24.1656185899, 24.8656185899]; breaks: none; doorway row {'n_nonTypeI': 0, 'n_sig': 26, 'r': 4.5156185899}
- β = 1.75: Tier M 4.3906737351069596e-08; FD 261 -> decided 259; novel FD 261 -> decided 259; span [24.0156185899, 24.9156185899]; breaks: none; doorway row {'n_nonTypeI': 0, 'n_sig': 26, 'r': 4.5156185899}
- β = 1.875: Tier M 4.053300728278525e-08; FD 309 -> decided 307; novel FD 309 -> decided 307; span [23.9156185899, 25.0156185899]; breaks: none; doorway row {'n_nonTypeI': 0, 'n_sig': 26, 'r': 4.5156185899}
- β = 2.0: Tier M 3.760930147051174e-08; FD 351 -> decided 350; novel FD 351 -> decided 350; span [23.7656185899, 25.0656185899]; breaks: none; doorway row {'n_nonTypeI': 0, 'n_sig': 26, 'r': 4.5156185899}
Nucleation: FD 1.0625; decided 1.0625. Tier M positive at every rung: True. The β = 1 base set (FD failing radii at β = 1.0): [].

ENTRY ITEM (i) — 935'S ONSET AT r = 24.1656185899, DECIDED AT EVERY RUNG ON THIS MEMBER: β = 1.0: decided 0; β = 1.0625: decided 0; β = 1.125: decided 0; β = 1.1875: decided 0; β = 1.25: decided 0; β = 1.3125: decided 0; β = 1.375: decided 0; β = 1.4375: decided 0; β = 1.5: decided 0; β = 1.625: decided 1; β = 1.75: decided 4; β = 1.875: decided 5; β = 2.0: decided 6. Against 935's decided counts on 933's member ({'1.5': 0, '1.625': 1, '1.75': 4, '1.875': 5, '2.0': 6}): matches at the shared rungs = True.
ENTRY ITEM (ii) — THE FRONT'S ANCHOR AT R_NUC = 24.2156185899, BANKED IN FULL, EXACT FORM: β = 1.0: FD 0 -> exact decided 0 (dirs []); β = 1.0625: FD 8 -> exact decided 8 (dirs [0, 2, 6, 15, 19, 23, 24, 25]); β = 1.125: FD 13 -> exact decided 13 (dirs [0, 1, 2, 3, 6, 7, 10, 11, 15, 19, 23, 24, 25]); β = 1.1875: FD 13 -> exact decided 13 (dirs [0, 1, 2, 3, 6, 7, 10, 11, 15, 19, 23, 24, 25]); β = 1.25: FD 16 -> exact decided 16 (dirs [0, 1, 2, 3, 6, 7, 10, 11, 14, 15, 19, 20, 22, 23, 24, 25]); β = 1.3125: FD 16 -> exact decided 16 (dirs [0, 1, 2, 3, 6, 7, 10, 11, 14, 15, 19, 20, 22, 23, 24, 25]); β = 1.375: FD 17 -> exact decided 17 (dirs [0, 1, 2, 3, 6, 7, 10, 11, 14, 15, 18, 19, 20, 22, 23, 24, 25]); β = 1.4375: FD 18 -> exact decided 18 (dirs [0, 1, 2, 3, 5, 6, 7, 10, 11, 14, 15, 18, 19, 20, 22, 23, 24, 25]); β = 1.5: FD 19 -> exact decided 19 (dirs [0, 1, 2, 3, 5, 6, 7, 10, 11, 14, 15, 16, 18, 19, 20, 22, 23, 24, 25]); β = 1.625: FD 21 -> exact decided 21 (dirs [0, 1, 2, 3, 4, 5, 6, 7, 10, 11, 14, 15, 16, 18, 19, 20, 21, 22, 23, 24, 25]); β = 1.75: FD 21 -> exact decided 21 (dirs [0, 1, 2, 3, 4, 5, 6, 7, 10, 11, 14, 15, 16, 18, 19, 20, 21, 22, 23, 24, 25]); β = 1.875: FD 21 -> exact decided 21 (dirs [0, 1, 2, 3, 4, 5, 6, 7, 10, 11, 14, 15, 16, 18, 19, 20, 21, 22, 23, 24, 25]); β = 2.0: FD 21 -> exact decided 21 (dirs [0, 1, 2, 3, 4, 5, 6, 7, 10, 11, 14, 15, 16, 18, 19, 20, 21, 22, 23, 24, 25]). Against 939's quoted decisions ({'1.0625': {'exact_decided': 8, 'genuine_bad_dirs': [0, 2, 6, 15, 19, 23, 24, 25]}, '2.0': {'exact_decided': 21, 'genuine_bad_dirs': [0, 1, 2, 3, 4, 5, 6, 7, 10, 11, 14, 15, 16, 18, 19, 20, 21, 22, 23, 24, 25]}}): matches = True.
THE REFINED EVENT (E-941-10): at r = 4.3056185899, decided at every rung β ≥ 1.375: β = 1.375: decided 0; β = 1.4375: decided 0; β = 1.5: decided 0; β = 1.625: decided 0; β = 1.75: decided 0; β = 1.875: decided 0; β = 2.0: decided 0. Any genuine: False.

DEFENDED DETERMINATIONS: β = 1 lattice form True; β = 1 governing form False; β = 0 governing form True; gate scope False. The member is defended at β = 0 only. NOT FTL-legal; Gate-69 registration does not fire.

SPEND (E-941-11): 43 audits / cap 150; 4795 screens / cap 25000; 1877 refined evals / cap 2500. Fence: 0.79 h of 96 h.

DESK: NO DATA CONTACT.
