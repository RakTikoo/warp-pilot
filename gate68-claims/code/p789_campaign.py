#!/usr/bin/env python3
"""p789_campaign.py -- Phase 789's polish
campaign (registration E-789-7): 765's
registered coordinate sweep over
z = (y[0..29], w), eps = 1e-3 * 2^w, at gate
scope with rotation on. Every screen
evaluation is banked at evaluation time
(fsync) to the round's jsonl; a relaunched
round replays its banked rows (the i-th
request is served from banked row i, the
requested z asserted bit-equal) and spends
only the remaining evaluations. Campaign
state is banked after every round.
Usage: p789_campaign.py
"""
import json
import os
import sys
import time

import numpy as np

WP = '/home/hatch/workspace/warp-pilot'
sys.path.insert(0, f'{WP}/phase789/work')
import p789_lib as L          # noqa: E402

DTYPE = np.float64
RES = L.RES
MAX_ROUNDS = 5
CAMPAIGN_WALL_CAP_S = 48 * 3600

Y_ORDER = [29, 0, 28, 1, 27, 2, 26, 3, 25, 4, 24, 5,
           23, 6, 22, 7, 21, 8, 20, 9, 19, 10, 18, 11,
           17, 12, 16, 13, 15, 14]
COORD_NAME = {30: 'eps'}
for _i in range(30):
    COORD_NAME[_i] = f'y{_i}'
C0_REL = 0.01 * abs(float(L.Y_SUBJ[0]))


def dump(path, obj):
    L.dump(path, obj)


def zkey(z):
    return L.canonical({'z': [float(v)
                              for v in np.asarray(z, DTYPE)]})


# ---- carriage pool ---------------------------------------------------
def pool_quotes():
    """All deciding quotes banked in this phase, in
    bank order: seed, ladder, round quotes."""
    out = []
    q = L.banked('p789_quote_seed.json')
    if q is not None:
        out.append(('seed', q))
    for eps in (2e-3, 5e-3, 1e-2):
        tag = f'{eps:.0e}'.replace('-', 'm')
        q = L.banked(f'p789_ladder_eps{tag}.json')
        if q is not None:
            out.append((f'ladder{tag}', q))
    r = 1
    while True:
        q = L.banked(f'p789_quote_round{r}.json')
        if q is None:
            break
        out.append((f'round{r}', q))
        r += 1
    return out


def carried_of(pool):
    """E-789-8 carriage: defended first by (eps desc,
    Tier M desc, bank order); else by (BAD asc,
    Tier M desc), flagged."""
    defended = [(i, tag, q) for i, (tag, q)
                in enumerate(pool) if q['defended']]
    if defended:
        defended.sort(key=lambda t: (-t[2]['eps'],
                                     -t[2]['tier_M'], t[0]))
        i, tag, q = defended[0]
        return {'tag': tag, 'quote': q, 'defended': True}
    ranked = sorted(enumerate(pool),
                    key=lambda t: (t[1][1]['bad'],
                                   -t[1][1]['tier_M'], t[0]))
    i, (tag, q) = ranked[0]
    return {'tag': tag, 'quote': q, 'defended': False}


# ---- evaluation bank (replay) ---------------------------------------
class EvalBank:
    def __init__(self, round_no):
        self.path = os.path.join(
            RES, f'p789_round{round_no}.jsonl')
        self.rows = []
        if os.path.exists(self.path):
            with open(self.path) as f:
                self.rows = [json.loads(line)
                             for line in f if line.strip()]
        self.idx = 0
        self.fh = open(self.path, 'a')

    def request(self, z, coord, kind):
        z = np.asarray(z, dtype=DTYPE)
        if self.idx < len(self.rows):
            row = self.rows[self.idx]
            banked_z = np.asarray(row['z'], dtype=DTYPE)
            assert np.array_equal(banked_z, z), \
                f'replay mismatch at row {self.idx}: ' \
                f'{banked_z} vs {z}'
            self.idx += 1
            return row['score'], row['parts']
        score, parts = L.screen_eval(z)
        row = {'i': self.idx, 'z': [float(v) for v in z],
               'coord': coord, 'kind': kind,
               'score': score, 'parts': parts}
        self.fh.write(json.dumps(
            row, sort_keys=True, default=str) + '\n')
        self.fh.flush()
        os.fsync(self.fh.fileno())
        self.rows.append(row)
        self.idx += 1
        return score, parts

    def close(self):
        self.fh.close()


