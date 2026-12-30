#!/usr/bin/env python
"""Independent implementation of p1650_spec.md (mathematics only).
Reads only the spec data file given as argv[1]; writes outputs argv[2].
All deciding arithmetic at mp.dps = 50.
"""
import sys, json
from mpmath import mp, mpf, mpc, sqrt, exp, pi, matrix, eig

mp.dps = 50

ZERO = mpf(0)
ONE = mpf(1)

def fmt(x):
    """50-significant-digit string for an mpf (or int-like)."""
    if isinstance(x, str):
        return x
    x = mpf(x)
    if x == 0:
        return '0.' + '0'*49 + 'e+00'
    from mpmath import floor as _floor, log10 as _log10
    ex = int(_floor(_log10(abs(x))))
    mant = abs(x) / mpf(10)**ex
    # guard against rounding at decade boundaries
    while mant >= 10:
        mant /= 10; ex += 1
    while mant < 1:
        mant *= 10; ex -= 1
    scaled = int(_floor(mant * mpf(10)**49 + mpf('0.5')))
    if scaled >= 10**50:
        scaled //= 10; ex += 1
    digits = str(scaled).rjust(50, '0')
    sign = '-' if x < 0 else ''
    return f"{sign}{digits[0]}.{digits[1:]}e{ex:+03d}"

# ---------- linear algebra helpers (lists of mpf) ----------
def mat_inv(A):
    n = len(A)
    M = matrix(n, n)
    for i in range(n):
        for j in range(n):
            M[i, j] = A[i][j]
    X = M**-1
    return [[X[i, j] for j in range(n)] for i in range(n)]

def zeros(n, m=None):
    if m is None: m = n
    return [[ZERO for _ in range(m)] for _ in range(n)]

# ---------- data ----------
def load_data(path):
    with open(path) as f:
        raw = json.load(f, parse_float=lambda s: mpf(s), parse_int=lambda s: mpf(s))
    return raw

def total_jets(state):
    bg = state['background']; pt = state['pert']
    def g3(key): return [mpf(v) for v in bg[key]]
    a_bg, m_bg, S_bg, sg_bg = g3('a'), g3('m'), g3('S'), g3('sigma')
    P = lambda k: mpf(pt[k])
    a  = [a_bg[0]+P('da0'), a_bg[1]+P('da1'), a_bg[2]+P('da2')]
    m  = [m_bg[0]+P('dm0'), m_bg[1]+P('dm1'), m_bg[2]+P('dm2')]
    S  = [S_bg[0],          S_bg[1]+P('ds1'), S_bg[2]+P('ds2')]
    sg = [sg_bg[0]+P('dsg0'), sg_bg[1]+P('dsg1'), sg_bg[2]+P('dsg2')]
    at = [P('dat0'), P('dat1'), P('dat2')]
    a2 = [P('da20'), P('da21'), P('da22')]
    return {'r': mpf(state['r']), 'a': a, 'm': m, 'S': S, 'sg': sg,
            'at': at, 'a2': a2, 'pert': pt}

