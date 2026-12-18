# Phase 989 — SECTOR HEALTH: the eliminative screen

VERDICT: **H1 — ALL SECTORS HEALTHY at screen scope** (scope
stated per sector below). Nothing is eliminated. In
particular the KK dilaton sector — the sector the standing
member 982 is built in — is healthy at the member's own
field values, so the HD line does NOT die at this screen;
984/985 proceed against a sector that passes.

Spend: 1 / 150 audits, 2,243 / 120,000 screens, 0 / 12,000
refined (results/p989_spend.jsonl, mirrored per stage).
DESK: NO DATA CONTACT.

## What the screen is

For each live supply sector, at the field values it actually
takes in the standing objects: (a) GHOST — sign of the
perturbation kinetic term; (b) GRADIENT — sound-speed
squared, sign and magnitude (superluminal propagation would
be flagged and characterised, not auto-eliminating);
(c) TACHYON — sign of the perturbation mass squared. Each is
derived from the sector's action AS BUILT in this programme
(the build libs and registrations carry the definitions).
This is a classical linear-perturbation screen of the
sectors' actions. A pass certifies nothing beyond the
screen: it is not a dynamical-stability certificate for any
member (test-ladder rung 3 remains open programme-wide).

## 1. KK DILATON — the standing member's sector (decisive)

**As built** (954 registration E-954 HD; 962 registration
E-962-1/3; p954_lib `derivs_hd`): 5D Kaluza-Klein read in
the 4D Einstein frame, g_E = exp(2 sigma) * g-hat; the
audited SET is the reduction's total, T = G[g_E]/(8 pi);
fiber size exp(sigma), Phi = exp(2 sigma), Phi1 face
Phi in [0.25, 4.0].

**The ansatz, fixed by the build's own two statements.**
(i) g_E = exp(2 sigma) g-hat; (ii) fiber block
exp(2 sigma) dy^2 (fiber size exp(sigma)). Writing the 5D
metric over g-hat as ds5^2 = exp(2p sigma) g-hat +
exp(2 sigma) dy^2, the Einstein-frame condition (the
coefficient of R_E in sqrt(-g5) R5 sigma-independent)
forces p = 1/2. In Einstein-frame variables the ansatz is
therefore the textbook KK form

  ds5^2 = exp(-sigma) gE_mn dx^m dx^n + exp(2 sigma) dy^2,

i.e. ds5^2 = exp(2A sigma) gE + exp(2B sigma) dy^2 with
A = -1/2, B = +1, satisfying 2A + B = 0 identically.

**Derivation (stage 1, sympy, exact).** For gE = Minkowski
and sigma = sigma(t, x), with B = -2A (the whole
Einstein-frame family):

  sqrt(-g5) R5 = 5A (sigma_tt - sigma_xx)
                 + 15 A^2 (sigma_t^2 - sigma_x^2)
                 + (the R_E term, coefficient +1),

exactly. The Box-sigma term has a constant coefficient
(5A), so it is a total derivative in the action and drops.
The reduced action is therefore

  S = (L_y / 16 pi G5) ∫ sqrt(-gE) [ R_E
        - 15 A^2 (d sigma)^2 ]  (+ boundary),

with (d sigma)^2 in signature (-,+,+,+). Reading off:

- **(a) GHOST: NONE.** The sigma kinetic coefficient is
  +15 A^2 (coefficient of sigma_t^2), strictly positive for
  every A != 0 in the family; at the build's A = -1/2 it is
  15/4. The graviton coefficient is +1 (Einstein frame,
  G5 > 0). The KK vector is absent from the ansatz
  (block-diagonal reduction; its zero-background sector is
  Maxwell's, healthy). The result is not an accident of the
  parametrisation: alpha = 15 A^2 over the whole family.
- **(b) GRADIENT: c_s^2 = 1 EXACTLY** (-beta/alpha =
  15 A^2 / 15 A^2). The dilaton perturbation is a minimally
  coupled massless scalar on gE; its principal symbol is
  gE's inverse metric. Luminal — the superluminal flag is
  NOT raised; no gradient instability.
- **(c) TACHYON: NONE.** The reduction generates no
  potential (checked exactly: R5 = 0 for constant sigma on
  flat gE), so the bare mass is m^2 = 0 — zero, not
  negative. No stabilisation potential exists in the
  954/962 build (contrast the old N1 file's named
  assumption; the built sector has none), so there is no
  V''(sigma) term to sign.

**At the member's actual values (stage 2**, through the
member's own build route, build982 / the analytic Carrier
of p982-hd-native-analytic, 200,001-point grid on
r in [0.80, 26.0]):

- sigma in [-0.01350374176909192, +0.012912951943756563];
  |sigma| max 0.013504 at r = 15.897824.
- Phi = exp(2 sigma) in [0.9733539573655748,
  1.0261622820572422] — deep inside the Phi1 face
  [0.25, 4.0]; fiber size exp(sigma) in [0.98659, 1.01300],
  within 1.3% of the unloaded fiber.
