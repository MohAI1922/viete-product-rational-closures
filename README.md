# Closing Viète's Product: Sharp Rational Bounds for $\frac{\sin t}{t}$ and $\pi$ Without Calculus

**Author:** Mohamed Mahmoud Mohamed Elsayed (*Muhammad M. El-Sayed*) · Asyut STEM School, Egypt  
**Status:** Submitted to *The Mathematical Gazette* (Dec 2026) · **[Full Manuscript (PDF)](PAPER_Closing_Viete_Product_Rational_Bounds.pdf)** · **[Academic Portfolio](https://mohai1922.github.io)**

## Main Results
- **Pure-Algebra Viète Telescoping Principle:** Any global bound $L_k(\cos t) < \frac{\sin t}{t} < U_k(\cos t)$ on all of $(0, \pi)$ follows in one step from the sign of the polynomial numerator of $D_F(c) = cF(c) - F(2c^2 - 1)$ on $(0, 1)$.
- **Four-Level Two-Sided Rational Ladder ($O(t^4)$ through $O(t^{10})$):** All eight global inequalities collapse to one-line polynomial factorizations with strictly positive integer coefficients.
- **Accelerating Viète's 1593 $\pi$ Formula:** Level 3 upgrades 5 nested square roots from 3 digits to **19 guaranteed digits**, and 10 square roots from 6 digits to **34 guaranteed digits** (50-digit verified).

## Reproducible Verification
```bash
python verify_viete_closures.py
```