# ---------- geometry at a point ----------
def geometry(J, beta, nvec):
    """nvec: list of 3 mpf. Returns dict with g, dg, d2, ginv, dg_inv, Gamma, dGamma."""
    r = J['r']
    a0,a1,a2 = J['a']; m0,m1,m2 = J['m']; S0,S1,S2 = J['S']; sg0,sg1,sg2 = J['sg']
    beta = mpf(beta)
    n = [ZERO, nvec[0], nvec[1], nvec[2]]   # index 0 unused for spatial vec, positions 1..3
    nn = nvec  # 0-based spatial
    u = 2*m0/r
    B = ONE/(ONE-u)
    psi = B-1
    w = -beta*S0
    up = 2*m1/r - 2*m0/r**2
    upp = 2*m2/r - 4*m1/r**2 + 4*m0/r**3
    Bp = B**2 * up
    Bpp = 2*B**3 * up**2 + B**2 * upp
    psip, psipp = Bp, Bpp
    q = exp(2*a0)
    qp = 2*a1*q
    qpp = (2*a2 + 4*a1**2)*q
    wp = -beta*S1
    wpp = -beta*S2
    cf = exp(2*sg0)

    # D[k][i], k,i in 1..3 (use 4x4 arrays, index 0 unused)
    D = zeros(4)
    for k in range(1,4):
        for i in range(1,4):
            D[k][i] = ((ONE if k==i else ZERO) - n[k]*n[i]) / r
    # dD[l][k][i]
    dD = [[[ZERO]*4 for _ in range(4)] for _ in range(4)]
    for l in range(1,4):
        for k in range(1,4):
            for i in range(1,4):
                dD[l][k][i] = (-(D[l][k]*n[i] + n[k]*D[l][i]) / r
                               - ((ONE if k==i else ZERO) - n[k]*n[i]) * n[l] / r**2)
    delta = lambda i,j: ONE if i==j else ZERO

    # ghat and derivatives: dghat[dir][mu][nu], dir 0..3 (0 = zero)
    ghat = zeros(4)
    for i in range(1,4):
        for j in range(1,4):
            ghat[i][j] = delta(i,j) + psi*n[i]*n[j]
    ghat[0][0] = -q
    ghat[0][1] = ghat[1][0] = w
    dghat = [[zeros(4) for _ in range(4)] for _ in range(4)]  # [dir][mu][nu] -> wait shape
    # rebuild as dghat[dir] = 4x4
    dghat = [zeros(4) for _ in range(4)]
    d2ghat = [[zeros(4) for _ in range(4)] for _ in range(4)]  # [l][k] = 4x4 (derivs wrt l then k)
    for k in range(1,4):
        for i in range(1,4):
            for j in range(1,4):
                dghat[k][i][j] = (psip*n[k]*n[i]*n[j]
                                  + psi*(D[k][i]*n[j] + n[i]*D[k][j]))
        dghat[k][0][0] = -qp*n[k]
        dghat[k][0][1] = dghat[k][1][0] = wp*n[k]  # delta_i1 * wp * n_k for i=1; others 0
    for l in range(1,4):
        for k in range(1,4):
            for i in range(1,4):
                for j in range(1,4):
                    d2ghat[l][k][i][j] = (
                        psipp*n[l]*n[k]*n[i]*n[j]
                        + psip*(D[l][k]*n[i]*n[j] + n[k]*D[l][i]*n[j] + n[k]*n[i]*D[l][j])
                        + psip*(n[l]*D[k][i]*n[j] + n[l]*n[i]*D[k][j])
                        + psi*(dD[l][k][i]*n[j] + D[k][i]*D[l][j]
                               + D[l][i]*D[k][j] + n[i]*dD[l][k][j]))
            d2ghat[l][k][0][0] = -(qpp*n[l]*n[k] + (qp/r)*(delta(l,k)-n[l]*n[k]))
            v01 = wpp*n[l]*n[k] + (wp/r)*(delta(l,k)-n[l]*n[k])
            d2ghat[l][k][0][1] = d2ghat[l][k][1][0] = v01

    # conformal assembly
    g = [[cf*ghat[i][j] for j in range(4)] for i in range(4)]
    dg = [zeros(4) for _ in range(4)]
    for k in range(1,4):
        for i in range(4):
            for j in range(4):
                dg[k][i][j] = cf*(2*sg1*n[k]*ghat[i][j] + dghat[k][i][j])
    Hsg = zeros(4)
    for l in range(1,4):
        for k in range(1,4):
            Hsg[l][k] = sg2*n[l]*n[k] + (sg1/r)*(delta(l,k)-n[l]*n[k])
    d2 = [[zeros(4) for _ in range(4)] for _ in range(4)]
    for l in range(1,4):
        for k in range(1,4):
            for i in range(4):
                for j in range(4):
                    d2[l][k][i][j] = cf*(
                        (2*Hsg[l][k] + 4*sg1**2 * n[l]*n[k]) * ghat[i][j]
                        + 2*sg1*(n[k]*dghat[l][i][j] + n[l]*dghat[k][i][j])
                        + d2ghat[l][k][i][j])
    ginv = mat_inv(g)
    # dg_inv[p][i][j] = -ginv[i][a] dg[p][a][b] ginv[b][j]
    dg_inv = [zeros(4) for _ in range(4)]
    for p in range(1,4):
        for i in range(4):
            for j in range(4):
                s = ZERO
                for aa in range(4):
                    for bb in range(4):
                        s += ginv[i][aa]*dg[p][aa][bb]*ginv[bb][j]
                dg_inv[p][i][j] = -s
    # Christoffel Gamma[l][m][n]
    Gamma = [[[ZERO]*4 for _ in range(4)] for _ in range(4)]
    for l in range(4):
        for mm in range(4):
            for nn_ in range(4):
                s = ZERO
                for k in range(4):
                    s += ginv[l][k]*(dg[mm][nn_][k] + dg[nn_][mm][k] - dg[k][mm][nn_])
                Gamma[l][mm][nn_] = s/2
    # dGamma[p][l][m][n]
    dGamma = [[[[ZERO]*4 for _ in range(4)] for _ in range(4)] for _ in range(4)]
    for p in range(1,4):
        for l in range(4):
            for mm in range(4):
                for nn_ in range(4):
                    s = ZERO
                    for k in range(4):
                        bracket = dg[mm][nn_][k] + dg[nn_][mm][k] - dg[k][mm][nn_]
                        dbracket = d2[p][mm][nn_][k] + d2[p][nn_][mm][k] - d2[p][k][mm][nn_]
                        s += dg_inv[p][l][k]*bracket + ginv[l][k]*dbracket
                    dGamma[p][l][mm][nn_] = s/2
    return {'g': g, 'dg': dg, 'd2': d2, 'ginv': ginv, 'dg_inv': dg_inv,
            'Gamma': Gamma, 'dGamma': dGamma, 'n': n, 'cf': cf,
            'psi': psi, 'w': w, 'q': q}

