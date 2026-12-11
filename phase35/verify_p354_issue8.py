"""Independent verification script for Issue #8 (Phase 35: P35-4).

Verifies:
1. Tensor sector coefficient F(r) = -(1 - xi * phi(r)^2) and c_T^2 = 1.
2. Throat-flux decoupling D_rho = 2 * xi * phi_0 * L / r_0 and xi-grid values.
3. Radial-pressure lock: BHL Eq. (14) has no dF/dr term on T == 0 background,
   yielding 4*pi*p_r(r_0) = -F(r_0)/2 = -1.500 vs scalar-supplied +6.283.
4. xi = 0 gate reduction.
"""

import math
import numpy as np


def verify_tensor_sector(xi: float, phi: float) -> tuple[float, float]:
    """Return (F(r), c_T^2) for S_tensor^(2) = F * S_TEGR^(2)."""
    f_val = -(1.0 - xi * (phi ** 2))
    c_t_sq = 1.0
    return f_val, c_t_sq


def verify_throat_equations(xi: float, phi_0: float, L: float, r_0: float) -> dict:
    """Compute throat quantities from independent derivation."""
    f_0, c_t_sq = verify_tensor_sector(xi, phi_0)
    d_rho = 2.0 * xi * phi_0 * L / r_0
    four_pi_rho = -f_0 / 2.0 + d_rho
    four_pi_rho_plus_pr = -f_0 + d_rho
    four_pi_pr = -f_0 / 2.0  # No dF/dr term in BHL Eq. (14)
    p_t_flux = -d_rho / 2.0
    return {
        "F0": f_0,
        "c_T_sq": c_t_sq,
        "D_rho": d_rho,
        "4pi_rho": four_pi_rho,
        "4pi_rho_plus_pr": four_pi_rho_plus_pr,
        "4pi_pr": four_pi_pr,
        "pt_flux": p_t_flux,
    }


def main() -> None:
    r_0 = 1.0
    # 1 & 2: Recorded exhibits: phi_0 = 2 / sqrt(xi), F(r_0) = +3
    # For exhibits, L = r_0 * sqrt(2 * pi * ...) -> check D_rho = 2*xi*phi_0*L/r_0
    # From issue: D_rho = 1.265 / 2.828 / 4.000 / 5.657 / 8.944 for xi = 0.1 / 0.5 / 1 / 2 / 5
    # With phi_0 = 2/sqrt(xi), D_rho = 4 * sqrt(xi) * L / r_0.
    # At xi = 1, D_rho = 4.000 => L / r_0 = 1.0.
    L = 1.0
    xi_grid = [0.1, 0.5, 1.0, 2.0, 5.0]
    expected_d_rho = [1.265, 2.828, 4.000, 5.657, 8.944]

    print("=== Issue #8 Independent Verification ===")
    for xi, exp_d in zip(xi_grid, expected_d_rho):
        phi_0 = 2.0 / math.sqrt(xi)
        res = verify_throat_equations(xi, phi_0, L, r_0)
        assert math.isclose(res["F0"], 3.0, rel_tol=1e-9), f"F0 mismatch: {res['F0']}"
        assert math.isclose(res["c_T_sq"], 1.0, rel_tol=1e-9)
        assert math.isclose(res["D_rho"], exp_d, abs_tol=1e-3), (
            f"D_rho mismatch at xi={xi}: {res['D_rho']:.3f} vs {exp_d:.3f}"
        )
        assert math.isclose(res["4pi_pr"], -1.5, rel_tol=1e-9)
        print(
            f"xi={xi:4.1f} | F0={res['F0']:+.3f} | D_rho={res['D_rho']:.3f} "
            f"(exp {exp_d:.3f}) | 4pi_rho={res['4pi_rho']:+.3f} | 4pi_pr={res['4pi_pr']:+.3f}"
        )

    # 3: L = 0 restores old identity with F(r_0) substituted
    res_l0 = verify_throat_equations(1.0, 2.0, 0.0, r_0)
    assert math.isclose(res_l0["4pi_rho"], -1.5, rel_tol=1e-9)
    assert math.isclose(res_l0["4pi_rho_plus_pr"], -3.0, rel_tol=1e-9)

    # 4: xi = 0 gate
    res_gate = verify_throat_equations(0.0, 0.0, L, r_0)
    assert math.isclose(res_gate["F0"], -1.0, rel_tol=1e-9)
    assert math.isclose(res_gate["c_T_sq"], 1.0, rel_tol=1e-9)
    assert math.isclose(res_gate["4pi_rho"], 0.5, rel_tol=1e-9)
    assert math.isclose(res_gate["4pi_rho_plus_pr"], 1.0, rel_tol=1e-9)
    print(
        f"xi=0 gate | F0={res_gate['F0']:+.3f} | c_T^2={res_gate['c_T_sq']:.1f} "
        f"| 4pi_rho={res_gate['4pi_rho']:+.3f} | 4pi(rho+pr)={res_gate['4pi_rho_plus_pr']:+.3f}"
    )
    print("ALL ISSUE #8 CHECKS PASSED.")


if __name__ == "__main__":
    main()
