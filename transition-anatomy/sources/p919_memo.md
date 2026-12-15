# Phase 919 — THE FIT AT SPEED ON THE REALISED CARRIER

The three goals: (1) a working FTL drive, (2) a functional wormhole, (3) the best subluminal record. This phase serves goal (1): it re-poses 863's fit-at-speed charge on the supply 916 banked — the realised bump carrier — under 863's registered reopening condition, met by 916's R1.

## VERDICT: F3 — THE SPEED WALL STANDS ON THE NEW SUPPLY

## Entry controls

- EC-919-a: 916's realised field rebuilt (E3, 1,062,573 DOF); dev_max / dev_rms and the realised audit reproduced at diff 0.0: True
- EC-919-b: 857's beta = 0.5 / 0.75 jet-form carry reads reproduced at diff 0.0: True
- EC-919-c: the boosted realised audit at beta = 0 reproduces the realised audit at diff 0.0: True
- EC-919-d: the in-frame audit machinery at beta = 0 reproduces the realised audit at diff 0.0: True; unbind restoration diff 0.0

## Stage 1 — the rigid carry of the realised field

- beta = 0.5: admissible True; delta_set_max 2.7465005371229393e-04 (cap 3.0e-04); closes_t0 True; grid closes True; failing faces: []
- beta = 0.625: admissible False; delta_set_max 3.8655507649817874e-04 (cap 3.0e-04); closes_t0 True; grid closes True; failing faces: ['delta_le_cap']
- beta = 0.75: admissible False; delta_set_max 6.1465325608270804e-04 (cap 3.0e-04); closes_t0 True; grid closes True; failing faces: ['delta_le_cap']
- beta = 0.875: admissible False; delta_set_max 1.3040081172242890e-03 (cap 3.0e-04); closes_t0 True; grid closes True; failing faces: ['delta_le_cap']
- diagnostic beta = 0.99: delta_set_max 1.7195225370655712e-02; closes_t0 True; grid closes True
- diagnostic beta = 0.999: delta_set_max 1.7266415543638330e-01; closes_t0 True; grid closes True
- beta = 1 limit: delta_set_max ~ gamma^2 x 3.4548669515433659e-04 (argmax r 1.8902439024390244e+01); first failing rung: 0.625

## Stage 2 — the in-frame re-fit

### beta = 0.75
- dstar(beta) = 2.0080593771994789e-04 (over cap: False) — the perfect-fit delta floor of the registered target
- warm start (916's coefficients under the bound map): dev 7.7617404620994345e-04; audit admissible False, delta 7.7334670104354424e-04, failing faces: ['delta_le_cap', 'closes_t0', 'grid_closes_every_instant']
- L2 pre-fit: dev 4.0362861216266356e-04; audit admissible False, delta 4.0160573617678216e-04, failing faces: ['delta_le_cap', 'closes_t0', 'grid_closes_every_instant']
- minimax (start l2_endpoint, stop screen_guard): dev 3.2179641207425737e-04; anatomy {'dev_max': 0.0003217964120742574, 'dev_rms': 0.00011861082918738533, 'argmax_flat_idx': 240, 'argmax_r': 10.365853658536587, 'argmax_radius_idx': 1, 'n_above_req': 6146, 'n_above_1e-4': 3363, 'n_above_5e-5': 5730, 'worst_radii': [{'radius_idx': 1, 'r': 10.365853658536585, 'dev_max': 0.0003217964120742574}, {'radius_idx': 2, 'r': 10.609756097560975, 'dev_max': 0.0003100418003348369}, {'radius_idx': 29, 'r': 17.19512195121951, 'dev_max': 0.00030443508532312973}, {'radius_idx': 3, 'r': 10.853658536585368, 'dev_max': 0.0003035084761367091}, {'radius_idx': 4, 'r': 11.097560975609756, 'dev_max': 0.00029265869088992313}, {'radius_idx': 6, 'r': 11.585365853658537, 'dev_max': 0.0002832474197958768}, {'radius_idx': 13, 'r': 13.292682926829269, 'dev_max': 0.0002717051651581421}, {'radius_idx': 35, 'r': 18.65853658536585, 'dev_max': 0.00026833470666389934}], 'per_radius_max': [0.0002137262829509389, 0.0003217964120742574, 0.0003100418003348369, 0.0003035084761367091, 0.00029265869088992313, 0.000264670825678146, 0.0002832474197958768, 0.00025072745108215385, 0.00023760802252307194, 0.00023272055086887147, 0.00023320411600138145, 0.00020758469118614816, 0.00019594229590431134, 0.0002717051651581421, 0.00019368705163977276, 0.00016721573753151662, 0.00022658405712965541, 0.0001658898974578694, 0.00013179417563091613, 0.0001302844332288483, 0.00012564462701826997, 0.00012610399011283267, 0.00011620090768996793, 0.0001152094768893975, 0.00011168943136690962, 0.00011438779413025754, 0.00013243687710686342, 0.00016175639154969988, 0.0002547663403986597, 0.00030443508532312973, 0.00019909017593498717, 0.00014677370508425297, 0.00012971929055791652, 0.0001533726265089015, 0.00017631773502783642, 0.00026833470666389934, 0.0002290917815001587, 0.00019401795418286244, 0.0001453455580743511, 0.00015657545439228774, 0.00014610623589632484]}
  minimax audit admissible False, delta 3.2059495633491989e-04, set_sec_min -3.4142066972613718e-03, grid worst_sec -3.4343613014773192e-03, failing faces: ['delta_le_cap', 'closes_t0', 'grid_closes_every_instant']

## Spend

14 of 30 audits, 8008 of 10,000 screens, 14 of 300 refined evals.

DESK: NO DATA CONTACT
