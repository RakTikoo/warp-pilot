#!/usr/bin/env python3
"""
p663_mp.py -- Phase 663 item (b):
THE MARGINS_MP DEGENERATE-PAIR
CLASSIFIER REPAIR (I-606-1), as
amended by A-663-1 and A-663-2.

g66_mp.margins_mp raises on a
near-degenerate eigenvalue pair:
mp.eig returns a complex
eigenvector basis, the eta-norm of
a complex eigenvector is an mpc,
and the comparison eta_norm < 0
raises TypeError. Both gate mp
forms call margins_mp, so both
raise.

THE REPAIR: same input, same
return schema, same margin
formulas, same reality rule
(|im| > 1e-25 -> not Type I). Only
the eigendecomposition changes:
 (1) eigenvalues from the gate
     file's own _charpoly_roots
     (full multiset, no eigenvector
     basis); reality screened for
     ALL roots before any
     eigenvector work (at MP6 this
     returns the registered flag
     'complex_eigenvalue_pair');
 (2) roots clustered by separation
     of real parts (CLUSTER_TOL);
 (3) per cluster, the invariant
     subspace from the RIESZ
     PROJECTOR in polynomial form,
     P = prod over outside roots mu
     of (Mm - mu I)/(centre - mu);
     the basis is P's pivot columns
     (PROJ_TOL relative) and
     rank(P) != cluster size
     returns the flag
     'defective_or_unresolved'
     (A-663-2: RREF null spaces of
     (Mm - centre I) are too
     fragile at 1e-12 separations —
     RREF pivots are not singular
     values);
 (4) within the subspace, the
     restricted operator
     R = (V^T V)^-1 V^T (Mm V);
     each DISTINCT root's
     eigenvector is the dominant
     column of the within-subspace
     projector over the cluster's
     other roots, classified by
     its own eta-norm (A-663-1
     Finding 1: at MP3 and MP8 the
     closest pair is {-rho_eig,
     p_min} — it straddles the
     timelike boundary in value
     and cannot be classified by
     the subspace's signature
     alone); exactly-degenerate
     roots (within ROOT_EQ_TOL)
     take the signature sub-case
     with a diagonalisability
     check, and an indefinite or
     null-containing eigenspace
     returns the flag
     'degenerate_eigenspace_not_
     typeI';
 (5) Type I iff exactly one root
     classifies timelike and none
     null. rho and ps from the
     roots themselves; margins by
     the original formulas.
The classifier never raises on a
tensor input: every failure mode
is a returned flag. Tolerances
come from p663_tolerances.json
(A-663-1, A-663-2); this module
refuses to import without it.

gate66/work is not edited; this
module lives in phase663/work for
Gate-67's registration to adopt.
"""
import json
import os

from mpmath import mp, mpf, matrix as mpmatrix, fabs

import g66_mp as GM  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
_TOL_PATH = os.path.join(HERE, 'p663_tolerances.json')
if not os.path.exists(_TOL_PATH):
    raise RuntimeError(
        'p663_tolerances.json absent: Amendments '
        'A-663-1/A-663-2 have not been filed; the '
        'repaired classifier may not run before them.')
_TOL = json.load(open(_TOL_PATH))
CLUSTER_TOL = mpf(_TOL['cluster_tol'])
GRAM_TOL = mpf(_TOL['gram_tol'])
ROOT_EQ_TOL = mpf(_TOL['root_eq_tol'])
DIAG_TOL = mpf(_TOL['diag_tol'])
PROJ_TOL = mpf(_TOL['proj_tol'])
IMAG_TOL = mpf(10) ** -25   # the original rule


def _pivot_columns(M, tol_rel):
    """Pivot column indices of an mpf
    matrix by Gauss-Jordan with
    partial pivoting; pivots with
    |value| <= tol_rel * max|entry|
    are treated as zero."""
    n, m = M.rows, M.cols
    A = M.copy()
    scale = mpf(0)
    for i in range(n):
        for j in range(m):
            if fabs(A[i, j]) > scale:
                scale = fabs(A[i, j])
    thr = tol_rel * (scale if scale > 0 else mpf(1))
    piv_cols = []
    row = 0
    for col in range(m):
        if row >= n:
            break
        piv = max(range(row, n),
                  key=lambda rr: fabs(A[rr, col]))
        if fabs(A[piv, col]) <= thr:
            continue
        if piv != row:
            for cc in range(m):
                A[row, cc], A[piv, cc] = \
                    A[piv, cc], A[row, cc]
        pv = A[row, col]
        for cc in range(m):
            A[row, cc] /= pv
        for rr in range(n):
            if rr != row and A[rr, col] != 0:
                f = A[rr, col]
                for cc in range(m):
                    A[rr, cc] -= f * A[row, cc]
        piv_cols.append(col)
        row += 1
    return piv_cols