- |sigma'| max 14.580725157643847 (r = 4.289318, doorway);
  |sigma''| max 472039.62333786744 on the grid
  (r = 2.365802; a grid read at spacing 1.26e-4 against the
  narrowest bump width 2e-4, quoted as a read, not a
  bound). sigma = 0.0 exactly at every far radius sampled.

The health coefficients above are constants of the action
(they do not depend on sigma, sigma' or sigma''); the only
degeneracy locus of the reduction is Phi -> 0 or infinity,
i.e. |sigma| -> infinity. The member sits at |sigma| <=
0.0135, four orders of magnitude in the exponent away from
it. The large background jets (sigma', sigma'') feed the
background stress — already EC-audited in 982/983 — and the
perturbation equation's friction terms; they cannot flip
the principal symbol or the kinetic sign. **The HD sector
is healthy at the member's values; the HD line survives
the screen intact.**

## 2. MINIMAL COMPLEX SCALAR (580; 609/613 endpoints)

As built (p580_stageR_lib `scalar_field_SET`): canonical
complex scalar, T = 2 Re[z z*] - eta (kin + w0), modes on
the shell omega = E_E.

- Mode shell measured: all 162 modes have |p| =
  2.189896 = E_E (min = max to 1e-15 relative) — the
  dispersion is omega = |p|: **massless**.
- Single-mode read through the sector's own lib, in its
  own convention (ETA = diag(1,-1,-1,-1), rho = T_00):
  rho = +9.591288981632003 = 2 E_E^2 |a|^2 at unit
  amplitude — positive.
- (a) kinetic sign canonical (+). (b) c_s^2 = 1 (massless
  canonical scalar). (c) m^2 = 0 — no tachyon.
Scope: the sector at its registered mode shell.

## 3. XI-SCALAR (633 Arm A; 801; live in 846 at xi = 1)

As built (p633_lib `nmc_T`, M_PHI = 0.5): non-minimally
coupled scalar, field equation box phi = -(m_phi^2 + xi R)
phi, SET carrying the +xi phi^2 Ghat term.

At 846's assembled configuration (banked npz; xi = 1.0,
lambda = 1000, |phi| <= 8.9288117581359395e-03 per the 846
memo; R read from the banked total SET Tc on its 6,642
points, R = -8 pi tr T):

- R range: [-0.018404328631040617, -0.002258710795547813].
- (c) m^2_eff = m_phi^2 + xi R = 0.25 + R: minimum over
  the configuration at xi = 1 is **0.2315956713689594 >
  0**; at the xi = 1/6 rung, 0.24693261189482657 > 0.
  No tachyon at either rung, anywhere in the
  configuration.
- (a) The scalar's own kinetic term is canonical (+).
  The gravity-side factor: the xi phi^2 Ghat term moves
  the effective Planck coefficient to (1 - xi phi^2) in
  the sector's registered algebra; xi phi^2 <=
  7.97236794122266e-05 at 846's values (<=
  0.0020036746044687914 under the worst 8 pi placement) —
  positive with a margin of >= 500x under any placement.
  No ghost.
