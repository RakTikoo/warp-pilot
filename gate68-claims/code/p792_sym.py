#!/usr/bin/env python3
"""
p792_sym.py -- Phase 792 SS5(ii): the
symbolic derivation for the ROTATING
ansatz, written independently for this
phase. Stages banked separately:
  stageA: metric, closed-form inverse,
          verifications (Delta identity,
          g.ginv = I, alpha^2 eps-free,
          tetrad orthonormality).
  stageB: Christoffel symbols.
  stageC: Ricci tensor; jet replacement;
          bank g / ginv / Ric / gamma_inv
          in jet form for the factored
          (A-669-6) evaluation route.
Usage: p792_sym.py stageA|stageB|stageC
"""
import os
import pickle
import sys
import time

import sympy as sp
from sympy.core.function import AppliedUndef

HERE = os.path.dirname(os.path.abspath(__file__))
PKL = os.path.join(HERE, 'p792_sym_stages.pkl')

x, y, z, rs, beta, eps = sp.symbols('x y z rs beta eps')
A = sp.Function('A')
S = sp.Function('S')
B = sp.Function('B')
COORDS = (x, y, z)


def Dop(expr, coord):
    """d/dcoord with rs an independent
    symbol (chain rule through rs)."""
    return sp.diff(expr, rs) * (coord / rs) + sp.diff(expr, coord)


def build_metric():
    """The closed rotating metric in the
    registered simplified-Delta form."""
    Es = sp.exp(2 * A(rs))
    Sv = S(rs)
    Bv = B(rs)
    Delta = -2 * beta * eps * Sv**2 * y \
        + eps**2 * Sv**2 * (x**2 + y**2)
    ux = -beta * Sv + eps * Sv * y
    uy = -eps * Sv * x
    g = sp.zeros(4, 4)
    g[0, 0] = -Es + Delta
    g[0, 1] = g[1, 0] = ux
    g[0, 2] = g[2, 0] = uy
    for i in range(3):
        for j in range(3):
            g[i + 1, j + 1] = (1 if i == j else 0) \
                + (Bv - 1) * COORDS[i] * COORDS[j] / rs**2
    return g


def build_inverse(g):
    """Closed ADM-form inverse."""
    Bv = B(rs)
    Sv = S(rs)
    Es = sp.exp(2 * A(rs))
    coef = (Bv - 1) / Bv
    gammainv = sp.zeros(3, 3)
    for i in range(3):
        for j in range(3):
            gammainv[i, j] = (1 if i == j else 0) \
                - coef * COORDS[i] * COORDS[j] / rs**2
    u = sp.Matrix([g[0, 1], g[0, 2], g[0, 3]])
    u0 = sp.Matrix([-beta * Sv, 0, 0])
    ndu0 = (x * u0[0]) / rs
    alpha2 = Es + (u0.dot(u0) - coef * ndu0**2)
    bup = gammainv * u
    ginv = sp.zeros(4, 4)
    ginv[0, 0] = -1 / alpha2
    for i in range(3):
        ginv[0, i + 1] = ginv[i + 1, 0] = bup[i] / alpha2
        for j in range(3):
            ginv[i + 1, j + 1] = gammainv[i, j] \
                - bup[i] * bup[j] / alpha2
    return ginv, gammainv, alpha2, bup


def legs(alpha2, bup):
    """Eulerian tetrad (contravariant)."""
    al = sp.sqrt(alpha2)
    Bv = B(rs)
    h2 = sp.sqrt(x**2 + y**2)
    e = {}
    e[0] = sp.Matrix([1 / al, -bup[0] / al,
                      -bup[1] / al, -bup[2] / al])
    e[1] = sp.Matrix([0, x / (rs * sp.sqrt(Bv)),
                      y / (rs * sp.sqrt(Bv)),
                      z / (rs * sp.sqrt(Bv))])
    e[2] = sp.Matrix([0, -y / h2, x / h2, 0])
    e[3] = sp.Matrix([0, z * x / (rs * h2),
                      z * y / (rs * h2), -h2 / rs])
    return e


def save(obj):
    tmp = PKL + '.tmp'
    with open(tmp, 'wb') as f:
        pickle.dump(obj, f)
    os.replace(tmp, PKL)


def load_stages():
    if os.path.exists(PKL):
        with open(PKL, 'rb') as f:
            return pickle.load(f)
    return {}