# ---- the sweep --------------------------------------------------------
def coord_sweep(bank, st, ci, h1, cap=6):
    """765's probe pattern at one coordinate:
    +/- h1, move on strict improvement and
    continue at h1; else +/- h2 = h1/4 likewise.
    Returns evaluations spent at this coordinate."""
    used = 0
    name = COORD_NAME[ci]
    for step in (h1, h1 / 4.0):
        if used >= cap:
            break
        results = {}
        for sgn in (1.0, -1.0):
            if used >= cap:
                break
            z2 = st['z'].copy()
            z2[ci] = z2[ci] + sgn * step
            sc, _ = bank.request(z2, name,
                                 f'step{step:g}')
            used += 1
            results[sgn] = (sc, z2)
        cands = [(sc, sgn) for sgn, (sc, _)
                 in results.items() if sc > st['score']]
        if not cands:
            continue
        sc_best, sgn_best = max(cands)
        st['z'] = results[sgn_best][1]
        st['score'] = sc_best
        while used < cap:
            z2 = st['z'].copy()
            z2[ci] = z2[ci] + sgn_best * step
            sc, _ = bank.request(z2, name, 'cont')
            used += 1
            if sc > st['score']:
                st['z'] = z2
                st['score'] = sc
            else:
                break
        break
    return used


def coord_y0(bank, st):
    """y0 = c_0 stands apart (E-789-7): +/- h1
    and +/- h2 absolute AND one relative pair
    at +/- 1% of |c_0|, greedy moves on strict
    improvement, NO continuation, cap 6."""
    used = 0
    for delta in (1.0, -1.0, 0.25, -0.25,
                  C0_REL, -C0_REL):
        if used >= 6:
            break
        z2 = st['z'].copy()
        z2[0] = z2[0] + delta
        sc, _ = bank.request(z2, 'y0',
                             f'delta{delta:g}')
        used += 1
        if sc > st['score']:
            st['z'] = z2
            st['score'] = sc
    return used


def run_round(round_no, seed_z):
    bank = EvalBank(round_no)
    st = {'z': np.asarray(seed_z, dtype=DTYPE).copy(),
          'score': None}
    sc, _ = bank.request(st['z'], 'seed', 'row0')
    st['score'] = sc
    if not np.isfinite(sc) or sc <= L.FAIL / 2:
        bank.close()
        raise RuntimeError(f'round {round_no}: seed '
                           'screen FAIL')
    order = [30] + (Y_ORDER if round_no % 2 == 1
                    else list(reversed(Y_ORDER)))
    evals_by_coord = {}
    for ci in order:
        if ci == 0:
            used = coord_y0(bank, st)
        elif ci == 30:
            used = coord_sweep(bank, st, ci, 1.0)
        else:
            used = coord_sweep(bank, st, ci, 1.0)
        evals_by_coord[COORD_NAME[ci]] = used
    n_rows = bank.idx
    bank.close()
    movement = {}
    for ci in range(31):
        nm = COORD_NAME[ci]
        movement[nm] = {
            'evals': int(evals_by_coord.get(nm, 0)),
            'moved': bool(st['z'][ci] != seed_z[ci]),
            'displacement': float(st['z'][ci] - seed_z[ci])}
    return {'best_z': st['z'], 'best_score': st['score'],
            'movement': movement, 'n_screen_rows': n_rows}


# ---- campaign state ---------------------------------------------------
STATE = os.path.join(RES, 'p789_campaign_state.json')
state = L.banked('p789_campaign_state.json') or {
    'start_unix': time.time(), 'rounds': [],
    'strikes': {}, 'stop_reason': None}
prev_sig = None
prev_z = None
seed_quote = L.banked('p789_quote_seed.json')
assert seed_quote is not None, 'EC seed quote missing'
prev_sig = L.signature_of(seed_quote)
prev_z = np.asarray(seed_quote['z'], dtype=DTYPE)
for rrec in state['rounds']:
    prev_sig = rrec['signature']
    prev_z = np.asarray(rrec['best_z'], dtype=DTYPE)

ec_b = L.banked('p789_ec_b.json')
assert ec_b is not None and ec_b['pass'], \
    'EC-789(b) has not passed; campaign must not run'

