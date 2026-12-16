# numerical-methods-from-scratch
Implementation of numerical methods - root finding: Bisection, False-position, Newton-Raphson; numerical integration (Trapezoid, Simpson's 1/3 &amp; 3/8); Lagrange's Interpolation with user-set error tolerance
# Numerical Methods from Scratch

From-scratch Python implementations of core numerical analysis algorithms using NumPy and Matplotlib, featuring configurable error tolerances and graphical visualization.

## Implemented Methods

* **Root Finding (`root_finding/`)**
  * `bisection.py` — Bisection method with iteration table and root plot
  * `newton_raphson.py` — Newton-Raphson method using analytical derivatives
  * `regula_falsi.py` — Regula-Falsi (False-Position) bracketing method
* **Interpolation (`interpolation/`)**
  * `lagrange_interpolation.py` — Lagrange polynomial interpolation with data-point plotting
* **Numerical Integration (`numerical_integration/`)**
  * `numerical_integration.py` — Trapezoidal Rule, Simpson's 1/3 Rule, and Simpson's 3/8 Rule

## Setup & Usage

```bash
pip install -r requirements.txt
python root_finding/newton_raphson.py
