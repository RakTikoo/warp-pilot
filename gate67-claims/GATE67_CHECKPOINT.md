# PHASE 669 — GATE-67 — CHECKPOINT

Charge: ledger entry 1665. Registration:
work/p669_registration.md (filed before
deciding computation). Subject: 668's
defended candidate (data/
p668_defended_candidate.json, sha256
77fe178fff435332dbe81d1b7f528214b8cf
62e4b7253cb2ac5edebe6bcbc117).

STATUS: **GATE-67 PASSES** (SS9
scorecard in results/p669_memo.md;
machine record results/
p669_verdict.json). Gate-scope worst
+2.09996550204299403e-07 (DEC,
r = 27.104878048780503); legality
True at both spacings (ratios 960.7 /
3422.1); gap-map bottom
+6.896234812960969e-05; R1 breaks 0;
the 50-digit panel concurs at the
deciding points MP1-MP4 (MP4 mp DEC
+1.984295e-07 — the tightest margin);
R2 closes (A-669-6/7); R3 holds
(A-669-8); R4 appendix written. The
v1.57.0 bundle is assembled at
results/bundle_v1.57.0/ for PARENT
verification. NOTHING IS PUSHED.
Amendments A-669-1..8 and incidents
I-669-1..4 are on the record for
parent ratification.
SS3 gap map BANKED: map_bottom
+6.896234812960969e-05 (significant
Type-I polished bottom; 38 starts;
every anatomy/vacuum start recorded
nonsignificant). SS6 R1 BANKED:
breaks 0, significant non-Type-I
flags 0, evals 14,366/35,000.
SS5(ii)(a) float64 formula check
relaunched (codegen-bound under
fleet contention; the banked That
expressions are very large —
evaluation route is lambdify, no
cse/together: both probed and
abandoned as slower).

Fence: 48 h from EC-669-1's launch
(stamp: results/p669_wall_start.txt).

## LOG
- GATE-67 PASSES. SS9 scorecard all
  PASS (results/p669_verdict.json).
  Bundle assembled at results/
  bundle_v1.57.0/gate67-claims/
  (46 files; MANIFEST verified 46/46
  by extracted-hash comparison).
  Awaiting parent verification; the
  coordinator does not push.
- I-669-4: a third service restart
  killed the SS4 panel eval after
  MP1-MP3 banked (incremental banking
  held; relaunched, resumes at MP4).
  MP1/MP2 (r = 27.105, the deciding
  point): mp DEC +2.117861e-07,
  Type-I True. MP3 (gap-map bottom,
  r = 16.156): mp DEC +6.895991e-05.
  Panel run history: run 1 (exact
  Rational coordinates) abandoned at
  16 min, no point — coefficient
  swell; run 2 died on a type bug
  (nested list passed to
  margins_mp_repaired, which indexes
  That[i, j]; fixed to mp.matrix).
- SS5(ii)(a) check COMPLETE: worst
  5.354e-09 vs the original 5e-9 band
  (pass=False on the record); the
  exceedance is the single r = 4.800
  point, attributed by the discrim
  read to wa's truncation; A-669-7's
  recalibrated band is met at all
  20 points (formula vs audit4 worst
  at the exceedance point 1.774e-10).
- I-669-3: a second service restart
  killed the SS5(ii)(a) substitution
  check at 18/20 points (rows survive
  only as log lines, preserved as
  p669_sym2eval_check_run1.log). The
  check now banks incrementally per
  point and resumes; relaunched.
  Noted from run 1's 18 points: worst
  formula-vs-wa diff 5.354e-09 at the
  r = 4.800 point (all four channels,
  identical) — above the registered
  5e-9 band; the audit4 discrimination
  read is owed before disposition
  (bar-calibration family vs formula
  error).
- I-669-2: the contracted That forms
  (~1e7+ nodes) defeated lambdify
  (silent death, presumed OOM under
  fleet memory pressure) and cse /
  together probes; arm (ii) evaluates
  by Ricci-stage substitution
  (A-669-6). First check point agreed
  at 1.118e-09.
- I-669-1: a service restart killed
  the SS3 gap-map run (21/38 starts
  logged, all endpoints nonsignificant;
  log preserved as p669_gapmap_run1.log)
  and the SS5(ii)(a) float64 check
  (no output; log preserved). Both
  relaunched unchanged.
- Registration filed (SS0-SS11).
- Non-deciding timing probe run
  (work/p669_probe.py): build 19.7 s;
  wa.audit 0.34 ms/pt; audit4 0.71
  ms/pt; full_audit 6.3 s, legal True.

DESK: NO DATA CONTACT