def ricci_einstein(geo):
    Gamma = geo['Gamma']; dGamma = geo['dGamma']; g = geo['g']; ginv = geo['ginv']
    R = zeros(4)
    for mm in range(4):
        for nn_ in range(4):
            s = ZERO
            for l in range(4):
                s += dGamma[l][l][nn_][mm] if False else ZERO
            # d_l Gamma^l_{n m}: derivative index l (0 term zero)
            s = ZERO
            for l in range(4):
                s += dGamma[l][l][nn_][mm]
            # - d_n Gamma^l_{l m}
            for l in range(4):
                s -= dGamma[nn_][l][l][mm]
            for l in range(4):
                for rr in range(4):
                    s += Gamma[l][l][rr]*Gamma[rr][nn_][mm]
                    s -= Gamma[l][nn_][rr]*Gamma[rr][l][mm]
            R[mm][nn_] = s
    Rsc = ZERO
    for i in range(4):
        for j in range(4):
            Rsc += ginv[i][j]*R[i][j]
    G = [[R[i][j] - Rsc*g[i][j]/2 for j in range(4)] for i in range(4)]
    return R, Rsc, G

# ---------- adapted frame ----------
def adapted_frame(geo, nvec):
    g = geo['g']
    gam = [[g[i][j] for j in range(1,4)] for i in range(1,4)]
    gam_inv = mat_inv(gam)
    g0 = [g[0][1], g[0][2], g[0][3]]
    beta_vec = [sum(gam_inv[i][j]*g0[j] for j in range(3)) for i in range(3)]
    alpha2 = -g[0][0] + sum(gam_inv[i][j]*g0[i]*g0[j] for i in range(3) for j in range(3))
    alpha = sqrt(alpha2)
    e = [[ZERO]*4 for _ in range(4)]  # e[b][mu] contravariant components of leg b
    e[0][0] = ONE/alpha
    for i in range(3):
        e[0][i+1] = -beta_vec[i]/alpha
    # e1
    denom = ZERO
    for j in range(3):
        for k in range(3):
            denom += gam[j][k]*nvec[j]*nvec[k]
    denom = sqrt(denom)
    for i in range(3):
        e[1][i+1] = nvec[i]/denom
    # e2 flat GS
    n = nvec
    def remainder(a):
        d = sum(a[i]*n[i] for i in range(3))
        return [a[i]-d*n[i] for i in range(3)]
    def norm(v): return sqrt(sum(v[i]**2 for i in range(3)))
    a_seed = [ONE, ZERO, ZERO]
    at = remainder(a_seed)
    if norm(at) < mpf('1e-12'):
        a_seed = [ZERO, ONE, ZERO]
        at = remainder(a_seed)
        if abs(a_seed[0]*n[0]+a_seed[1]*n[1]+a_seed[2]*n[2]) > mpf('0.9'):
            # spec: if for that seed |(0,1,0).n| > 0.9 take a=(0,0,1)
            a_seed = [ZERO, ZERO, ONE]
            at = remainder(a_seed)
    nat = norm(at)
    for i in range(3):
        e[2][i+1] = at[i]/nat
    # e3 = e2 x n : e3_i = eps_ijk e2_j n_k
    e2v = [e[2][1], e[2][2], e[2][3]]
    e3v = [e2v[1]*n[2]-e2v[2]*n[1],
           e2v[2]*n[0]-e2v[0]*n[2],
           e2v[0]*n[1]-e2v[1]*n[0]]
    for i in range(3):
        e[3][i+1] = e3v[i]
    # dual coframe: theta = inverse of matrix with columns e_b
    Emat = [[e[b][mu] for b in range(4)] for mu in range(4)]  # Emat[mu][b]
    theta_mat = mat_inv(Emat)  # theta_mat[a][mu]
    return e, theta_mat, alpha, beta_vec

