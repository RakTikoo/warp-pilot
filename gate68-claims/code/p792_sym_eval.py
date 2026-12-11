#!/usr/bin/env python3
"""
p792_sym_eval.py -- evaluation of the
SS5(ii) symbolic formulas (banked by
p792_sym.py stageC) via the factored
Ricci-stage route (A-669-6): per point,
substitute coordinates + profile jets
into the banked Ric / g / ginv
expressions, contract with the
Eulerian tetrad on the resulting
numbers. Two precisions: float64
(lambdify/numpy) and mpmath at dps=50.
Jets: float64 from the builder's
splines; mp from the splines' PPoly
coefficients converted exactly to mpf.
"""
import os
import pickle

import numpy as np
import sympy as sp
from mpmath import mp, mpf

HERE = os.path.dirname(os.path.abspath(__file__))
VARS = ['x', 'y', 'z', 'beta', 'eps', 'rs',
        'A0', 'A1', 'A2', 'S0', 'S1', 'S2',
        'B0', 'B1', 'B2']
_syms = sp.symbols(' '.join(VARS))


def _load():
    with open(os.path.join(HERE, 'p792_r2_formulas.pkl'),
              'rb') as f:
        return pickle.load(f)


class FormulaEval:
    def __init__(self):
        F = _load()
        assert F['vars'] == VARS
        self.F = F
        ric = [F['Ric'][(i, j)] for i in range(4)
               for j in range(4)]
        gv = [F['g'][(i, j)] for i in range(4)
              for j in range(4)]
        giv = [F['ginv'][(i, j)] for i in range(4)
               for j in range(4)]
        self.f_ric = sp.lambdify(_syms, ric, 'numpy')
        self.f_g = sp.lambdify(_syms, gv, 'numpy')
        self.f_ginv = sp.lambdify(_syms, giv, 'numpy')
        self.f_a2 = sp.lambdify(_syms, F['alpha2'],
                                'numpy')
        self.f_bup = sp.lambdify(_syms, F['bup'],
                                 'numpy')
        self.m_ric = sp.lambdify(_syms, ric, 'mpmath')
        self.m_g = sp.lambdify(_syms, gv, 'mpmath')
        self.m_ginv = sp.lambdify(_syms, giv, 'mpmath')
        self.m_a2 = sp.lambdify(_syms, F['alpha2'],
                                'mpmath')
        self.m_bup = sp.lambdify(_syms, F['bup'],
                                 'mpmath')

    # ---------- jets ----------
    @staticmethod
    def jets_f64(builder, r):
        a, m, s = builder._a, builder._m, builder._S
        A0, A1, A2 = (float(a(r)), float(a.derivative(1)(r)),
                      float(a.derivative(2)(r)))
        S0, S1, S2 = (float(s(r)), float(s.derivative(1)(r)),
                      float(s.derivative(2)(r)))
        M0, M1, M2 = (float(m(r)), float(m.derivative(1)(r)),
                      float(m.derivative(2)(r)))
        B0, B1, B2 = _b_jets(float(r), M0, M1, M2)
        return [A0, A1, A2, S0, S1, S2, B0, B1, B2]

    @staticmethod
    def jets_mp(builder, r):
        """mp jets from the PPoly
        coefficients, converted exactly.
        Returns (jets, control) with the
        per-profile mp-vs-f64 deviation."""
        jets = []
        ctrl = {}
        for name, spl in (('A', builder._a),
                          ('S', builder._S),
                          ('M', builder._m)):
            vals, dev = _ppoly_jets_mp(spl, r)
            ctrl[name] = dev
            if name != 'M':
                jets.extend(vals)
            else:
                mjets = vals
        B = _b_jets_mp(mpf(r), *mjets)
        jets.extend(B)
        return jets, ctrl

    # ---------- That ----------
    def that_f64(self, pt, beta, eps, jets):
        x, y, z = (float(v) for v in pt)
        r = float(np.sqrt(x * x + y * y + z * z))
        args = [x, y, z, float(beta), float(eps), r, *jets]
        Ric = np.array(self.f_ric(*args), dtype=np.float64
                       ).reshape(4, 4)
        g = np.array(self.f_g(*args), dtype=np.float64
                     ).reshape(4, 4)
        ginv = np.array(self.f_ginv(*args),
                        dtype=np.float64).reshape(4, 4)
        R = float(np.sum(ginv * Ric))
        Tmn = (Ric - 0.5 * R * g) / (8.0 * np.pi)
        E = _legs_f64(x, y, z, r, jets, beta, eps,
                      float(self.f_a2(*args)),
                      np.array(self.f_bup(*args),
                               dtype=np.float64))
        return E.T @ Tmn @ E

    def that_mp(self, pt, beta, eps, jets):
        x, y, z = (mpf(float(v)) for v in pt)
        r = mp.sqrt(x * x + y * y + z * z)
        args = [x, y, z, mpf(float(beta)), mpf(float(eps)),
                r, *jets]
        Ricf = np.array(self.m_ric(*args),
                        dtype=object).ravel()
        gvf = np.array(self.m_g(*args),
                       dtype=object).ravel()
        givf = np.array(self.m_ginv(*args),
                        dtype=object).ravel()
        Ric = [[mpf(Ricf[i * 4 + j]) for j in range(4)]
               for i in range(4)]
        gm = [[mpf(gvf[i * 4 + j]) for j in range(4)]
              for i in range(4)]
        gim = [[mpf(givf[i * 4 + j]) for j in range(4)]
               for i in range(4)]
        R = sum(gim[i][j] * Ric[j][i]
                for i in range(4) for j in range(4))
        Tmn = [[(Ric[i][j] - R * gm[i][j] / 2)
                / (8 * mp.pi) for j in range(4)]
               for i in range(4)]
        a2 = mpf(self.m_a2(*args))
        bup = [mpf(v) for v in np.array(
            self.m_bup(*args), dtype=object).ravel()]
        E = _legs_mp(x, y, z, r, jets, a2, bup)
        That = [[sum(E[k][a] * Tmn[k][l] * E[l][b]
                     for k in range(4) for l in range(4))
                 for b in range(4)] for a in range(4)]
        return That


