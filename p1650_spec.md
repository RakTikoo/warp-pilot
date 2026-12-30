# SPEC — THREE POINTWISE READS ON A RADIAL-PROFILE
BACKGROUND WITH A TWO-PROFILE VECTOR SECTOR
(version 1.0)

This document defines, in mathematics only, three
deciding reads of a pointwise state posed on a
radial-profile background: two static reads
(SP-1, SP-2) and one chronology read (SP-3). An
implementation of this spec, from this document
and the supplied data file alone, must produce
the reads' outputs as defined in §9. All
arithmetic is to be carried out in 50-digit
decimal floating point.

## 0. Conventions

Coordinates (x^0, x^1, x^2, x^3) = (t, x, y, z) on
four-dimensional spacetime, signature (−, +, +, +).
Spatial indices i, j, k, l range over 1..3. Write
r = |x| = sqrt((x^1)^2 + (x^2)^2 + (x^3)^2) for a
spatial point x, and n_i = x_i / r (the radial unit
vector at x). The fixed spatial unit vector
e = (1, 0, 0) is the motion axis. The parameter
beta >= 0 is a dimensionless parameter of the
metric, not a time dependence — the geometry is
static at each beta.

## 1. Data and the total jets

The data file supplies, for each subject state:

- the radius r (a positive real);
- the background jet at r: for each of four radial
  profiles — the lapse profile a, the mass profile
  m, the shift profile S, the conformal profile
  sigma — its value and first and second radial
  derivatives at r, denoted
  (a0, a1, a2), (m0, m1, m2), (S0, S1, S2),
  (sg0, sg1, sg2);
- the perturbation jet: seventeen numbers
  (da0, da1, da2, dm0, dm1, dm2, ds1, ds2,
   dsg0, dsg1, dsg2, dat0, dat1, dat2,
   da20, da21, da22).

The TOTAL profile jets at r are the componentwise
sums of background and perturbation, with one
exception: the shift profile's VALUE is not
perturbed. Explicitly, the total jets are

  a:   (a0 + da0,  a1 + da1,  a2 + da2)
  m:   (m0 + dm0,  m1 + dm1,  m2 + dm2)
  S:   (S0,        S1 + ds1,  S2 + ds2)
  sg:  (sg0 + dsg0, sg1 + dsg1, sg2 + dsg2)

and the vector sector's two profiles carry the jets

  a_t: (dat0, dat1, dat2),   a_2: (da20, da21, da22)

(values, first, second radial derivatives at r).
From here on, (a0, a1, a2), (m0, m1, m2), (S0, S1,
S2), (sg0, sg1, sg2) denote the TOTAL jets.

The read at radius r depends on the profiles only
through these 2-jets at r. Equivalently: replace
each profile f(s) by its second-order Taylor
polynomial at r, f(r) + f'(r)(s − r) +
(1/2) f''(r)(s − r)^2 with the jet values above;
the metric of §2 built from the polynomials and
its first two derivatives at any point of the
sphere |x| = r are the quantities of the read.

## 2. The metric

Define, from the total jets,

  u  = 2 m0 / r,        B = 1 / (1 − u),
  psi = B − 1,
  w  = − beta · S0        (the shift magnitude).

The pre-conformal metric ghat, as a function of the
spatial point x (through r, n, and the radial
profiles), has components

  ghat_ij  = delta_ij + psi · n_i n_j,
  ghat_0i  = w · delta_i1,
  ghat_00  = − exp(2 a0),

where delta_i1 is the Kronecker delta: the shift
enters the metric only through the single component
ghat_01 = w (the i = 1 component); the remaining
time–space components vanish, and ghat_00 is minus
the squared lapse exp(2 a0) with no shift
contribution. The metric of the read is the
conformal multiple

  g = exp(2 sg0) · ghat