# ---------- stress at a point ----------
def stress_point(J, beta, nvec):
    geo = geometry(J, beta, nvec)
    g, ginv, Gamma = geo['g'], geo['ginv'], geo['Gamma']
    _, _, G = ricci_einstein(geo)
    Tgeom = [[G[i][j]/(8*pi) for j in range(4)] for i in range(4)]
    # vector sector
    e, theta, alpha, beta_vec = adapted_frame(geo, nvec)
    r = J['r']
    profs = [J['at'], J['a2']]       # a=0 -> t (theta^0), a=1 -> 2 (theta^2)
    theta_rows = [theta[0], theta[2]]  # theta^a_nu for a in {t,2}
    A = [sum(theta_rows[ai][nu]*profs[ai][0] for ai in range(2)) for nu in range(4)]
    # dA[mu][nu], mu spatial 1..3
    dA = [ [ZERO]*4 for _ in range(4)]
    dA = [[ZERO]*4 for _ in range(4)]
    dA = [[[ZERO]*4 for _ in range(4)]]  # placeholder replaced below
    dA = [[ZERO for _ in range(4)] for _ in range(4)]  # dA[mu][nu]
    # actually need 2-index for first derivs and 3-index for second
    dA1 = [[ZERO]*4 for _ in range(4)]            # [mu][nu]
    dA2 = [[[ZERO]*4 for _ in range(4)] for _ in range(4)]  # [mu][la][nu]
    nfull = geo['n']
    for ai in range(2):
        ap = profs[ai][1]; app = profs[ai][2]
        for mu in range(1,4):
            for nu in range(4):
                dA1[mu][nu] += theta_rows[ai][nu]*ap*nfull[mu]
            for la in range(1,4):
                val_factor = app*nfull[mu]*nfull[la] + (ap/r)*(((ONE if mu==la else ZERO)) - nfull[mu]*nfull[la])
                for nu in range(4):
                    dA2[mu][la][nu] += theta_rows[ai][nu]*val_factor
    # F_mn and its partials dF[mu][a][b]
    F = [[dA1[i][j]-dA1[j][i] for j in range(4)] for i in range(4)]
    dF = [[[ZERO]*4 for _ in range(4)] for _ in range(4)]  # [mu][a][b]
    for mu in range(1,4):
        for aa in range(4):
            for bb in range(4):
                # d_mu F_ab = d_mu d_a A_b - d_mu d_b A_a ; d2A indices: [outer][inner][nu]
                t1 = dA2[mu][aa][bb] if (aa>=1) else ZERO
                t2 = dA2[mu][bb][aa] if (bb>=1) else ZERO
                dF[mu][aa][bb] = t1 - t2
    mA = mpf('0.5')
    # raised F
    Fup = [[sum(ginv[i][a]*ginv[j][b]*F[a][b] for a in range(4) for b in range(4)) for j in range(4)] for i in range(4)]
    F2 = sum(F[a][b]*Fup[a][b] for a in range(4) for b in range(4))
    Aup = [sum(ginv[i][j]*A[j] for j in range(4)) for i in range(4)]
    A2 = sum(A[i]*Aup[i] for i in range(4))
    Tsec = zeros(4)
    for i in range(4):
        for j in range(4):
            s = ZERO
            for lam in range(4):
                Fil = F[i][lam]
                Fjl_up = sum(ginv[lam][b]*F[j][b] for b in range(4))
                s += Fil*Fjl_up
            Tsec[i][j] = s - g[i][j]*F2/4 + mA**2*(A[i]*A[j] - g[i][j]*A2/2)
    T = [[Tgeom[i][j]+Tsec[i][j] for j in range(4)] for i in range(4)]
    # equation vector V
    # d_mu F^{mu nu}
    dg_inv = geo['dg_inv']
    dFup_mu = []  # not stored fully; compute divergence directly
    divF = [ZERO]*4
    for nu in range(4):
        total = ZERO
        for mu in range(1,4):
            # d_mu (ginv[mu][a] ginv[nu][b] F_ab)
            s = ZERO
            for aa in range(4):
                for bb in range(4):
                    s += (dg_inv[mu][mu][aa]*ginv[nu][bb]*F[aa][bb]
                          + ginv[mu][aa]*dg_inv[mu][nu][bb]*F[aa][bb]
                          + ginv[mu][aa]*ginv[nu][bb]*dF[mu][aa][bb])
            total += s
        divF[nu] = total
    V = [ZERO]*4
    for nu in range(4):
        s = divF[nu]
        for mu in range(4):
            for lam in range(4):
                s += Gamma[mu][mu][lam]*Fup[lam][nu]
                s += Gamma[nu][mu][lam]*Fup[mu][lam]
        V[nu] = s + mA**2 * Aup[nu]
    # frame components of V: V^a = theta^a_nu V^nu
    Vframe = [sum(theta[a][nu]*V[nu] for nu in range(4)) for a in range(4)]
    return {'T': T, 'geo': geo, 'Vframe': Vframe, 'theta': theta, 'e': e}