def stageA():
    t0 = time.time()
    st = load_stages()
    g = build_metric()
    ginv, gammainv, alpha2, bup = build_inverse(g)
    rec = {}
    # (1) Delta identity: generic factory
    # form minus simplified form.
    Sv, Bv = S(rs), B(rs)
    coef = (Bv - 1) / Bv
    ux = -beta * Sv + eps * Sv * y
    uy = -eps * Sv * x
    ux0 = -beta * Sv
    ndu = (x * ux + y * uy) / rs
    ndu0 = (x * ux0) / rs
    delta_generic = (ux**2 + uy**2 - coef * ndu**2) \
        - (ux0**2 - coef * ndu0**2)
    delta_simpl = -2 * beta * eps * Sv**2 * y \
        + eps**2 * Sv**2 * (x**2 + y**2)
    d = sp.simplify(sp.together(delta_generic - delta_simpl))
    rec['delta_identity_zero'] = bool(d == 0)
    print(f'[symA] delta identity zero: {d == 0} '
          f'({time.time() - t0:.1f}s)', flush=True)
    # (2) alpha^2 from the metric equals
    # the eps-free closed form.
    u = sp.Matrix([ux, uy, 0])
    a2_from_metric = -g[0, 0] + u.dot(gammainv * u)
    d2 = sp.simplify(sp.together(a2_from_metric - alpha2))
    rec['alpha2_identity_zero'] = bool(d2 == 0)
    rec['alpha2_eps_free'] = bool(
        sp.diff(alpha2, eps) == 0)
    print(f'[symA] alpha2 identity zero: {d2 == 0}; '
          f'eps-free: {rec["alpha2_eps_free"]} '
          f'({time.time() - t0:.1f}s)', flush=True)
    # (3) g . ginv = I with rs substituted.
    rsub = {rs: sp.sqrt(x**2 + y**2 + z**2)}
    prod = (g * ginv)
    ok = True
    for i in range(4):
        for j in range(4):
            e = sp.simplify(prod[i, j].subs(rsub))
            want = 1 if i == j else 0
            if sp.simplify(e - want) != 0:
                ok = False
                print(f'[symA] ginv check fails at '
                      f'({i},{j}): {e}', flush=True)
    rec['ginv_verified'] = bool(ok)
    print(f'[symA] g.ginv = I: {ok} '
          f'({time.time() - t0:.1f}s)', flush=True)
    # (4) tetrad orthonormality (numeric at
    # rational points + symbolic spatial
    # block where it is rational).
    e = legs(alpha2, bup)
    import random
    random.seed(792)
    Af = sp.Function('A')
    okn = True
    for _ in range(12):
        px, py, pz = (random.uniform(2, 28),
                      random.uniform(-20, 20),
                      random.uniform(-20, 20))
        if px**2 + py**2 < 1.0:
            continue
        pr = float(sp.sqrt(px**2 + py**2 + pz**2))
        subs = {x: px, y: py, z: pz, rs: pr,
                beta: 0.1363, eps: 2e-3,
                A(pr): 0.31, S(pr): 0.7, B(pr): 1.4}
        # functions at the numeric radius:
        gv = g.subs({A(rs): sp.Float(0.31),
                     S(rs): sp.Float(0.7),
                     B(rs): sp.Float(1.4)})
        gv = gv.subs({x: px, y: py, z: pz, rs: pr,
                      beta: 0.1363, eps: 2e-3})
        for a in range(4):
            for b in range(4):
                ea = e[a].subs({A(rs): sp.Float(0.31),
                                S(rs): sp.Float(0.7),
                                B(rs): sp.Float(1.4)})
                eb = e[b].subs({A(rs): sp.Float(0.31),
                                S(rs): sp.Float(0.7),
                                B(rs): sp.Float(1.4)})
                ea = ea.subs({x: px, y: py, z: pz, rs: pr,
                              beta: 0.1363, eps: 2e-3})
                eb = eb.subs({x: px, y: py, z: pz, rs: pr,
                              beta: 0.1363, eps: 2e-3})
                val = (sp.Matrix(ea).T * gv
                       * sp.Matrix(eb))[0]
                want = (-1 if a == b == 0 else
                        (1 if a == b else 0))
                if abs(float(val) - want) > 1e-9:
                    okn = False
                    print(f'[symA] tetrad numeric fail '
                          f'({a},{b}): {float(val)}',
                          flush=True)
    rec['tetrad_orthonormal_numeric'] = bool(okn)
    print(f'[symA] tetrad orthonormal (numeric): {okn} '
          f'({time.time() - t0:.1f}s)', flush=True)
    st['g'] = g
    st['ginv'] = ginv
    st['gammainv'] = gammainv
    st['alpha2'] = alpha2
    st['bup'] = bup
    st['stageA'] = rec
    st['stageA_wall_s'] = time.time() - t0
    save(st)
    print(f'[symA] banked ({time.time() - t0:.1f}s)',
          flush=True)


