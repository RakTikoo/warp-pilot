"""p669_formula.py -- shared loader
for the SS5(ii) symbolic That
formulas (results/p669_r2_formulas
.pkl): float64 (numpy) and mpmath
evaluators + the profile feeder
(spline values/derivatives at a
radius, float64 and mp forms)."""
import pickle
import sys

import numpy as np
import sympy as sp

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase664/work')

VARS = ['x', 'y', 'z', 'beta', 'r', 'A0', 'A1', 'A2',
        'S0', 'S1', 'S2', 'B0', 'B1', 'B2']
KEYS = [(0, 0), (0, 1), (0, 2), (0, 3),
        (1, 1), (1, 2), (1, 3),
        (2, 2), (2, 3), (3, 3)]


def load_formulas():
    with open(f'{WP}/phase669/results/'
              'p669_r2_formulas.pkl', 'rb') as f:
        d = pickle.load(f)
    syms = sp.symbols(' '.join(VARS))
    exprs = {}
    for k, v in d['That'].items():
        a_, b_ = (int(t) for t in k.strip('()').split(','))
        exprs[(a_, b_)] = v
    return syms, exprs


def lambdify_np(syms, exprs):
    return {k: sp.lambdify(syms, v, 'numpy')
            for k, v in exprs.items()}


def lambdify_mp(syms, exprs):
    return {k: sp.lambdify(syms, v, 'mpmath')
            for k, v in exprs.items()}


def profiles_f64(builder, r):
    """(A0,A1,A2,S0,S1,S2,B0,B1,B2) at
    radius r from the builder's splines
    (float64). B from m via q=1-2m/r."""
    a_s, m_s, S_s = builder._a, builder._m, builder._S
    A0 = float(a_s(r)); A1 = float(a_s.derivative()(r))
    A2 = float(a_s.derivative(2)(r))
    S0 = float(S_s(r)); S1 = float(S_s.derivative()(r))
    S2 = float(S_s.derivative(2)(r))
    mv = float(m_s(r)); m1 = float(m_s.derivative()(r))
    m2 = float(m_s.derivative(2)(r))
    q = 1.0 - 2.0 * mv / r
    q1 = -2.0 * m1 / r + 2.0 * mv / r**2
    q2 = -2.0 * m2 / r + 4.0 * m1 / r**2 \
        - 4.0 * mv / r**3
    B0 = 1.0 / q
    B1 = -q1 / q**2
    B2 = 2.0 * q1**2 / q**3 - q2 / q**2
    return (A0, A1, A2, S0, S1, S2, B0, B1, B2)


def that_f64(funcs, pt, beta, prof):
    args = [float(pt[0]), float(pt[1]), float(pt[2]),
            float(beta),
            float(np.linalg.norm(pt))] \
        + [float(v) for v in prof]
    That = np.zeros((4, 4))
    for (a_, b_), f in funcs.items():
        v = float(f(*args))
        That[a_, b_] = v
        That[b_, a_] = v
    return That


def _spline_mp(spline, r):
    """Evaluate a scipy CubicSpline and
    its 1st/2nd derivatives in mpmath
    from its stored coefficients.
    Returns (v, d1, d2) as mpmath
    values + the float64 Horner values
    for the extraction control."""
    import mpmath as mp
    xs = spline.x
    cs = spline.c  # (4, n-1): c0 d^3 + ...
    k = int(np.searchsorted(xs, r, side='right')) - 1
    k = min(max(k, 0), len(xs) - 2)
    c0, c1, c2, c3 = (mp.mpf(float(cs[i, k]))
                      for i in range(4))
    d = mp.mpf(float(r)) - mp.mpf(float(xs[k]))
    v = ((c0 * d + c1) * d + c2) * d + c3
    d1 = (3 * c0 * d + 2 * c1) * d + c2
    d2 = 6 * c0 * d + 2 * c1
    df = float(r) - float(xs[k])
    cf = [float(cs[i, k]) for i in range(4)]
    vf = ((cf[0] * df + cf[1]) * df + cf[2]) * df + cf[3]
    d1f = (3 * cf[0] * df + 2 * cf[1]) * df + cf[2]
    d2f = 6 * cf[0] * df + 2 * cf[1]
    return (v, d1, d2), (vf, d1f, d2f)


def profiles_mp(builder, r):
    """mpmath form of profiles_f64 +
    the extraction control deviations."""
    import mpmath as mp
    (A, Af) = _spline_mp(builder._a, r)
    (S, Sf) = _spline_mp(builder._S, r)
    (M, Mf) = _spline_mp(builder._m, r)
    devs = []
    for mp_trip, f_trip in ((A, Af), (S, Sf), (M, Mf)):
        for mv_, fv_ in zip(mp_trip, f_trip):
            devs.append(abs(float(mv_) - fv_))
    rm = mp.mpf(float(r))
    mv, m1, m2 = M
    q = 1 - 2 * mv / rm
    q1 = -2 * m1 / rm + 2 * mv / rm**2
    q2 = -2 * m2 / rm + 4 * m1 / rm**2 \
        - 4 * mv / rm**3
    B0 = 1 / q
    B1 = -q1 / q**2
    B2 = 2 * q1**2 / q**3 - q2 / q**2
    prof = (A[0], A[1], A[2], S[0], S[1], S[2],
            B0, B1, B2)
    return prof, max(devs)


def that_mp(funcs, pt, beta, prof):
    import mpmath as mp
    args = [mp.mpf(float(pt[0])), mp.mpf(float(pt[1])),
            mp.mpf(float(pt[2])), mp.mpf(float(beta)),
            mp.mpf(float(np.linalg.norm(pt)))] \
        + list(prof)
    That = [[mp.mpf(0)] * 4 for _ in range(4)]
    for (a_, b_), f in funcs.items():
        v = f(*args)
        That[a_][b_] = v
        That[b_][a_] = v
    return That