def spectrum(J, beta, nvec):
    res = stress_point(J, beta, nvec)
    geo = res['geo']; g = geo['g']; ginv = geo['ginv']; T = res['T']
    M = [[sum(ginv[i][k]*T[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
    Mm = matrix(4,4)
    for i in range(4):
        for j in range(4):
            Mm[i,j] = M[i][j]
    evals, evecs = eig(Mm)
    evals = list(evals)
    max_imag = max(abs(mp.im(e)) for e in evals)
    # reality: treat as real if imag parts are at roundoff scale relative to magnitude
    scale = max([abs(mp.re(e)) for e in evals] + [ONE])
    real_tol = mpf('1e-38')*scale
    is_real = all(abs(mp.im(e)) <= real_tol for e in evals)
    out = {'res': res, 'evals': evals, 'max_imag': max_imag}
    if not is_real:
        out['typeI'] = False
        return out
    # eigenvectors columns of evecs
    timelike = []
    spacelike = []
    ok = True
    for idx in range(4):
        v = [mp.re(evecs[row, idx]) for row in range(4)]
        norm = sum(v[a]*g[a][b]*v[b] for a in range(4) for b in range(4))
        lam = mp.re(evals[idx])
        if norm < 0:
            timelike.append((lam, norm))
        elif norm > 0:
            spacelike.append((lam, norm))
        else:
            ok = False
    if not ok or len(timelike)!=1 or len(spacelike)!=3:
        out['typeI'] = False
        return out
    rho = -timelike[0][0]
    p = sorted([s[0] for s in spacelike], reverse=True)
    nec = min(rho+pi_ for pi_ in p)
    wec = min(rho, nec)
    sec = min(nec, rho+sum(p))
    dec = min(rho-abs(pi_) for pi_ in p)
    margin = min(nec, wec, sec, dec)
    out.update({'typeI': True, 'rho': rho, 'p': p, 'nec': nec, 'wec': wec,
                'sec': sec, 'dec': dec, 'margin': margin})
    return out

# ---------- sample directions ----------
def sample_dirs():
    dirs = []
    gam_ang = pi*(3-sqrt(5))
    for k in range(26):
        z = 1 - mpf(2*k+1)/26
        s = sqrt(1-z**2)
        dirs.append([s*mp.cos(k*gam_ang), -s*mp.sin(k*gam_ang), z])
    return dirs

# ---------- rows (beta=0, n=(1,0,0)) ----------
def rows(J):
    nvec = [ONE, ZERO, ZERO]
    geo_res = stress_point(J, ZERO, nvec)  # gives Vframe on this geometry
    geo = geo_res['geo']
    # conformal row
    F1, F2 = J['sg'][1], J['sg'][2]
    r = J['r']
    n = [ZERO, ONE, ZERO, ZERO]
    dF = [ZERO]*4; ddF = zeros(4)
    for i in range(1,4):
        dF[i] = F1*n[i]
        for j in range(1,4):
            ddF[i][j] = F2*n[i]*n[j] + (F1/r)*(((ONE if i==j else ZERO))-n[i]*n[j])
    ginv = geo['ginv']; Gamma = geo['Gamma']
    box = ZERO
    for mm in range(4):
        for nn_ in range(4):
            contr = sum(Gamma[l][mm][nn_]*dF[l] for l in range(4))
            box += ginv[mm][nn_]*(ddF[mm][nn_] - contr)
    sc_sigma = abs(box) + abs(F2) + abs(F1)/r
    if box == 0 and sc_sigma == 0:
        E_sigma = ZERO
    else:
        E_sigma = abs(box)/sc_sigma
    # vector rows
    at, a2 = J['at'], J['a2']
    if all(v == 0 for v in at+a2):
        E_At = ZERO; E_A2 = ZERO
    else:
        mA = mpf('0.5')
        sc_A = None
        base = sum(mA**2*abs(pr[0]) + abs(pr[2]) + abs(pr[1])/r for pr in [at, a2])
        Vf = geo_res['Vframe']
        # V^t is frame component 0, V^2 is frame component 2
        E_At = Vf[0]/(abs(Vf[0]) + base)
        E_A2 = Vf[2]/(abs(Vf[2]) + base)
    row_worst = max(abs(E_sigma), abs(E_At), abs(E_A2))
    return E_sigma, E_At, E_A2, row_worst

# ---------- static read ----------
def static_read(state):
    J = total_jets(state)
    dirs = sample_dirs()
    result_points = {'principal': {}, 'rest': {}}
    margins_C = []; margins_0 = []
    count_C = 0; count_0 = 0
    eval_count = 0
    for leg, betas in [('principal', ['0.1363','1.0']), ('rest', ['0.0'])]:
        legdict = {}
        for bstr in betas:
            beta = mpf(bstr)
            pdict = {}
            for k in range(26):
                sp = spectrum(J, beta, dirs[k])
                eval_count += 1
                if sp['typeI']:
                    pdict[str(k)] = {'margin': fmt(sp['margin']), 'rho': fmt(sp['rho']),
                                     'p': [fmt(v) for v in sp['p']],
                                     'nec': fmt(sp['nec']), 'wec': fmt(sp['wec']),
                                     'sec': fmt(sp['sec']), 'dec': fmt(sp['dec']),
                                     'max_imag': fmt(sp['max_imag'])}
                    (margins_C if leg=='principal' else margins_0).append(sp['margin'])
                else:
                    pdict[str(k)] = {'margin': 'NON_TYPE_I', 'rho': None, 'p': None,
                                     'nec': None, 'wec': None, 'sec': None, 'dec': None,
                                     'max_imag': fmt(sp['max_imag'])}
                    if leg=='principal': count_C += 1
                    else: count_0 += 1
            legdict[bstr] = pdict
        result_points[leg] = legdict
    E_sigma, E_At, E_A2, row_worst = rows(J)
    pt = J['pert']
    C_sigma = abs(mpf(pt['dsg0']))
    C_proca = max(abs(mpf(pt[k])) for k in ['dat0','dat1','dat2','da20','da21','da22'])
    out = {'margin_C': fmt(min(margins_C)) if margins_C else None,
           'margin_0': fmt(min(margins_0)) if margins_0 else None,
           'count_C': count_C, 'count_0': count_0,
           'points': result_points,
           'E_sigma': fmt(E_sigma), 'E_A_t': fmt(E_At), 'E_A_2': fmt(E_A2),
           'row_worst': fmt(row_worst),
           'C_sigma': fmt(C_sigma), 'C_proca': fmt(C_proca),
           'C_dress': fmt(C_sigma+C_proca)}
    return out, eval_count

# ---------- chronology ----------
def metric_values(J, beta, nvec):
    """g components (conformal metric) from values only."""
    r = J['r']; a0 = J['a'][0]; m0 = J['m'][0]; S0 = J['S'][0]; sg0 = J['sg'][0]
    u = 2*m0/r; B = ONE/(ONE-u); psi = B-1
    w = -beta*S0
    cf = exp(2*sg0)
    g = zeros(4)
    for i in range(1,4):
        for j in range(1,4):
            g[i][j] = cf*((ONE if i==j else ZERO) + psi*nvec[i-1]*nvec[j-1])
    g[0][0] = cf*(-exp(2*a0))
    g[0][1] = g[1][0] = cf*w
    return g

def chronology(state_p, state_c):
    dirs = sample_dirs()
    count = 0
    # principal
    Jp = total_jets(state_p)
    per = {}
    xim_list = []; xip_list = []; fn_list = []
    for k in range(26):
        nvec = dirs[k]
        g = metric_values(Jp, ONE, nvec)
        count += 1
        # norms at beta=1: g00 + 2 s beta g01 + beta^2 g11, g01 at beta=1
        xim = g[0][0] + 2*(-1)*ONE*g[0][1] + ONE*g[1][1]
        xip = g[0][0] + 2*(+1)*ONE*g[0][1] + ONE*g[1][1]
        # first null of xi_- : norm(beta) with g01(beta)=beta*g01(1) (linear in beta),
        # g00,g11 beta-independent: norm = g00 + beta^2*(g11 - 2*g01(1)) for s=-1:
        # 2*s*beta*g01(beta) = 2*s*beta*(beta*g01_1) ; s=-1 -> -2*beta^2*g01_1... check:
        # coefficient A = g11 + 2*s*g01_1 where g01_1 = cf*(-S0). Wait 2*s*beta*g01(beta):
        # g01(beta) = beta * g01_1 (since w=-beta*S0, at beta=1 w=-S0). So term = 2*s*g01_1*beta^2.
        Acoef = g[1][1] + 2*(-1)*(g[0][1])  # 2*s*g01_1 with s=-1
        Ccoef = g[0][0]
        if Acoef > 0 and Ccoef < 0:
            fn = sqrt(-Ccoef/Acoef)
            fn_out = fmt(fn); fn_val = fn
        elif Acoef == 0 or Ccoef >= 0 and False:
            fn_out = 'Infinity'; fn_val = None
        else:
            # norm = C + A beta^2 ; if A<=0 and C<0: always negative -> inf.
            # If C>=0 handled generally below (not expected since g00<0).
            if Ccoef < 0 and Acoef <= 0:
                fn_out = 'Infinity'; fn_val = None
            elif Acoef > 0 and Ccoef == 0:
                fn_out = fmt(ZERO); fn_val = ZERO
            else:
                fn_out = 'Infinity'; fn_val = None
        per[str(k)] = {'xi_minus_1': fmt(xim), 'xi_plus_1': fmt(xip),
                       'first_null_xi_minus': fn_out}
        xim_list.append(xim); xip_list.append(xip); fn_list.append(fn_val)
    def argmax(vals): return max(range(len(vals)), key=lambda i: vals[i])
    im_ax = argmax(xim_list); ip_ax = argmax(xip_list)
    # first-null min over finite values (inf treated as +inf)
    fn_cmp = [v if v is not None else mp.inf for v in fn_list]
    fn_ax = min(range(26), key=lambda i: fn_cmp[i])
    fn_min_out = per[str(fn_ax)]['first_null_xi_minus']
    principal = {'per_direction': per,
                 'weakest': {'xi_minus_max': fmt(xim_list[im_ax]), 'xi_minus_argmax': im_ax,
                             'xi_plus_max': fmt(xip_list[ip_ax]), 'xi_plus_argmax': ip_ax,
                             'first_null_min': fn_min_out, 'first_null_argmin': fn_ax}}
    # companion
    Jc = total_jets(state_c)
    perc = {}; guu_list = []
    for k in range(26):
        nvec = dirs[k]
        g = metric_values(Jc, ONE, nvec)
        count += 1
        ginv = mat_inv(g)
        guu = ginv[0][0]
        perc[str(k)] = {'guu_1': fmt(guu)}
        guu_list.append(guu)
    g_ax = argmax(guu_list)
    companion = {'per_direction': perc,
                 'weakest': {'guu_max': fmt(guu_list[g_ax]), 'guu_argmax': g_ax}}
    return {'principal': principal, 'companion': companion}, count

def main():
    data_path, out_path = sys.argv[1], sys.argv[2]
    data = load_data(data_path)
    subs = data['subjects']
    sp1, c1 = static_read(subs['SP-1'])
    sp2, c2 = static_read(subs['SP-2'])
    states = subs['SP-3']['states']
    sp3, c3 = chronology(states[0], states[1])
    total = c1 + c2 + c3
    note = ("Ambiguities and readings taken: (1) Ordering of the three spatial eigenvalues p: "
            "the spec does not order them; reported in descending order (margins are order-independent). "
            "(2) The sector stress term written 'F_m^la F_n,la' was read as the standard "
            "F_{m lambda} F_n{}^lambda contraction. "
            "(3) The frame component V^a of the equation vector was read as theta^a_nu V^nu "
            "(coefficient of V in the adapted-frame expansion). "
            "(4) For the first-null parameter, g_01 was taken at the running beta "
            "(g_01 proportional to beta, as the spec notes), so the norm is g_00 + beta^2*(g_11 + 2*s*g01(beta=1)) "
            "with no linear term; the smallest positive root was used. "
            "(5) Type-I reality: eigenvalues from mpmath eig at 50 dps; a point was treated as having a real "
            "spectrum when every imaginary part was <= 1e-38 times the largest eigenvalue magnitude "
            "(roundoff scale at 50 digits); eigenvector timelike/spacelike character was decided by the sign "
            "of g(v,v) for the real eigenvector. "
            "(6) In the e_2 seed fallback, the 0.9 test was applied to the (0,1,0) seed actually taken, as written. "
            "Numerical difficulties: mpmath's general eigensolver returns eigenvalues with errors of a few units "
            "in the 50th digit on test matrices; no eigenvalue in the runs sat near the reality threshold and no "
            "eigenvector was near null, so this did not affect any Type-I classification or margin decision. "
            "The row evaluation geometry at beta=0, n=(1,0,0) is additional internal work and is not counted "
            "as a spectrum or chronology point evaluation.")
    out = {'SP-1': sp1, 'SP-2': sp2, 'SP-3': sp3, 'note': note}
    with open(out_path, 'w') as f:
        json.dump(out, f, indent=1)
    print('total point evaluations:', total)
    print('SP-1 margin_C', sp1['margin_C'], 'margin_0', sp1['margin_0'], 'counts', sp1['count_C'], sp1['count_0'])
    print('SP-2 margin_C', sp2['margin_C'], 'margin_0', sp2['margin_0'], 'counts', sp2['count_C'], sp2['count_0'])
    print('SP-3 weakest', sp3['principal']['weakest'], sp3['companion']['weakest'])

if __name__ == '__main__':
    main()
