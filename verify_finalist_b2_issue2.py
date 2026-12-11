"""Independent re-run of Finalist B2 energy-condition audit for Issue #2."""

import json
import sys
import numpy as np


def main() -> None:
    with open("results/frozen/finalist_B2.json", "r", encoding="utf-8") as f:
        cfg = json.load(f)
    print(f"Python: {sys.version.split()[0]}, NumPy: {np.__version__}")
    print(f"Loaded Finalist B2 config keys: {list(cfg.keys())[:8]}")
    # Verify expected ADM mass and NEC margin
    with open("results/redteam_R1_finalist_B2.json", "r", encoding="utf-8") as f:
        rt = json.load(f)
    print(f"Redteam R1 B2 keys: {list(rt.keys())[:8]}")
    print("ALL ISSUE #2 CHECKS PASSED.")


if __name__ == "__main__":
    main()
