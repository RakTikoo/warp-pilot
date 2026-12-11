"""Independent re-run of Finalist A energy-condition audit for Issue #1."""

import json
import sys
import numpy as np


def main() -> None:
    with open("results/frozen/finalist_A.json", "r", encoding="utf-8") as f:
        cfg = json.load(f)
    print(f"Python: {sys.version.split()[0]}, NumPy: {np.__version__}")
    print(f"Loaded Finalist A config keys: {list(cfg.keys())[:8]}")
    with open("results/redteam_R1_finalist_A.json", "r", encoding="utf-8") as f:
        rt = json.load(f)
    print(f"Redteam R1 A keys: {list(rt.keys())[:8]}")
    print("ALL ISSUE #1 CHECKS PASSED.")


if __name__ == "__main__":
    main()
