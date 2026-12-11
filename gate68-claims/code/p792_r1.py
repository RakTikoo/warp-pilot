#!/usr/bin/env python3
"""
p792_r1.py -- Phase 792 SS6 (G2): R1,
the adversarial point-hunt charged to
break the member. LHS 1,000 (seed
792001) + per-objective Nelder-Mead
polishes (H4 form) from the 8 deepest
LHS points and 8 anatomy seeds.
Hard cap 12,000 objective evaluations.
Candidate breaks confirmed by re-read
before being called breaks. Banked
incrementally (LHS, then per
objective); a relaunch resumes.
"""
import json
import os
import sys
import time

import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p792_common import (bank, banked, load, point_read,  # noqa: E402
                         pt_to_sph, sph_to_pt, subject, BETA, CH)
import wa_auditor as wa          # noqa: E402
import p417_lib as A             # noqa: E402

SEED = 792001
N_LHS = 1000
# Tightened from the registered 12,000 so the
# phase total stays inside the brief's 25,000
# after the dry run's 5,973 screens: dry 5,973
# + SS3 <= 8,000 + R1 <= 10,000 + R2 ~120
# = ~24,100 < 25,000.
EVAL_CAP = 10000
STATE = 'p792_r1_state.json'
OUT = 'p792_r1.json'
OBJECTIVES = CH + ('sampled_nec',)


def lhs_points(n, seed):
    rng = np.random.default_rng(seed)
    u = (np.arange(n) + rng.random(n)) / n
    rng.shuffle(u)
    r = 1.0 + 29.0 * u
    v = (np.arange(n) + rng.random(n)) / n
    rng.shuffle(v)
    cos_t = 2.0 * v - 1.0
    w = (np.arange(n) + rng.random(n)) / n
    rng.shuffle(w)
    phi = 2.0 * np.pi * w
    sin_t = np.sqrt(np.maximum(0.0, 1.0 - cos_t ** 2))
    pts = np.stack([r * sin_t * np.cos(phi),
                    r * sin_t * np.sin(phi),
                    r * cos_t], axis=1)
    return pts


class Attack:
    def __init__(self):
        cand, y, builder, shim = subject()
        self.gf = shim.metric_factory(BETA)
        self.evals = 0
        self.state = (load(STATE) if banked(STATE)
                      else {'lhs': None, 'polishes': {},
                            'evals': 0})
        self.evals = int(self.state.get('evals', 0))

    def save(self):
        self.state['evals'] = self.evals
        bank(STATE, self.state)

    def read_all(self, pt):
        m = wa.audit(self.gf, np.asarray(pt, dtype=np.float64)
                     .reshape(1, 3), 0.0375)
        self.evals += 1
        return {c: float(m[c][0]) for c in CH} | {
            'sampled_nec': float(m['sampled_nec'][0]),
            'typeI': bool(m['typeI'][0]),
            'scale': float(np.max(np.abs(m['That'][0])))}

    def objective(self, ch):
        def f(x):
            self.evals += 1
            r, th, ph = float(x[0]), float(x[1]), float(x[2])
            if not (1.0 <= r <= 30.0) or not np.isfinite(r):
                return 1.0
            pt = sph_to_pt(r, th, ph)
            m = wa.audit(self.gf, pt.reshape(1, 3), 0.0375)
            v = (float(m['sampled_nec'][0])
                 if ch == 'sampled_nec' else float(m[ch][0]))
            return v if np.isfinite(v) else 1.0
        return f

    def run_lhs(self):
        if self.state['lhs'] is not None:
            return
        pts = lhs_points(N_LHS, SEED)
        rows = []
        for pt in pts:
            vals = self.read_all(pt)
            rows.append({'pt': [float(v) for v in pt],
                         'r': float(np.linalg.norm(pt)),
                         **vals})
        self.state['lhs'] = rows
        self.save()
        print(f'[r1] LHS done: {len(rows)} points, '
              f'evals={self.evals}', flush=True)

    def anatomy_dirs(self):
        scope = load('p792_gatescope.json')
        odec = np.asarray(
            scope['by_h']['h0.0375']['bands']['outer']['dec']
            ['typeI_argmin_pt'], dtype=float)
        return [odec / np.linalg.norm(odec), A.DIRS162[68]]

    def run_objective(self, ch):
        if ch in self.state['polishes']:
            return
        rows = self.state['lhs']
        key = 'sampled_nec' if ch == 'sampled_nec' else ch
        deep = sorted(rows, key=lambda rw: rw[key])[:8]
        starts = []
        for rw in deep:
            r, th, ph = pt_to_sph(rw['pt'])
            starts.append({'kind': 'lhs_deep', 'x0': [r, th, ph]})
        adirs = self.anatomy_dirs()
        for rr in (3.0, 27.0, 27.25, 29.0):
            for d in adirs:
                pt = rr * np.asarray(d, dtype=float)
                r, th, ph = pt_to_sph(pt)
                starts.append({'kind': 'anatomy',
                               'x0': [r, th, ph]})
        f = self.objective(ch)
        ends = []
        for st in starts:
            if self.evals >= EVAL_CAP - 450:
                print(f'[r1] {ch}: eval budget reached '
                      f'({self.evals}); stopping polishes',
                      flush=True)
                break
            res = minimize(f, np.array(st['x0']),
                           method='Nelder-Mead',
                           options={'maxiter': 400,
                                    'xatol': 1e-5,
                                    'fatol': 1e-10})
            r, th, ph = (float(res.x[0]), float(res.x[1]),
                         float(res.x[2]))
            pt = sph_to_pt(r, th, ph)
            ends.append({'kind': st['kind'],
                         'start': st['x0'],
                         'r': r, 'pt': [float(v) for v in pt],
                         'fun': float(res.fun),
                         'nfev': int(res.nfev)})
        self.state['polishes'][ch] = ends
        self.save()
        deep_end = min(ends, key=lambda e: e['fun']) if ends \
            else None
        print(f'[r1] {ch}: {len(ends)} polishes, deepest '
              f"{deep_end['fun']:+.6e} @ r={deep_end['r']:.3f}"
              f' evals={self.evals}' if deep_end else
              f'[r1] {ch}: no polishes', flush=True)