- (b) The scalar perturbation's principal part is the
  canonical wave operator (the non-minimal coupling mixes
  phi with the metric perturbations but does not change
  the scalar's own principal symbol at these values):
  c_s^2 = 1, luminal, no gradient instability.
Scope: 846's realised values, and the xi in {1/6, 1}
rungs as registered.

## 4. MASSIVE PROCA (572; used at m = 0.5 in 609, rung
## m = 1.0 in 633 Arm B)

As built (p572_lib `_slot_tensor`): the standard Proca
SET, T = [F F - (1/4) eta F^2] + m^2 [A A - (1/2) eta A^2]
slots, modes on omega = E_E with p_mag = sqrt(E_E^2 -
m^2), polarisations constrained by p.eps = 0.

- Mode table measured: p_mag real at every ladder mass
  {0, 0.5, 1.0, 1.5, 1.9} (all below E_E = 2.189896):
  {2.189896, 2.1320517092265847, 1.9482413841246675,
  1.5955075966024106, 1.0888730370506934}. Every
  registered mode propagates; none is evanescent.
- The Proca constraint holds on the built polarisations:
  max |p^mu eps_mu| = 3.1086244689504383e-15 (m = 0.5),
  1.7763568394002505e-15 (m = 1.0) — the constraint that
  removes the would-be ghost polarisation is exact in
  the build.
- Independent textbook evaluation of the SAME action
  (L = -1/4 F^2 - 1/2 m^2 A^2; real field
  A = Re[eps exp(i(p.x - E t))], time-averaged over a
  period; stage 3b): rho_avg = 2.3977 (transverse) and
  2.3979 (longitudinal) at m = 0.5; 2.3979 and 2.3977 at
  m = 1.0 — both equal to E_E^2 / 2 = 2.397948 at unit
  amplitude within time-sampling error, for BOTH
  polarisations at BOTH used masses. The longitudinal
  mode — the historically dangerous one — carries the
  same positive energy as the transverse.
- (a) No ghost at any used rung (m^2 > 0: three healthy
  polarisations; the m = 0 rung is Maxwell). (b) The
  dispersion omega^2 = |p|^2 + m^2 has its characteristic
  cone on the light cone: c_s^2 = 1 at the principal
  level, no gradient instability, nothing superluminal.
  (c) m^2 in {0.25, 1.0} at the used rungs (ladder
  {0, 0.25, 1.0, 2.25, 3.61}) — all >= 0, no tachyon.
Scope: the used rungs and the registered ladder.

## 5. DIRAC (550 massless; 554 massive)

As built: the standard Dirac field as a pointwise SET
supplier (spinor-bilinear slot forms; 550's massless
element, 554's massive element on the ladder
{0.5, 1.0, 1.5, 1.9}; the supply line's 564/575/613
records). Algebraic screen, classical-action scope:

- (a) GHOST: the action's kinetic term i psi-bar gamma.d
  psi carries the standard sign; the sector has no
  higher-derivative or wrong-sign bosonic kinetic term,
  so there is no classical ghost. (The classical Dirac
  Hamiltonian's unboundedness is resolved by
  anticommutation in second quantisation — a quantum
  fact, standard for every Dirac supply, and outside
  what a classical screen can falsify; stated so the
  scope is honest.)
- (b) GRADIENT: the Dirac operator's characteristics are
  the light cone; dispersion omega^2 = |k|^2 + m^2.
  c_s^2 = 1, luminal, no gradient instability.
- (c) TACHYON: m^2 in {0} U {0.25, 1.0, 2.25, 3.61} at
  every registered mass — none negative.
Scope: the classical action at the registered masses.

## 6. f(R) (Door A; 837's exhibited scalaron germ)

As built (837 memo SS4): the sector is registered under
the health conditions F > 0 (590's floor: F >= 0.25) and
f'' >= 0; the exhibited germ carries F: 1.0 -> 1.1 across
R in [R_0, R_1] = [-1.9441348386242045e-04,
-1.9137713222053704e-04] with f'' =
32934.261835995065 > 0, and supplies 843/846's
configuration at its binding points.

- (a) GHOST: F in [1.0, 1.1] > 0 — the tensor kinetic
  coefficient (proportional to F) is positive, 4x above
  the registered 0.25 health floor at the germ's low end.
  The scalaron's kinetic coefficient is proportional to
  f'': 32934.261835995065 > 0. No ghost on either mode.
- (b) GRADIENT: in the Einstein frame the scalaron is a
  canonical scalar; its perturbations, and the tensor
  modes', propagate on the light cone: c_s^2 = 1,
  luminal, no gradient instability.
- (c) TACHYON: the scalaron mass at the germ's ends,
  m^2 = (1/3)(F/f'' - R): end 0 (F = 1.0, R = R_0):
  7.492566676042409e-05; end 1 (F = 1.1, R = R_1):
  7.492566676042467e-05 — positive at both ends (the
  germ was constructed so; the screen confirms the
  arithmetic on the banked values). No tachyon.
Scope: THE GERM'S INTERVAL ONLY. The germ is an exhibit
at two instants' binding points; it was never extended
over a full configuration's R range (Door A Stage 2
closed at the registered pose, 839). The screen certifies
the germ as banked; an f(R) construction beyond the germ
interval would need its F and f'' re-read there.

## The host geometry

982's host (the (a, m, S) class of 943's member) is pure
Einstein gravity — not a supply sector. Its perturbation
health is GR's (two healthy tensor polarisations) and it
is noted, not screened.

## Incidents, on the memo's face

- I-989-1: stage 3's first extraction read rho with the
  wrong sign for the supply lineage's convention
  (ETA = diag(1,-1,-1,-1)): the scalar's rho printed as
  -2 E_E^2 and the Proca slot reads mixed signs. Stage 3b
  re-read every affected number in each lib's own
  convention and cross-checked the Proca action by an
  independent textbook evaluation. No conclusion in this
  memo rests on the first extraction.
- I-989-2: the Proca slot form's SINGLE-MODE tensors are
  fitting-basis slots, not physical field states (the
  sector's own eig_rec reads rho ~ 1e-14 with a
  radiation-pattern spectrum for one complex stationary
  mode). They are not quoted anywhere in this memo as
  field reads; the sector's health is read from its mode
  table and the action's SET, as reported. Recorded so
  no later reader mistakes a basis slot for a pathology
  — or for a pass.
- I-989-3: stage 2's first run used the wrong carrier
  accessor on Builder980 (AttributeError, no data
  produced); fixed to `carrier('_sigma')` and re-run.
  No numbers affected.

## Bottom line

Every live supply sector passes the ghost / gradient /
tachyon screen at the values it actually takes in the
standing objects. The screen eliminates nothing. The HD
line's sector is healthy exactly where the standing
member lives (Phi within 2.7% of unity across the whole
member), so the continuum fight (985) and the front fight
(984) are fights about the member, not about a sick
sector underneath it.