def _b_jets(r, M0, M1, M2):
    q = 1.0 - 2.0 * M0 / r
    qp = -2.0 * M1 / r + 2.0 * M0 / r**2
    qpp = -2.0 * M2 / r + 4.0 * M1 / r**2 \
        - 4.0 * M0 / r**3
    B0 = 1.0 / q
    B1 = -qp / q**2
    B2 = -qpp / q**2 + 2.0 * qp**2 / q**3
    return [B0, B1, B2]


def _b_jets_mp(r, M0, M1, M2):
    q = 1 - 2 * M0 / r
    qp = -2 * M1 / r + 2 * M0 / r**2
    qpp = -2 * M2 / r + 4 * M1 / r**2 - 4 * M0 / r**3
    return [1 / q, -qp / q**2,
            -qpp / q**2 + 2 * qp**2 / q**3]


def _ppoly_jets_mp(spl, r):
    """Value + first two derivatives at r
    from a CubicSpline's coefficients in
    exact mpf arithmetic; deviation of
    the value against float64 scipy."""
    knots = spl.x
    c = spl.c
    i = int(np.searchsorted(knots, r, side='right') - 1)
    i = min(max(i, 0), len(knots) - 2)
    dx = mpf(float(r)) - mpf(float(knots[i]))
    c0, c1, c2, c3 = (mpf(float(c[k, i])) for k in range(4))
    v = ((c0 * dx + c1) * dx + c2) * dx + c3
    d1 = (3 * c0 * dx + 2 * c1) * dx + c2
    d2 = 6 * c0 * dx + 2 * c1
    fv = float(spl(r))
    dev = abs(float(v) - fv) / max(abs(fv), 1e-300)
    return [v, d1, d2], dev


def _legs_f64(x, y, z, r, jets, beta, eps, a2, bup):
    A0, A1, A2, S0, S1, S2, B0, B1, B2 = jets
    al = np.sqrt(a2)
    h2 = np.sqrt(x * x + y * y)
    E = np.zeros((4, 4))
    E[:, 0] = [1.0 / al, -bup[0] / al, -bup[1] / al,
               -bup[2] / al]
    E[:, 1] = [0.0, x / (r * np.sqrt(B0)),
               y / (r * np.sqrt(B0)), z / (r * np.sqrt(B0))]
    E[:, 2] = [0.0, -y / h2, x / h2, 0.0]
    E[:, 3] = [0.0, z * x / (r * h2), z * y / (r * h2),
               -h2 / r]
    return E


def _legs_mp(x, y, z, r, jets, a2, bup):
    B0 = jets[6]
    al = mp.sqrt(a2)
    h2 = mp.sqrt(x * x + y * y)
    E = [[mpf(0)] * 4 for _ in range(4)]
    E[0][0] = 1 / al
    E[1][0] = -bup[0] / al
    E[2][0] = -bup[1] / al
    E[3][0] = -bup[2] / al
    sqB = mp.sqrt(B0)
    E[1][1] = x / (r * sqB)
    E[2][1] = y / (r * sqB)
    E[3][1] = z / (r * sqB)
    E[1][2] = -y / h2
    E[2][2] = x / h2
    E[1][3] = z * x / (r * h2)
    E[2][3] = z * y / (r * h2)
    E[3][3] = -h2 / r
    return E