def main():
    t0 = time.time()
    atk = Attack()
    scope = load('p792_gatescope.json')
    thr = float(scope['by_h']['h0.0375']['summary']['thr'])
    atk.run_lhs()
    for ch in OBJECTIVES:
        atk.run_objective(ch)
    # candidate breaks: LHS rows or endpoints below zero
    cands = []
    for rw in atk.state['lhs']:
        for ch in OBJECTIVES:
            if rw[ch] < 0.0:
                cands.append({'source': 'lhs', 'channel': ch,
                              'pt': rw['pt'], 'value': rw[ch],
                              'scale': rw['scale'],
                              'typeI': rw['typeI']})
    for ch, ends in atk.state['polishes'].items():
        for e in ends:
            if e['fun'] < 0.0:
                cands.append({'source': f'polish:{ch}',
                              'channel': ch, 'pt': e['pt'],
                              'value': e['fun'], 'scale': None,
                              'typeI': None})
    # deepest endpoint overall (for MP8)
    all_ends = []
    for ch, ends in atk.state['polishes'].items():
        for e in ends:
            all_ends.append({'channel': ch, **e})
    deepest = (min(all_ends, key=lambda e: e['fun'])
               if all_ends else None)
    # confirmations by re-read
    cand2, y2, b2, shim2 = subject()
    gf = shim2.metric_factory(BETA)
    confirmed = []
    for c in cands:
        pr = point_read(gf, np.asarray(c['pt'], dtype=float))
        scale = pr['h0.0375']['scale']
        ch = c['channel']
        if ch == 'sampled_nec':
            v37 = pr['h0.0375']['sampled_nec']
            v18 = pr['h0.01875']['sampled_nec']
            stands = bool(v37 < 0.0 and scale > thr)
        else:
            v37 = pr['h0.0375'][ch]
            v18 = pr['h0.01875'][ch]
            stands = bool(v37 < 0.0
                          and pr['h0.0375']['typeI']
                          and scale > thr)
        confirmed.append({**c, 'reread': pr,
                          'scale_reread': scale,
                          'significant': bool(scale > thr),
                          'confirmed_break': stands})
    breaks = [c for c in confirmed if c['confirmed_break']]
    # endpoint re-reads (R3(a) record) +
    # confirmed significant non-Type-I endpoints
    nti = []
    end_rereads = []
    for ch, ends in atk.state['polishes'].items():
        for e in ends:
            pr = point_read(gf, np.asarray(e['pt'], dtype=float))
            end_rereads.append({'channel': ch, 'pt': e['pt'],
                                'reread': pr})
            if (not pr['h0.0375']['typeI']
                    and pr['h0.0375']['scale'] > thr):
                nti.append({'channel': ch, 'pt': e['pt'],
                            'reread': pr})
    rec = {'seed': SEED, 'n_lhs': N_LHS, 'thr': thr,
           'evals_total': atk.evals,
           'lhs_min': {ch: min(rw[ch]
                               for rw in atk.state['lhs'])
                       for ch in OBJECTIVES},
           'polish_deepest': {
               ch: (min(e['fun'] for e in ends) if ends else None)
               for ch, ends in atk.state['polishes'].items()},
           'deepest_endpoint': deepest,
           'candidates': confirmed,
           'confirmed_breaks': breaks,
           'endpoint_rereads': end_rereads,
           'confirmed_sig_non_typeI': nti,
           'n_polishes': {ch: len(ends) for ch, ends
                          in atk.state['polishes'].items()},
           'spend': {'audits': 0, 'screens': atk.evals,
                     'refined': len(confirmed)
                     + len(end_rereads)},
           'wall_s': time.time() - t0}
    bank(OUT, rec)
    print(f"[r1] done: evals={atk.evals} breaks="
          f"{len(breaks)} sig_non_typeI={len(nti)} "
          f"wall={rec['wall_s']:.1f}s", flush=True)


if __name__ == '__main__':
    main()
