# PHASE 915 — THE SHELF TRANSFER

**VERDICT: B1 — THE TRANSFER PAYS.** A carriage is banked:
`phase915/results/p915_member_carried.json` (build form
p915-shelf-transfer), the composition of both pairs' t1
shelf writes on 908's carried member. Both target blocks
are 0 at both scopes at full floors, all extended-form
guards pass, and the confirmation re-read is exact. The
carried member is the new standing best on this lineage:
on-lattice debt 208 → **104** (gate) / 210 FD → **104
exact-corrected** (β1). NOT defended, NOT FTL-legal
(step legs < 1.0); Gate-69 does not fire. DESK: NO DATA
CONTACT. No ledger append (the parent enters verdicts).

## Entry control (E-915-2) — PASS, all 22 checks

908's carried member re-derived through its own build
path (build905): legs/objectives rt-equal, signature
canon-equal, floors905 dict equal (holds, spent []),
gate debt {208, doorway 78, inscope 130}, β1 debt {210,
78, 132, 9 radii}, gate map and eigenvalue summary equal
to 908's banked a1 records, F9 at the reference
(+8.211979711590172e-08, spend 0.0). Cross-form control:
build915 at the seed specs reproduces build905's S grid
at diff 0.0 and its full battery exactly.

## The ladder (E-915-3) — the coverage law transfers

Screens (all 10 rungs + the seed), per pair, block
(gate/β1) at shelf margin m from both ramp edges:

| rung | m | band_right | cf_17p4 |
|------|------|-----------|---------|
| t1 | 0.005 | **0 / 0** | **0 / 0** |
| t2 | 0.010 | **0 / 0** | **0 / 0** |
| t3 | 0.015 | **0 / 0** | **0 / 0** |
| t4 | 0.020 | 51 / 52 | 51 / 52 |
| t5 | 0.0275 | 52 / 52 | 52 / 52 |

The two pairs behave identically (mirror images). The
coverage cliff sits between m = 0.015 and m = 0.020: at
m = 0.020 the bad radii lie 0.0106 / 0.0094 inside the
shelf joins and do not clear; at m = 0.015 they lie
0.0156 / 0.0144 inside and clear completely. Full
batteries on t1/t2/t3 per pair (+ the q = 0.25 controls)
confirm the screens exactly: target block 0 at both
scopes, floors915 holds with spent [], eigenvalue read
clears, β1 dense worst at the reference (F9 spend 0.0),
step legs 0.986842 / 0.986673 for every clearing rung.

**The level is inert on the transfer** (905's law
extends): the q = 0.25 control at t1 is legs-rt-equal
to the q = 0.5 rung for both pairs, pair sums equal.

## The composition (E-915-6) — exactly additive

Best writes by the registered order: br_t1 + cf_t1
(shelf [15.94, 16.04] at L1 = 0.054987060766240214;
shelf [17.49, 17.59] at L1 = 0.06170069522063065; the
doorway A1 shelf unchanged). The composition's target
blocks equal the singles' exactly (0/0 both pairs, both
scopes) — additivity exact, as the disjoint supports
predict. Composition legs: gate step 0.9912280701754386,
β1 step 0.9910593792172739 (seed: 0.9824561403508771 /
0.9822874493927125); gate Tier M +2.1117244022261854e-07;
β1 Tier M +8.315388894943352e-08; F9 at the reference.

## Extended form (E-915-5) — guards pass on all three candidates

Extended analysis ran on br_t1, cf_t1 and the
composition; **all guards pass on all three**:

- (a) No new bad radius anywhere — the FD form is
  already empty; zero exact adjudications were needed.
- (b) Zone totals: doorway zone held at 228 / 230;
  each pair zone falls 156 → **103 (gate) / 104 (β1)**.
- (c) The cluster shell is exactly untouched under the
  seed's extended blocks (52/scope, the two cluster
  radii at their baseline counts).
- (d) No unexplained negatives.
- (e) On-lattice blocks held: doorway 78/78, band_left
  26 (β1 FD 28 via the registered artefact pair at
  12.6156185899), all others 0.

**The pair zones' residual off-lattice debt is the
edge radii, exactly as the coverage law predicts:** per
pair and family, the mid radii 0.0056 inside the ramp's
lower edge and 0.0044 inside its upper edge (26 each),
and the irr radii at the joins' stencil reach
(15.950973929 at 25–26, 16.050973929 at 26 — the second
sits 0.006 OUTSIDE the ramp's top edge). The interior
off-lattice radii (mid 15.9906185899, irr 16.000973929,
and mirrors) clear with the shelf interior. No in-ramp
shelf can interior-cover the edge radii; that residue
(103/104 per pair per scope) is a property of the ramp
edges, not of the shelf write.

## Carriage (E-915-7) — route (1), the composition

The composition is carriage-eligible (floors915 spent
[], eig clears), guards pass, target total 0 < 104.
Confirmation: fresh deciding + gate-map re-read under
the compconf tag — signature canon-equal
(round_signature915), legs rt-equal, gate debt equal;
banked as `p915_member_carried.json`. (The singles
br_t1 / cf_t1 also satisfy route (2)'s conditions
individually; the composition dominates and was
carried.) The member's corrected debt map: on-lattice
gate 104 {doorway 78, band_left 26}; β1 FD 106,
exact-corrected 104; off-lattice zones doorway 228/230,
band_right 103/104, cf_17p4 103/104; cluster shell
52/scope.

**What remains on the standing best:** the doorway
block (78 on-lattice; 911's r1 quote of 26 is gated on
914's displacement check — disjoint from this phase's
addresses, and any composition of the two carriages is
the parent's separate charge, per the brief), band_left
26, the pair zones' edge radii off-lattice, and the
cluster shell off-lattice. The dense-step leg is still
the sole failing family; nothing here is defended or
FTL-legal.

## Spend and incidents

Spend **128 audits / 16,210 screens / 23 refined**
against caps 150 / 20,000 / 4,000; inside the 96 h
fence. Incidents, none affecting a deciding read:
(I-915-1) the driver's first scan transcription
selected scan points by Cartesian x instead of radius
norm with a per-radius threshold — caught when the
extend stage crashed on an empty selection before any
scan record banked; the functions were replaced with
911's verbatim forms (norm selection, the global
rho-peak threshold) and the stage re-ran clean.
(I-915-2) the batteries stage was SIGTERM-killed once
mid-run (VM); all banked reads were skipped on
relaunch, no loss. (I-915-3) one entry-stage check
compared the eigenvalue summary against the wrong
banked record's key and threw before the cross-form
battery; fixed and re-run — the seed battery itself had
already matched on every value.
