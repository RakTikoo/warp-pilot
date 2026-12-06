"""p669_scope.py -- Phase 669 SS2: the
gate-scope reader. Builds the gate
point set (J-669-3), reads wa + audit4
at both spacings, and reduces by the
instrument's own summarise / legality /
second_path_signs, plus per-band
records in p663_auditset's schema.
Registration SS1 (EC-669-4) / SS2."""
import sys

import numpy as np

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase664/work')
import p417_lib as A  # noqa: E402
import wa_auditor as wa  # noqa: E402
import p503_lib as p503  # noqa: E402

DTYPE = np.float64
EC = ('nec', 'wec', 'sec', 'dec')
W_CELL = (29.0 - 1.0) / 41.0     # p619_lib's, POSE (1.0, 29.0)
STEP = W_CELL / 16.0
BANDS = (('inner', 1.0, 4.8),
         ('span_node6', 4.8, 8.2),
         ('span_R2', 8.2, 13.9),
         ('span_node20', 13.9, 15.4),
         ('span_R4', 15.4, 20.8),
         ('span_highr', 20.8, 24.8),
         ('outer', 24.8, 30.0))
ANATOMY_RADII = (2.5, 2.75, 3.0, 3.25,
                 27.0, 27.25, 27.5, 29.0)


def gate_radii():
    """Returns (radii, band_index per
    radius). Band grids: arange from the
    band's left edge at STEP (the spans
    keep their registered grids);
    anatomy radii inserted exactly."""
    radii = []
    band = []
    for bi, (nm, a, b) in enumerate(BANDS):
        rr = np.arange(a, b + 1e-12, STEP)
        radii.extend(float(x) for x in rr)
        band.extend([bi] * len(rr))
    for r in ANATOMY_RADII:
        if min(abs(r - x) for x in radii) > 1e-9:
            bi = next(i for i, (nm, a, b)
                      in enumerate(BANDS)
                      if a - 1e-12 <= r <= b + 1e-12)
            radii.append(float(r))
            band.append(bi)
    order = np.argsort(radii)
    return (np.asarray(radii, dtype=DTYPE)[order],
            np.asarray(band)[order])


def build_points(radii, dirs):
    pts = np.concatenate([dirs * r for r in radii])
    radp = np.linalg.norm(pts, axis=1)
    return pts.astype(DTYPE), radp