def _riesz_projector(Mm, centre, outside_roots):
    """P = prod_mu (Mm - mu I)/(centre
    - mu) over the roots outside the
    cluster; im(P) is the cluster's
    invariant subspace."""
    P = mp.eye(4)
    I4 = mp.eye(4)
    for mu in outside_roots:
        P = P * (Mm - mu * I4) / (centre - mu)
    return P


def _eta2(v):
    """eta-norm squared of a real
    4-vector: -v0^2 + v1^2 + v2^2 + v3^2."""
    return -v[0] ** 2 + v[1] ** 2 + v[2] ** 2 + v[3] ** 2


def _classify_eta2(e2):
    if e2 < -GRAM_TOL:
        return 'timelike'
    if fabs(e2) <= GRAM_TOL:
        return 'null'
    return 'spacelike'


def margins_mp_repaired(That):
    """The repaired classifier: the
    instrument's formulas, a
    degenerate-safe eigendecomposition.
    Same return schema as
    g66_mp.margins_mp, plus a
    'repair_diag' block and a
    'reason' on flags."""
    Mm = mpmatrix(4, 4)
    for i in range(4):
        for j in range(4):
            Mm[i, j] = (-That[i, j] if i == 0 else That[i, j])
    roots = GM._charpoly_roots(Mm)
    roots_str = [str(z) for z in roots]
    for z in roots:
        if fabs(mp.im(z)) > IMAG_TOL:
            return {'typeI': False, 'roots': roots_str,
                    'reason': 'complex_eigenvalue_pair'}
    re_parts = [mp.re(z) for z in roots]
    order = sorted(range(4), key=lambda i: re_parts[i])
    clusters = [[order[0]]]
    for idx in order[1:]:
        prev = clusters[-1][-1]
        if re_parts[idx] - re_parts[prev] <= CLUSTER_TOL:
            clusters[-1].append(idx)
        else:
            clusters.append([idx])
    diag = {'roots': roots_str, 'clusters': []}
    root_class = {}   # root index -> class
    for cl in clusters:
        k = len(cl)
        centre = sum(re_parts[i] for i in cl) / k
        outside = [re_parts[i] for i in range(4)
                   if i not in cl]
        P = _riesz_projector(Mm, centre, outside)
        piv = _pivot_columns(P, PROJ_TOL)
        entry = {'centre': str(centre), 'size': k,
                 'rank': len(piv),
                 'root_indices': list(cl)}
        diag['clusters'].append(entry)
        if len(piv) != k:
            entry['signature'] = 'defective_or_unresolved'
            return {'typeI': False, 'roots': roots_str,
                    'reason': 'defective_or_unresolved',
                    'repair_diag': diag}
        basis = []
        for c in piv:
            v = mpmatrix(4, 1)
            for i in range(4):
                v[i] = P[i, c]
            basis.append(v)
        if k == 1:
            v = basis[0]
            vn = v / mp.sqrt(sum(v[i] ** 2
                                 for i in range(4)))
            e2 = _eta2(vn)
            entry['eta2'] = str(e2)
            root_class[cl[0]] = _classify_eta2(e2)
            continue
        # restricted operator R on the subspace
        V = mpmatrix(4, k)
        for c in range(k):
            for i in range(4):
                V[i, c] = basis[c][i]
        MV = Mm * V
        Gt = V.T * V
        S = V.T * MV
        R = mp.inverse(Gt) * S
        entry['R'] = [[str(R[i, j]) for j in range(k)]
                      for i in range(k)]
        vals = [re_parts[i] for i in cl]
        max_sep = max(abs(vals[a] - vals[b])
                      for a in range(k) for b in range(k))
        if max_sep <= ROOT_EQ_TOL:
            # exactly-degenerate sub-case
            dev = mpf(0)
            for i in range(k):
                for j in range(k):
                    d = fabs(R[i, j]
                             - (centre if i == j else 0))
                    if d > dev:
                        dev = d
            entry['diag_dev'] = str(dev)
            if dev > DIAG_TOL:
                entry['signature'] = \
                    'defective_or_unresolved'
                return {'typeI': False, 'roots': roots_str,
                        'reason': 'defective_or_unresolved',
                        'repair_diag': diag}
            B = mpmatrix(k, k)
            for a in range(k):
                for b in range(k):
                    B[a, b] = -basis[a][0] * basis[b][0] \
                        + sum(basis[a][c] * basis[b][c]
                              for c in range(1, 4))
            evals = mp.eigsy(B, eigvals_only=True)
            evals = [evals[i] for i in range(k)]
            entry['gram_evals'] = [str(e) for e in evals]
            n_neg = sum(1 for e in evals if e < -GRAM_TOL)
            n_null = sum(1 for e in evals
                         if fabs(e) <= GRAM_TOL)
            if n_neg == 0 and n_null == 0:
                entry['signature'] = 'spacelike_degenerate'
                for i in cl:
                    root_class[i] = 'spacelike'
            else:
                entry['signature'] = \
                    'degenerate_eigenspace_not_typeI'
                return {'typeI': False, 'roots': roots_str,
                        'reason':
                            'degenerate_eigenspace_not_typeI',
                        'repair_diag': diag}
            continue
        # distinct roots: per-root eigenvectors via
        # the within-subspace projector
        Ik = mp.eye(k)
        entry['per_root'] = []
        for a, i in enumerate(cl):
            lam = re_parts[i]
            Q = mp.eye(k)
            for b, j in enumerate(cl):
                if b != a:
                    Q = Q * (R - re_parts[j] * Ik) \
                        / (lam - re_parts[j])
            best_c, best_n = None, mpf(-1)
            for c in range(k):
                n2 = sum(Q[x, c] ** 2 for x in range(k))
                if n2 > best_n:
                    best_n, best_c = n2, c
            if best_c is None or best_n <= mpf(10) ** -25:
                entry['signature'] = \
                    'defective_or_unresolved'
                return {'typeI': False, 'roots': roots_str,
                        'reason': 'defective_or_unresolved',
                        'repair_diag': diag}
            u = mpmatrix(k, 1)
            for x in range(k):
                u[x] = Q[x, best_c]
            w = V * u
            e2 = _eta2(w)
            root_class[i] = _classify_eta2(e2)
            entry['per_root'].append(
                {'root': str(lam), 'eta2': str(e2),
                 'class': root_class[i]})
    classes = [root_class[i] for i in range(4)]
    diag['root_classes'] = classes
    if classes.count('timelike') != 1 \
            or 'null' in classes:
        return {'typeI': False, 'roots': roots_str,
                'reason': 'no_unique_timelike_eigenvector',
                'repair_diag': diag}
    t_idx = classes.index('timelike')
    rho = -re_parts[t_idx]
    ps = [re_parts[i] for i in range(4) if i != t_idx]
    nec = min(rho + p for p in ps)
    sec = min(nec, rho + sum(ps))
    dec = min(rho, rho - max(abs(p) for p in ps))
    wec = min(rho, nec)
    return {'typeI': True, 'rho_eig': rho, 'p_all': ps,
            'nec': nec, 'wec': wec, 'sec': sec, 'dec': dec,
            'rho_plus_min_p': rho + min(ps),
            'repair_diag': diag}


def mp_point_repaired(asm, pt_pose):
    """g66_mp.mp_point with the
    repaired classifier substituted
    (the lineage's patching idiom;
    the original is restored)."""
    orig = GM.margins_mp
    GM.margins_mp = margins_mp_repaired
    try:
        return GM.mp_point(asm, pt_pose)
    finally:
        GM.margins_mp = orig


def mp_point_from_profiles_repaired(pt_pose, pr_pose_f64):
    """g66_mp.mp_point_from_profiles
    with the repaired classifier."""
    orig = GM.margins_mp
    GM.margins_mp = margins_mp_repaired
    try:
        return GM.mp_point_from_profiles(pt_pose,
                                         pr_pose_f64)
    finally:
        GM.margins_mp = orig