def stageB():
    t0 = time.time()
    st = load_stages()
    assert 'g' in st, 'stageA first'
    g, ginv = st['g'], st['ginv']
    # dg[mu][nu][lam] = d_lam g_mu,nu (lam=0 -> 0)
    dg = {}
    for mu in range(4):
        for nu in range(4):
            row = [sp.Integer(0)]
            for lam in range(1, 4):
                row.append(Dop(g[mu, nu], COORDS[lam - 1]))
            dg[(mu, nu)] = row
    Gam = {}
    for lam in range(4):
        for mu in range(4):
            for nu in range(mu, 4):
                expr = 0
                for sg in range(4):
                    expr += ginv[lam, sg] * (
                        dg[(nu, sg)][mu] + dg[(mu, sg)][nu]
                        - dg[(mu, nu)][sg])
                Gam[(lam, mu, nu)] = expr / 2
                Gam[(lam, nu, mu)] = expr / 2
    st['Gam'] = Gam
    st['stageB_wall_s'] = time.time() - t0
    save(st)
    print(f'[symB] Christoffel banked: {len(Gam)} '
          f'components ({time.time() - t0:.1f}s)',
          flush=True)


def stageC():
    t0 = time.time()
    st = load_stages()
    assert 'Gam' in st, 'stageB first'
    g, ginv, Gam = st['g'], st['ginv'], st['Gam']

    def dGam(lam, mu, nu, sg):
        if sg == 0:
            return sp.Integer(0)
        return Dop(Gam[(lam, mu, nu)], COORDS[sg - 1])

    Ric = {}
    for mu in range(4):
        for nu in range(mu, 4):
            expr = 0
            for lam in range(4):
                expr += dGam(lam, nu, mu, lam)
                expr -= dGam(lam, lam, mu, nu)
                for sg in range(4):
                    expr += Gam[(lam, lam, sg)] \
                        * Gam[(sg, nu, mu)]
                    expr -= Gam[(lam, nu, sg)] \
                        * Gam[(sg, lam, mu)]
            Ric[(mu, nu)] = expr
            Ric[(nu, mu)] = expr
            print(f'[symC] Ric[{mu},{nu}] done '
                  f'({time.time() - t0:.1f}s)', flush=True)
    # jet replacement (probe first)
    A0, A1, A2, S0, S1, S2, B0, B1, B2 = sp.symbols(
        'A0 A1 A2 S0 S1 S2 B0 B1 B2')
    repl = {sp.Derivative(A(rs), (rs, 2)): A2,
            sp.Derivative(A(rs), rs): A1, A(rs): A0,
            sp.Derivative(S(rs), (rs, 2)): S2,
            sp.Derivative(S(rs), rs): S1, S(rs): S0,
            sp.Derivative(B(rs), (rs, 2)): B2,
            sp.Derivative(B(rs), rs): B1, B(rs): B0}
    probe = (sp.Derivative(A(rs), (rs, 2))
             + sp.Derivative(S(rs), rs) + B(rs))
    pr = probe.xreplace(repl)
    assert not pr.atoms(sp.Derivative) \
        and not pr.atoms(AppliedUndef), pr
    print('[symC] jet-replacement probe OK', flush=True)

    def jets(e):
        return e.xreplace(repl)

    out = {'vars': ['x', 'y', 'z', 'beta', 'eps', 'rs',
                    'A0', 'A1', 'A2', 'S0', 'S1', 'S2',
                    'B0', 'B1', 'B2'],
           'g': {}, 'ginv': {}, 'gammainv': {},
           'Ric': {}, 'alpha2': None}
    for i in range(4):
        for j in range(4):
            out['g'][(i, j)] = jets(g[i, j])
            out['ginv'][(i, j)] = jets(ginv[i, j])
            out['Ric'][(i, j)] = jets(Ric[(i, j)])
    for i in range(3):
        for j in range(3):
            out['gammainv'][(i, j)] = jets(
                st['gammainv'][i, j])
    out['alpha2'] = jets(st['alpha2'])
    out['bup'] = [jets(v) for v in st['bup']]
    for k, v in out['Ric'].items():
        assert not v.atoms(sp.Derivative), k
        assert not v.atoms(AppliedUndef), k
    pkl = os.path.join(HERE, 'p792_r2_formulas.pkl')
    with open(pkl + '.tmp', 'wb') as f:
        pickle.dump(out, f)
    os.replace(pkl + '.tmp', pkl)
    st['stageC_wall_s'] = time.time() - t0
    save(st)
    print(f'[symC] formulas banked to {pkl} '
          f'({time.time() - t0:.1f}s)', flush=True)


if __name__ == '__main__':
    {'stageA': stageA, 'stageB': stageB,
     'stageC': stageC}[sys.argv[1]]()