def band_records(m, band_of_point, n_dirs):
    """Per-band x channel records in
    p663_auditset.h2_read's schema, from
    one read m (margins + typeI)."""
    out = {}
    for bi, (nm, a, b) in enumerate(BANDS):
        mask = band_of_point == bi
        e = {'n_radii': int(mask.sum() // n_dirs)}
        for ch in EC:
            Av = m[ch][mask]
            TI = m['typeI'][mask]
            e[ch] = {}
            finite = np.isfinite(Av)
            if finite.any():
                idx = np.where(mask)[0]
                j = int(np.argmin(
                    np.where(finite, Av, np.inf)))
                e[ch]['min'] = float(Av[j])
                e[ch]['argmin_flat'] = int(idx[j])
                e[ch]['argmin_typeI'] = bool(TI[j])
            else:
                e[ch]['min'] = None
                e[ch]['argmin_flat'] = None
                e[ch]['argmin_typeI'] = None
            tiv = np.where(TI & finite, Av, np.inf)
            if np.isfinite(tiv).any() and (tiv < np.inf).any():
                idx = np.where(mask)[0]
                j = int(np.argmin(tiv))
                e[ch]['typeI_min'] = float(tiv[j])
                e[ch]['typeI_argmin_flat'] = int(idx[j])
            else:
                e[ch]['typeI_min'] = None
                e[ch]['typeI_argmin_flat'] = None
        out[nm] = e
    return out


def read_scope(builder, beta, radii, dirs,
               band_of_radius, hs=(0.0375, 0.01875),
               chunk=2000):
    """The SS2 read. Returns the full
    record: per-h summaries, legality
    block inputs, second-path signs,
    per-band records, floor anatomy."""
    gf = builder.metric_factory(beta)
    pts, radp = build_points(radii, dirs)
    n_dirs = len(dirs)
    band_of_point = np.repeat(band_of_radius, n_dirs)
    out, raw = read_points(builder, beta, pts, radp,
                           band_of_point, n_dirs,
                           hs=hs, chunk=chunk)
    out['radii'] = [float(x) for x in radii]
    out['n_radii'] = int(len(radii))
    return out, raw


def read_points(builder, beta, pts, radp,
                band_of_point, n_dirs,
                hs=(0.0375, 0.01875), chunk=2000):
    """The reduction path on an explicit
    point array (EC-669-4 feeds the
    control set's exact array)."""
    gf = builder.metric_factory(beta)
    by_h = {}
    legal_input = {}
    raw = {}
    for h in hs:
        hk = f'h{h}'
        m = A.audit_chunked(gf, pts, h, wa.audit,
                            chunk=chunk)
        m4 = A.audit_chunked(gf, pts, h, p503.audit4,
                             chunk=chunk)
        s = A.summarise(m, pts, radp)
        sp = A.second_path_signs(m4, radp)
        bands = band_records(m, band_of_point, n_dirs)
        # resolve band argmin flats to (r, dir, point)
        radii_of_point = radp
        for nm, e in bands.items():
            for ch in EC:
                for key in ('argmin_flat', 'typeI_argmin_flat'):
                    fl = e[ch].get(key)
                    if fl is not None:
                        e[ch][key.replace('_flat', '_r')] = \
                            float(radii_of_point[fl])
                        e[ch][key.replace('_flat', '_dir')] = \
                            int(fl % n_dirs)
                        e[ch][key.replace('_flat', '_pt')] = \
                            [float(x) for x in pts[fl]]
                    else:
                        e[ch][key.replace('_flat', '_r')] = None
                        e[ch][key.replace('_flat', '_dir')] = None
                        e[ch][key.replace('_flat', '_pt')] = None
                e[ch].pop('argmin_flat', None)
                e[ch].pop('typeI_argmin_flat', None)
        # floor anatomy: nonsig points' radii distribution
        That = m['That']
        scale = np.max(np.abs(That), axis=(1, 2))
        thr = s['thr']
        ns = scale <= thr
        floor_anat = {}
        if ns.sum() > 10:
            absnec = np.abs(m['nec'][ns])
            med = float(np.nanmedian(absnec))
            rns = radp[ns]
            # the median nonsig point itself
            idx_ns = np.where(ns)[0]
            order = np.argsort(absnec)
            mid = order[len(order) // 2]
            mpt = pts[idx_ns[mid]]
            floor_anat = {
                'median_abs_nec': med,
                'median_point_r': float(rns[mid]),
                'median_point': [float(x) for x in mpt],
                'median_dir': [float(x) for x in
                               mpt / np.linalg.norm(mpt)],
                'n_nonsig': int(ns.sum())}
        by_h[hk] = {'summary': s, 'second_path': sp,
                    'bands': bands,
                    'floor_anatomy': floor_anat}
        legal_input[hk] = s
        raw[hk] = (m, m4)
    leg = A.legality(legal_input)
    uniq_radii = np.unique(radp)
    out = {'by_h': by_h, 'legality': leg,
           'n_radii': int(len(uniq_radii)),
           'n_points': int(len(pts)),
           'radii': [float(x) for x in uniq_radii]}
    sp_ok = all(
        by_h[f'h{h}']['second_path'][k] is not None
        and by_h[f'h{h}']['second_path'][k] > 0
        for h in hs for k in EC)
    out['second_path_sign_agreement'] = bool(sp_ok)
    out['legal_full_common_bars'] = bool(leg['legal'] and sp_ok)
    return out, raw