while state['stop_reason'] is None:
    round_no = len(state['rounds']) + 1
    if round_no > MAX_ROUNDS:
        state['stop_reason'] = 'ROUNDS_DONE'
        break
    if time.time() - state['start_unix'] \
            > CAMPAIGN_WALL_CAP_S:
        state['stop_reason'] = 'FAILS_BY_CAP_WALL'
        break
    pool = pool_quotes()
    carried = carried_of(pool)
    if round_no > 1:
        seed_z = np.asarray(carried['quote']['z'],
                            dtype=DTYPE)
        seed_from_tag = carried['tag']
    else:
        seed_z = np.asarray(seed_quote['z'], dtype=DTYPE)
        seed_from_tag = 'seed'
    try:
        out = run_round(round_no, seed_z)
    except Exception as e:
        strikes = state['strikes']
        key = str(round_no)
        strikes[key] = strikes.get(key, 0) + 1
        dump(STATE, state)
        if strikes[key] >= 2:
            state['stop_reason'] = 'MACHINERY'
            dump(STATE, state)
        print(f'[campaign] round {round_no} raised '
              f'({type(e).__name__}: {e}); strike '
              f"{strikes[key]}", flush=True)
        if state['stop_reason'] is not None:
            break
        continue
    best_z = out['best_z']
    # deciding quote for the round best (reuse if banked)
    pool = pool_quotes()
    quote = None
    for tag, q in pool:
        if zkey(q['z']) == zkey(best_z):
            quote = q
            quote_tag = tag
            break
    if quote is None:
        quote = L.quote_record(best_z)
        quote['tag'] = f'round{round_no}'
        dump(os.path.join(
            RES, f'p789_quote_round{round_no}.json'), quote)
        quote_tag = f'round{round_no}'
    sig = L.signature_of(quote)
    plateau = L.signatures_equal(sig, prev_sig) \
        or np.array_equal(best_z, prev_z)
    pool = pool_quotes()
    carried = carried_of(pool)
    rrec = {
        'round': round_no,
        'seed_z': [float(v) for v in seed_z],
        'seed_from': seed_from_tag,
        'best_z': [float(v) for v in best_z],
        'best_eps': L.eps_of_w(float(best_z[30])),
        'best_screen_score': out['best_score'],
        'n_screen_rows': out['n_screen_rows'],
        'quote_tag': quote_tag,
        'quote': {'tier_M': quote['tier_M'],
                  'bad': quote['bad'],
                  'pareto': quote['pareto'],
                  'eps': quote['eps'],
                  'defended': quote['defended'],
                  'sec_slice': quote['sec_slice']},
        'signature': sig,
        'movement': out['movement'],
        'carried_after': {'tag': carried['tag'],
                          'defended': carried['defended'],
                          'eps': carried['quote']['eps'],
                          'tier_M': carried['quote']
                          ['tier_M'],
                          'bad': carried['quote']['bad']},
        'plateau': bool(plateau)}
    state['rounds'].append(rrec)
    dump(STATE, state)
    print(f"[campaign] round {round_no} done: "
          f"eps={rrec['best_eps']:.3e} "
          f"tier_M={quote['tier_M']:.6e} "
          f"bad={quote['bad']} "
          f"defended={quote['defended']} "
          f"plateau={plateau} rows={out['n_screen_rows']}",
          flush=True)
    prev_sig = sig
    prev_z = best_z
    if plateau:
        state['stop_reason'] = 'PLATEAU'
        dump(STATE, state)
        break

pool = pool_quotes()
carried = carried_of(pool)
summary = {
    'stop_reason': state['stop_reason'],
    'n_rounds': len(state['rounds']),
    'rounds': [{'round': r['round'],
                'best_eps': r['best_eps'],
                'quote': r['quote'],
                'plateau': r['plateau'],
                'carried_after': r['carried_after']}
               for r in state['rounds']],
    'carried': {'tag': carried['tag'],
                'defended': carried['defended'],
                'eps': carried['quote']['eps'],
                'tier_M': carried['quote']['tier_M'],
                'bad': carried['quote']['bad'],
                'z': carried['quote']['z']},
    'quotes_table': [
        {'tag': tag, 'eps': q['eps'],
         'tier_M': q['tier_M'], 'bad': q['bad'],
         'defended': q['defended'],
         'sec_slice': q['sec_slice']}
        for tag, q in pool]}
dump(os.path.join(RES, 'p789_campaign.json'), summary)
print(f"[campaign] STOP {state['stop_reason']}; carried "
      f"{carried['tag']} defended={carried['defended']} "
      f"eps={carried['quote']['eps']:.3e}", flush=True)
print('P789 CAMPAIGN DONE', flush=True)
