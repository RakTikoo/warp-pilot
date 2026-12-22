# Phase 1129 — Memo: THE CONFIRMING KILL-TEST AT THE DESIGN FLOOR

Verdict: **K1 — the budget-shaped schedule carries at
densified strength at the design floor. The campaign's first
densified carry; route (B)'s instrument is validated at this
strength.**
Charged in ledger entry 2208. Registration:
phase1129/results/p1129_registration.md (written before any
deciding read of this phase; the pose record preceded it, as
the charge requires).

## 1. Entry controls (stage 0 — all pass)

Spend 6 audits / 352 screens / 17 refined — 1128's measured
actuals, reproduced exactly.

- EC-1129-FIELD (uncharged arithmetic): 1128's field
  re-derived from phase1127/results/p1127_budgets.json; the
  five envelope points, the six segment integrals and all
  five T_min variants match 1128 registration section 4's
  quoted values and the banked p1128_field.json at diff 0.0.
- EC-1129-BUDGETS: the five envelope-argmin pairs re-located
  by 1127 stage 2b's code path verbatim — every bracket,
  floor control, ceiling control and bisection count
  reproduced at diff 0.0 (52 screens; 3 refined for the
  anchor pair's hairline contingency, exactly as banked).
- EC-1129-DEBT: the 6 mid-slices re-read at f64 under the
  extended form at T = 8.126464, checkpointed slice by
  slice — every record canon-equal to
  phase1127/results/p1127_midslices.json (the 608 census
  reproduced 62 / 0 / 254 / 215 / 63 / 14); the 14 events
  of u = 0.8943375672974064 adjudicated at mp and matched
  at diff 0.0 on (typeI_mp, mm, mp_failed) against
  p1127_adj.json, both sides through .get (the I-1128-1
  form).

## 2. The pose (charge i) — as built

On 1128's field, the time-optimal rate-shaped schedule of
1128 registration section 4: dbeta/dt = sf * E(beta),
sf = 0.5, realised as prescribed jets from the integrated
(t, beta, betadot, betaddot) table (125,044 nodes; beta and
dbeta/du by cubic Hermite in u, betaddot by linear
interpolation of the table's betaddot column; exact at
nodes). Full record: p1129_schedule.json.

- THE DEVIATION, as registered before the read: the
  construction cannot saturate the design point exactly —
  the design figure is the unsmoothed account's
  saturation, and the pose's endpoints are rest endpoints.
  The corners are smoothed INSIDE the envelope by the ramp
  rho = x^(3/4) over a beta-layer of delta = 1e-5 at each
  end (both layers inside the field's floored edges, where
  E is constant, so the cost is analytic: 3*delta/R_edge
  per end = 0.102371 entry + 0.002016 exit), and the rate
  law carries a relative margin of 1e-7 so the realised
  schedule's compliance is a read with slack. ACHIEVED
  T = 212.8425681004271 against the design
  T = 212.73816316819784: +0.10440493222924374 (+0.0491%).
  The closed form reproduces the numeric table's total to
  -3.04e-08. The read ran at the achieved T, per the
  charge.
- DENSE COMPLIANCE (1128 section 4's form, on the realised
  schedule through its own beta_jets): betadot <=
  sf * E(beta) at 10,001 equispaced u and the 10,000
  interval midpoints — max ratio 0.9999999003134074, slack
  9.97e-08, compliant at all 20,001 evaluations; the
  field's own variation between check points bounded by
  max |Delta ln E| = 0.01185 per check interval (the
  midpoint guard reads the realised ratio directly).
- BETA-DOUBLE-DOT, as registered: the field's
  betaddot-insensitivity is inherited (1121's D0 control;
  1127's census), not re-derived. The posed schedule's
  |betaddot| at the 13 grid slices is <= 2.895e-4 — inside
  the scale the D0 control evidenced (2.6e-3). On the
  dense mesh it reaches 8.27e-3 in the interior and peaks
  inside the corner layers (node max 15.25 at
  beta = 1.2499916, u within ~1.3e-5 of the endpoint,
  where no slice reads; the endpoint slices read
  betaddot = 0.0 exactly). The read below exercises the
  inheritance at slice strength and it holds; the
  between-slice betaddot peaks remain unread by this
  instrument, as registered.

## 3. The read (charge ii) — the deciding record

TD-DENSE-13 AS A PLAIN GRID at T = 212.8425681004271 under
the budget-shaped schedule (no slice an assumed centre;
betadot vanishes only at the endpoints). Slice reads
charged before each read and checkpointed to
p1129_slices.json before any adjudication (the I-1126-3
rule). Per slice:

| u | beta | betadot | Tier M nonvac | debt f64 | debt mp |
|---|---|---|---|---|---|
| 0.0 | 1.0 | 0.0 | +3.4117836201304046e-14 | 0 | 0 |
| 0.10566243270259354 | 1.0065608084670836 | 2.930620580960303e-4 | +3.3993971410088054e-14 | 0 | 0 |
| 0.21132486540518708 | 1.013151616934166 | 2.9306205810615776e-4 | +3.3918800704774477e-14 | 0 | 0 |
| 0.25566243270259353 | 1.0159172206258398 | 2.9306205811066187e-4 | +3.3887485007579135e-14 | 0 | 0 |
| 0.3 | 1.018709460800936 | 3.0356505093364624e-4 | +3.3854327115531557e-14 | 0 | 0 |
| 0.4 | 1.0257043580197667 | 3.5655841814454133e-4 | +3.376771465298317e-14 | 0 | 0 |
| 0.5 | 1.0340446880822045 | 4.3196690361444796e-4 | +3.366388222636322e-14 | 0 | 0 |
| 0.55 | 1.0389034122876821 | 4.8304663301057565e-4 | +3.360297556696817e-14 | 0 | 0 |
| 0.6 | 1.0443743034018056 | 5.4782668593354656e-4 | +3.353389953989612e-14 | 0 | 0 |
| 0.6943375672974064 | 1.0570565145799866 | 7.3339558939372977e-4 | +3.337100664053695e-14 | 0 | 0 |
| 0.7886751345948129 | 1.075037066586918 | 1.1090822461725736e-3 | +3.305416094242731e-14 | 0 | 0 |
| 0.8943375672974064 | 1.1150090321131747 | 3.2334922540426378e-3 | +3.1404843419745936e-14 | 0 | 0 |
| 1.0 | 1.25 | 0.0 | +3.166782786427843e-14 | 0 | 0 |

- THE F64 CENSUS IS 0. There was nothing to adjudicate:
  the adjudication list was empty, the refined cap set
  from the census was 0, and the empty adjudication and
  attribution records are banked explicitly
  (p1129_adj.json, p1129_attributions.json) so the zero
  is a record, not an absence. THE BAR — MP DEBT 0 ON
  THE 13-SLICE GRID — PASSES, and passes already at f64
  strength: the carry is not an mp-rescue of an f64
  failure, it is clean at the cheaper strength outright.
- CLASSIFICATION: D 0 / E 0 / F17 0 / C 0 / other 0.
  C is not a target; nothing at the anchor broke, at any
  slice. PROMOTED was not fired.
- The Tier M nonvac at every slice is dust-scale
  positive and tracks the frozen record's Tier M at the
  visited beta (the endpoint slices reproduce the banked
  frozen values at beta = 1.0 and beta = 1.25 exactly:
  3.4117836201e-14 and 3.1667827864e-14). The motion
  terms at the posed rates move no slice's deciding
  margin off its frozen value at f64 strength — the
  schedule's betadot sits at half the field's proven-
  clean envelope everywhere, and the field's prediction
  is borne out at every grid point, including the six
  midpoints whose betadot under the old form carried
  the 608 debt (their posed betadot here is 26x to
  218x under the old form's, at different visited
  states).

## 4. What the validation covers (the K1 scope, stated)

Route (B)'s instrument — the budget field — is validated
at exactly this strength: the field at its five located
points and the log-linear interpolation between them, the
floored edges, the safety factor sf = 0.5, on 1105's
standing path, at the achieved T, on the 13-slice
densified grid. The field's exclusion of radii outside
its 43-radius binding set is also exercised by this read
(the grid covers the full Tier D point set at every
slice; no point at any radius broke) — at grid strength,
not between grid points. Nothing beyond that scope is
certified: not the field at other safety factors, not
other paths, not between-grid content (route (C) remains
the only true certificate form), and not the corner
layers' betaddot peaks, which no slice reads.

## 5. Campaign state after this verdict

The re-timed descent's densified record now has its first
carry: the pose from beta = 1.0 to beta = 1.25 completes
in T = 212.8425681004271 under a budget-shaped schedule
with mp debt 0 on the TD-DENSE-13 grid. The descent's
floor question is thereby transformed, as 1128's parent
disposition posed it: the floor now comes down by raising
the well's budget — the deep narrow well at
r = 24.2656185899 over beta in [1.01718, 1.082885] costs
57.81 of the sf = 1 account and its entry edge 29.31
more, of the 106.37 total — or it does not come down.
The well attack (a budget is a property of the visited
frozen state, 1121: writes at that address that raise its
frozen margin raise its budget) was named and posed in
entry 2208, NOT charged; its scoping prices from this
read, and any budget-raising claim is itself read through
the same field this phase validated. The slice-grid
carries at T = 12.6976 / 10.15808 / 8.126464 (1122–1125)
stand in slice-grid strength; the densified failure at
T = 8.126464 (1127, debt 608) stands as read. No
densified T* below the design floor is quoted: the
account's floor is T_min(sf = 1) = 106.36908158409892,
and no schedule at any T in (8.126464, 212.74) has been
posed or read.

## 6. Incidents

None. (The pre-existing p752_lib import RuntimeWarning
appears in the stage logs, as throughout the lineage; no
deciding read touched it.)

## 7. Spend

19 audits / 1,002 screens / 17 refined against caps
28 / 4,000 / 900. Stage 0: 6 / 352 / 17 (1128's actuals,
reproduced). The pose: 0 / 0 / 0 (arithmetic). The grid
read: 13 audits / 650 screens / 0 refined — the priced
read exactly (13 audits, 13 x 50 screens, adjudication
refined = the run's own census count = 0).