(sg0 the total conformal jet value; the conformal
profile's derivatives enter through §3).

## 3. Derivatives of the metric

All time derivatives vanish. Spatial derivatives at
a point x of the sphere |x| = r are obtained from
the jets by the following rules. For a radial
function f (any of the profiles, or any radial
combination below), with f' and f'' its first and
second radial derivatives at r:

  d_k f = f' · n_k,
  d_l d_k f = f'' · n_l n_k
              + (f' / r) (delta_lk − n_l n_k)
  (the Hessian rule; d_k is the partial derivative
  in x^k).

For the unit vector field n_i(x) = x_i / r:

  D_k[i] := d_k n_i = (delta_ki − n_k n_i) / r,
  d_l D_k[i] = − (D_l[k] n_i + n_k D_l[i]) / r
               − (delta_ki − n_k n_i) n_l / r^2.

Radial derivative values needed below:

  u'  = 2 m1 / r − 2 m0 / r^2,
  u'' = 2 m2 / r − 4 m1 / r^2 + 4 m0 / r^3,
  B'  = B^2 u',   B'' = 2 B^3 (u')^2 + B^2 u'',
  psi' = B',      psi'' = B'',
  q := exp(2 a(r)):  q' = 2 a1 q,
                     q'' = (2 a2 + 4 a1^2) q,
  w'  = − beta · S1,  w'' = − beta · S2.

First derivatives of the spatial block:

  d_k ghat_ij = psi' n_k n_i n_j
    + psi ( D_k[i] n_j + n_i D_k[j] ).

Second derivatives of the spatial block:

  d_l d_k ghat_ij =
      psi'' n_l n_k n_i n_j
    + psi' ( D_l[k] n_i n_j + n_k D_l[i] n_j
             + n_k n_i D_l[j] )
    + psi' ( n_l D_k[i] n_j + n_l n_i D_k[j] )
    + psi [ (d_l D_k[i]) n_j + D_k[i] D_l[j]
            + D_l[i] D_k[j] + n_i (d_l D_k[j]) ].

Derivatives of the remaining blocks are, with
q := exp(2 a(r)) as above (so d_k q = q' · n_k, and
the Hessian rule applies to q):

  d_k ghat_0i = delta_i1 · w' · n_k,
  d_l d_k ghat_0i = delta_i1 · [ w'' · n_l n_k
      + (w' / r) (delta_lk − n_l n_k) ],
  d_k ghat_00 = − q' · n_k,
  d_l d_k ghat_00 = − [ q'' · n_l n_k
      + (q' / r) (delta_lk − n_l n_k) ].

Conformal assembly (H(sg)_{lk} := sg2 n_l n_k +
(sg1 / r)(delta_lk − n_l n_k), the Hessian of the
conformal profile as a function):

  g_mn        = exp(2 sg0) · ghat_mn,
  d_k g_mn    = exp(2 sg0) ( 2 sg1 n_k ghat_mn
                             + d_k ghat_mn ),
  d_l d_k g_mn = exp(2 sg0) [
      ( 2 H(sg)_{lk} + 4 sg1^2 n_l n_k ) ghat_mn
      + 2 sg1 ( n_k d_l ghat_mn + n_l d_k ghat_mn )
      + d_l d_k ghat_mn ].

The triple (g, dg, d2) at a point — the metric, its
first spatial partials, its second spatial partials
(all time partials zero) — is the complete local
geometry the read consumes.

## 4. The stress tensor

### 4.1 The geometric part

From (g, dg, d2) at the point, form the Christoffel
symbols, the Ricci tensor, and the Einstein tensor
by their standard definitions:

  Gam^l_mn = (1/2) g^{lk} ( d_m g_nk + d_n g_mk
                            − d_k g_mn ),
  R_mn = d_l Gam^l_nm − d_n Gam^l_lm
         + Gam^l_lr Gam^r_nm − Gam^l_nr Gam^r_lm,
  R = g^{mn} R_mn,
  G_mn = R_mn − (1/2) R g_mn.

The geometric stress is Tgeom_mn = G_mn / (8 pi).

### 4.2 The vector sector

The sector is a massive vector field of mass
m_A = 0.5 (a fixed constant), with Lagrangian
density −(1/4) F_mn F^mn − (1/2) m_A^2 A_m A^m,
where F_mn = d_m A_n − d_n A_m.

The field is posed through the adapted frame of the
metric at the read point. The adapted frame
(e_0, e_1, e_2, e_3) is constructed from g at the
point by the following equations. Write gam_ij for
the spatial block g_ij of the metric and gam^{ij}
for its inverse, and define the shift vector and
the lapse by

  beta^i  = gam^{ij} g_0j,
  alpha^2 = − g_00 + gam^{ij} g_0i g_0j,
  alpha > 0.

The legs are:

  e_0: the future-directed unit normal to the
  slices t = const,

    e_0 = (1/alpha) ( d_t − beta^i d_i ),

  i.e. its contravariant components are
  (1/alpha, −beta^1/alpha, −beta^2/alpha,
  −beta^3/alpha). It satisfies g(e_0, e_0) = −1.

  e_1: the unit vector in the spatial metric along
  the radial direction n,

    e_1^i = n_i / sqrt( gam_jk n_j n_k ),
    e_1^0 = 0,

  so g(e_1, e_1) = +1 and e_1 is parallel to n.

  e_2: a flat Gram–Schmidt leg. Let a be the motion
  axis e = (1, 0, 0). Form the flat remainder

    atilde = a − (a · n) n.

  If |atilde| < 1e-12 (the frame's degeneracy
  threshold), take instead a = (0, 1, 0) and
  recompute the remainder from that seed; and if
  for that seed |(0, 1, 0) · n| > 0.9, take
  instead a = (0, 0, 1), the remainder again
  recomputed from the taken seed. In every case
  atilde below is the remainder of the seed
  actually taken,

  where · is the flat Euclidean inner product
  (delta_ij) and n is the flat unit radial vector
  (because e_1 is parallel to n, flat
  Gram–Schmidt against e_1 is this operation).
  Then

    e_2 = atilde / |atilde|,    e_2^0 = 0,

  with |·| the flat Euclidean norm: e_2 is
  flat-unit and flat-orthogonal to n.

  e_3: the oriented flat completion,

    e_3^i = eps_ijk e_2^j n_k,    e_3^0 = 0,

  i.e. e_3 = e_2 × n, with eps_ijk the flat
  Levi-Civita symbol (eps_123 = +1) and e_2^j the
  spatial components of e_2. e_3 is flat-unit,
  flat-orthogonal to n and to e_2; with the
  primary seed it is the direction of
  (motion axis) × n, and the triad (n, e_2, e_3)
  is negatively oriented in the flat sense.

A note on the norms of e_2 and e_3: the
Gram–Schmidt steps for e_2 and e_3 use the flat
inner product throughout — orthogonalisation and
normalisation alike. Under the spatial metric the
two legs are in general NOT unit: both are
flat-orthogonal to n, and the spatial block is
exp(2 sg0) (delta_ij + psi n_i n_j), whose action
on any vector flat-orthogonal to n is
multiplication by exp(2 sg0), so

  gam(e_2, e_2) = gam(e_3, e_3) = exp(2 sg0).

The frame is therefore an orthonormal frame of g
only where exp(2 sg0) = 1: e_0 and e_1 are g-unit
by construction; e_2 and e_3 are flat-unit by
construction.

Let theta^a be the dual coframe
(theta^a(e_b) = delta^a_b).

The field at the point is the covector

  A_nu = theta^0_nu · a_t(r) + theta^2_nu · a_2(r),

with (a_t, a_2) the sector profiles of §1 — i.e.
its frame components at the point are exactly
(a_t value, 0, a_2 value, 0). The frame is a point
construction: in all derivatives at the point, the
dual covectors are held fixed at their point
values, and the profiles are differentiated as
radial functions. Hence, with a in {t, 2} labelling
the two profiles and their jets,

  d_mu A_nu = sum_a theta^a_nu · a_a'(r) · (d_mu r),
  d_mu d_la A_nu = sum_a theta^a_nu ·
      [ a_a''(r) n_mu n_la
        + (a_a'(r) / r) (delta_mu,la − n_mu n_la) ]

for spatial mu, la (d_mu r = n_mu for spatial mu,
and 0 for mu = 0; all time derivatives vanish).

The sector stress is

  Tsec_mn = F_m^la F_n,la − (1/4) g_mn F_lk F^lk
    + m_A^2 ( A_m A_n − (1/2) g_mn A_l A^l ),

indices raised with g. The sector equation vector
is

  V^nu = nabla_mu F^{mu nu} + m_A^2 A^nu,
  nabla_mu F^{mu nu} = d_mu F^{mu nu}
    + Gam^mu_mu,la F^{la nu} + Gam^nu_mu,la F^{mu la},

with F and its partials from the derivative rules
above.

### 4.3 The total stress

  T_mn = Tgeom_mn + Tsec_mn.

## 5. The spectrum and the margin at a point

Form the mixed tensor M^mu_nu = g^{mu la} T_la nu.
Its eigenvalues are the spectrum of the stress at
the point. The stress is of TYPE I at the point if
M has a complete set of real eigenvalues whose
eigenvectors split as one timelike and three
spacelike directions (the timelike eigenvector is
then unique up to scale when its eigenvalue is
simple). For a Type-I point, define

  rho = − (the eigenvalue of the timelike
           eigenvector),
  p_1, p_2, p_3 = the other three eigenvalues,

and the four condition margins

  nec = min_i (rho + p_i),
  wec = min( rho, nec ),
  sec = min( nec, rho + p_1 + p_2 + p_3 ),
  dec = min_i ( rho − |p_i| ),

and the point margin = min(nec, wec, sec, dec).
At a non-Type-I point the point margin is not
defined and the point is counted as non-Type-I.

## 6. The sample directions and the static read

The sample directions are the 26 unit vectors
n_k, k = 0..25, defined by

  z_k = 1 − (2k + 1)/26,
  gam = pi (3 − sqrt(5)),
  n_k = ( sqrt(1 − z_k^2) cos(k · gam),
          −sqrt(1 − z_k^2) sin(k · gam),
          z_k ).

For a subject state, evaluate the point margin of
§5 at every point x = r · n_k (t arbitrary; the
geometry is static) with the metric of §2 at:

- the principal leg: beta in {0.1363, 1.0};
- the rest leg: beta = 0.

Define

  margin_C  = the minimum point margin over the
              principal leg (all 52 points),
  margin_0  = the minimum point margin over the
              rest leg (all 26 points),
  count_C   = the number of non-Type-I points on
              the principal leg,
  count_0   = the number of non-Type-I points on
              the rest leg.

The deciding point of a leg is the (beta, k)
attaining its minimum.

## 7. The equation rows and the dressing contents

All rows are evaluated at beta = 0, at the point
x = (r, 0, 0) (so n = (1, 0, 0)), on the geometry
of §2–§3 at that point.

### 7.1 The conformal row

Let F be the total conformal profile, with jet
derivative entries (F_1, F_2) = (sg1, sg2) at r.
Its d'Alembertian on the state's geometry is

  box = g^{mn} [ ddF_mn − Gam^l_mn dF_l ],

where dF_i = F_1 · n_i (spatial; time components
zero) and ddF_ij = F_2 · n_i n_j +
(F_1 / r)(delta_ij − n_i n_j) (spatial; any
component with a time index is zero), and Gam is
the Christoffel symbol of the metric at the point.
The row's scale and ratio are

  sc_sigma = |box| + |F_2| + |F_1| / r,
  E_sigma  = |box| / sc_sigma.

Degenerate convention: if box = 0 and sc_sigma = 0
(the profile's derivative jet vanishes), the ratio
is E_sigma = 0.0 exactly.

### 7.2 The vector rows

For a in {t, 2}, the raw row is V^a, the component
of the equation vector V of §4.2 along the a-th
adapted frame leg (a = t: leg 0; a = 2: leg 2).
The scale and ratio are

  sc_A = |V^a| + sum_{p in {t,2}} ( m_A^2 |a_p|
           + |a_p''| + |a_p'| / r ),
  E_A^a = V^a / sc_A,

with (a_p, a_p', a_p'') the sector profile jets of
§1 and m_A = 0.5. Degenerate convention: if all six
sector jets are exactly zero, the field vanishes
identically and the rows are E_A^t = E_A^2 = 0.0
exactly (no substitute state is evaluated).

### 7.3 The worst row and the dressing contents

The worst static row is

  row_worst = max( |E_sigma|, |E_A^t|, |E_A^2| ).

The dressing contents of a state are

  C_sigma = |dsg0|,
  C_proca = max( |dat0|, |dat1|, |dat2|,
                 |da20|, |da21|, |da22| ),
  C_dress = C_sigma + C_proca,

from the perturbation jet of §1.

## 8. The chronology read (SP-3)

For a subject state of this read, the quantities
below are formed from the §2 metric at the point
x = r · n_k, for each sample direction n_k of §6.
They depend on the state only through the total
jet VALUES (a0, m0, S0, sg0) at r and on n_k.

The time-function component at parameter beta is
g^{tt}, the (0,0) component of the inverse of the
§2 metric at that beta, evaluated at the point.

The two generator vectors at parameter beta are

  xi_+ = d_t + beta · d_{x^1},
  xi_- = d_t − beta · d_{x^1},

(d_{x^1} the coordinate basis vector along the
motion axis e). Their squared norms under the §2
metric at beta are

  ||xi_s||^2 = g_00 + 2 s beta g_01 + beta^2 g_11,
  s = +1 for xi_+, s = −1 for xi_-,

with g_00, g_01, g_11 the components of the §2
metric at the point (note g_01 itself is
proportional to beta through w of §2, so each norm
is a quadratic polynomial in beta with coefficients
fixed by the point).

The first-null parameter of a generator at a point
is the smallest beta > 0 at which its squared norm
vanishes, or +infinity if the norm is negative for
all beta >= 0.

For the PRINCIPAL state of SP-3, report at every
direction k: ||xi_-||^2 and ||xi_+||^2 at
beta = 1.0, and the first-null parameter of xi_-;
and report the state's weakest values: the maximum
of ||xi_-||^2 over k, the maximum of ||xi_+||^2
over k, and the minimum first-null parameter of
xi_- over k, each with its attaining k.

For the COMPANION state of SP-3, report at every
direction k: g^{tt} at beta = 1.0; and report the
state's weakest value: the maximum of g^{tt} over
k, with its attaining k.

## 9. Subjects and required outputs

The data file gives three subjects:

- SP-1: one state (radius, background jet,
  perturbation jet). Apply the static read of
  §6–§7 to it.
- SP-2: one state (radius, background jet,
  perturbation jet). Apply the static read of
  §6–§7 to it.
- SP-3: two states (labelled principal and
  companion), each with radius, background jet,
  perturbation jet. Apply the chronology read of
  §8 to each.

Report, as JSON, with all numbers at full
50-digit precision (report them as strings or as
JSON numbers that round-trip the 50-digit value):

For each of SP-1 and SP-2:

- margin_C and margin_0;
- count_C and count_0;
- for EVERY (beta, k) sample point of both legs:
  its point margin (or the marker NON_TYPE_I),
  rho, the three spatial eigenvalues, the four
  condition margins, and the largest absolute
  imaginary part among the four eigenvalues (the
  spectrum-reality diagnostic);
- E_sigma, E_A^t, E_A^2, row_worst;
- C_sigma, C_proca, C_dress.

For SP-3:

- for the principal state: the per-direction
  table of §8 (||xi_-||^2, ||xi_+||^2 at
  beta = 1.0, first-null parameter of xi_-),
  and the three weakest values with their
  attaining directions;
- for the companion state: the per-direction
  table of g^{tt} at beta = 1.0, and the weakest
  value with its attaining direction.

And for the whole report: a plain-language note
of any place where this spec seemed ambiguous or
any numerical difficulty was met, whether or not
it affected the numbers.
