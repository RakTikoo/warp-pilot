#!/usr/bin/env python3
"""
p792_dense.py -- Phase 792 SS2: the
dense continuum read (p664_dense) on
the rotating factory over the
candidate's win, reg_margin = the
member's banked set worst (J-792-2).
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p792_common import bank, banked, subject, BETA  # noqa: E402
import p664_dense as D           # noqa: E402

if banked('p792_dense.json'):
    print('[p792-dense] already banked', flush=True)
    sys.exit(0)
t0 = time.time()
cand, y, builder, shim = subject()
rec = D.dense_read(shim, BETA,
                   reg_margin=1.8277521018470714e-07,
                   win=(0.8656185899326059, 27.5))
rec['spend'] = {'audits': 4, 'screens': 0, 'refined': 0}
rec['wall_s'] = time.time() - t0
bank('p792_dense.json', rec)
print(f"[p792-dense] classification="
      f"{rec['classification']} dense_worst="
      f"{rec['dense_worst']:+.17e} worst_pt="
      f"{rec['worst_point']} wall={rec['wall_s']:.1f}s",
      flush=True)
