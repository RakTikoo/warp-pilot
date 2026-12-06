"""p669_gapmap.py -- Phase 669 SS3:
the fresh gap map (606's form, 656's
seeding rider). Starts from SS2's band
argmins + the added anatomy seeds;
gate-form (H4) polishes; endpoints
re-read at both spacings + audit4."""
import sys

import numpy as np

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase664/work')
sys.path.insert(0, f'{WP}/phase669/work')
import p417_lib as A  # noqa: E402
from p669_common import point_read, polish  # noqa: E402

EC = ('nec', 'wec', 'sec', 'dec')


def band_argmin_starts(scope):
    """(i) every band x channel Type-I
    argmin of SS2 (h = 0.0375 read)."""
    starts = []
    bands = scope['by_h']['h0.0375']['bands']
    for nm, e in bands.items():
        for ch in EC:
            pt = e[ch].get('typeI_argmin_pt')
            if pt is not None:
                pt = np.asarray(pt, dtype=float)
                starts.append({
                    'kind': f'band_argmin:{nm}',
                    'channel': ch,
                    'r0': float(np.linalg.norm(pt)),
                    'dir': (pt / np.linalg.norm(pt)).tolist()})
    return starts


def added_seeds(scope, dec_dir_668, dense_worst_pt):
    """(ii) 656's added seeds at the
    anatomy (registration SS3)."""
    fa = scope['by_h']['h0.0375']['floor_anatomy']
    fdir = fa['median_dir']
    d68 = A.DIRS162[68]
    x = np.array([1.0, 0.0, 0.0])
    seeds = [
        ('added:outer_DECband', 'dec', 27.0, dec_dir_668),
        ('added:outer_DECband', 'sec', 27.0, dec_dir_668),
        ('added:shell', 'dec', 29.0, d68.tolist()),
        ('added:shell', 'sec', 29.0, d68.tolist()),
        ('added:shell_x', 'nec', 29.0, x.tolist()),
        ('added:floor_shell', 'nec', 3.0, fdir),
        ('added:floor_shell', 'dec', 3.0, fdir),
        ('added:floor_shell', 'nec', 2.5, fdir),
        ('added:floor_shell', 'nec', 3.25, fdir),
    ]
    starts = [{'kind': k, 'channel': ch, 'r0': r0,
               'dir': [float(v) for v in d]}
              for k, ch, r0, d in seeds]
    dw = np.asarray(dense_worst_pt, dtype=float)
    starts.append({'kind': 'added:dense_worst',
                   'channel': 'dec',
                   'r0': float(np.linalg.norm(dw)),
                   'dir': (dw / np.linalg.norm(dw)).tolist()})
    return starts


def run_gapmap(builder, beta, starts, gf=None,
               thr=None):
    """Polish every start; re-read
    endpoints at both h + audit4.
    Bottoms are Type-I endpoints, and —
    when thr is given (A-669-3) —
    significant ones."""
    if gf is None:
        gf = builder.metric_factory(beta)
    records = []
    for st in starts:
        rec = polish(gf, st['channel'], st['r0'],
                     np.asarray(st['dir'], dtype=float))
        rec['kind'] = st['kind']
        pt = np.asarray(rec['polished_point'], dtype=float)
        ends = {}
        scale = None
        for h in (0.0375, 0.01875):
            pr = point_read(gf, pt, h, audit4_h=(h == 0.0375))
            ends[f'h{h}'] = {
                k: pr[k] for k in
                ('nec', 'wec', 'sec', 'dec', 'typeI',
                 'sampled_nec')}
            if h == 0.0375:
                ends[f'h{h}']['a4'] = pr['a4']
                scale = float(np.max(np.abs(pr['That'])))
        rec['endpoint_reads'] = ends
        rec['endpoint_scale'] = scale
        rec['endpoint_significant'] = bool(
            thr is not None and scale > thr)
        rec['endpoint_typeI'] = bool(
            ends['h0.0375']['typeI']
            and ends['h0.01875']['typeI'])
        rec['endpoint_value_min_h'] = min(
            ends['h0.0375'][st['channel']],
            ends['h0.01875'][st['channel']])
        records.append(rec)
        print(f"  [gapmap] {st['kind']} {st['channel']} "
              f"r0={st['r0']:.3f} -> "
              f"{rec['polished_value']:+.6e} "
              f"(TI={rec['endpoint_typeI']}, "
              f"sig={rec['endpoint_significant']})",
              flush=True)
    bottoms = [r for r in records
               if r['endpoint_typeI']
               and (thr is None or r['endpoint_significant'])]
    bottoms.sort(key=lambda r: r['endpoint_value_min_h'])
    nonsig = [r for r in records
              if r['endpoint_typeI']
              and thr is not None
              and not r['endpoint_significant']]
    named = bottoms[:10]
    reserves = bottoms[10:]
    return {'starts': records,
            'named_bottoms': [
                {'rank': i + 1, 'kind': r['kind'],
                 'channel': r['channel'],
                 'value_min_h': r['endpoint_value_min_h'],
                 'polished_r': r['polished_r'],
                 'polished_point': r['polished_point'],
                 'endpoint_reads': r['endpoint_reads']}
                for i, r in enumerate(named)],
            'reserves': [
                {'kind': r['kind'], 'channel': r['channel'],
                 'value_min_h': r['endpoint_value_min_h'],
                 'polished_r': r['polished_r']}
                for r in reserves],
            'nonsig_typeI_endpoints': [
                {'kind': r['kind'], 'channel': r['channel'],
                 'value_min_h': r['endpoint_value_min_h'],
                 'polished_r': r['polished_r'],
                 'endpoint_scale': r['endpoint_scale']}
                for r in nonsig],
            'map_bottom': (float(bottoms[0]
                                 ['endpoint_value_min_h'])
                           if bottoms else None)}
