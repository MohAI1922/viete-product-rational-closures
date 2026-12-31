"""Exact symbolic & 50-digit numerical verification for:
Closing Viete's Product: Sharp Rational Bounds for sin(t)/t and pi Without Calculus (Muhammad M. El-Sayed, 2026).
"""
import sympy as sp

def verify():
    c = sp.Symbol("c")
    closures = [
        ("L0", 3*(1+c), 5+c, 6*c*(1-c)**2*(c+2)),
        ("U0", 2+c, sp.Integer(3), -3*(1-c)**2),
        ("L1", 3*(1+c)*(4+c), 19+11*c, 6*c*(1-c)**3*(11*c+16)),
        ("U1", 9+6*c, 14+c, -6*(1-c)**3*(2*c+7)),
        ("L2", 15*(1+c)*(5+2*c), 118+89*c+3*c**2, 60*c*(1-c)**4*(6*c**2+39*c+40)),
        ("U2", 51+48*c+6*c**2, 80+25*c, -60*(1-c)**4*(5*c+12)),
        ("L3", 15*(1+c)*(37+24*c+2*c**2), 872+881*c+137*c**2, 120*c*(1-c)**5*(137*c**2+666*c+592)),
        ("U3", 135+150*c+30*c**2, 212+101*c+2*c**2, -60*(1-c)**5*(4*c**2+36*c+53)),
    ]
    for name, P, Q, expected_N in closures:
        assert sp.simplify((P / Q).subs(c, 1) - 1) == 0
        N = sp.expand(c * P * Q.subs(c, 2*c**2 - 1) - P.subs(c, 2*c**2 - 1) * Q)
        assert sp.expand(N - expected_N) == 0, f"Mismatch on {name}"
        print(f"[PASS] {name}: exact one-line Viète defect factorization verified.")

    # 50-digit verification of Table 1 for N=5 and N=10
    pi50 = sp.N(sp.pi, 55)
    for N_steps in (5, 10):
        V = sp.Integer(1)
        for k in range(1, N_steps + 1):
            V *= sp.cos(sp.pi / (2**(k + 1)))
        cN = sp.cos(sp.pi / (2**(N_steps + 1)))
        L3 = (15*(1+cN)*(37+24*cN+2*cN**2)) / (872+881*cN+137*cN**2)
        U3 = (135+150*cN+30*cN**2) / (212+101*cN+2*cN**2)
        lo = sp.N(2 / (V * U3), 55)
        hi = sp.N(2 / (V * L3), 55)
        assert lo < pi50 < hi
        err_lo = float(pi50 - lo)
        err_hi = float(hi - pi50)
        print(f"[PASS] Table 1 (N={N_steps:2d}, Level 3): lower err = {err_lo:.2e}, upper err = {err_hi:.2e}")
    print("ALL VIETE RATIONAL CLOSURE CHECKS PASSED.")

if __name__ == "__main__":
    verify()
