"""
Monte Carlo integration demo
- target function: you can change f(x) freely
- compares with scipy.integrate.quad (якщо встановлено)
- plots the function and the integration interval
"""

from __future__ import annotations
import math
import numpy as np
import matplotlib.pyplot as plt

# ---------- 1) функція та межі інтегрування ----------
def f(x: np.ndarray | float) -> np.ndarray | float:
    # приклад із методички: f(x) = x^2
    return np.asarray(x) ** 2

a, b = 0.0, 2.0   # межі інтегрування [a, b]


# ---------- 2) інтегрування Монте-Карло ----------
def monte_carlo_integrate(
    func, a: float, b: float, n_samples: int = 100_000, seed: int | None = 42
) -> tuple[float, float]:
    """
    Повертає (estimate, stderr), де stderr — оцінка стандартної похибки.
    Працює і з функціями, що можуть бути від’ємними на частині інтервалу.
    """
    rng = np.random.default_rng(seed)
    x = rng.uniform(a, b, size=n_samples)
    y = func(x)

    # оцінка інтеграла: E[f(X)] * (b - a), X ~ U[a, b]
    mean = y.mean()
    var = y.var(ddof=1)
    estimate = (b - a) * mean
    stderr = (b - a) * math.sqrt(var / n_samples)
    return estimate, stderr


# ---------- 3) порівняння з quad / аналітикою ----------
def exact_integral_for_demo(a: float, b: float) -> float:
    # Аналітика для f(x)=x^2: ∫ x^2 dx = x^3/3
    return (b**3 - a**3) / 3.0


def try_scipy_quad(func, a: float, b: float):
    try:
        from scipy.integrate import quad
        val, err = quad(lambda t: float(func(t)), a, b)
        return val, err
    except Exception:
        return None


# ---------- 4) побудова графіка ----------
def plot_function(func, a: float, b: float):
    xs = np.linspace(a - 0.5, b + 0.5, 400)
    ys = func(xs)

    fig, ax = plt.subplots()
    ax.plot(xs, ys, linewidth=2)                     # крива f(x)
    ix = np.linspace(a, b, 200)
    iy = func(ix)
    ax.fill_between(ix, iy, alpha=0.25)              # заштрихована площа під кривою
    ax.axvline(x=a, linestyle="--")
    ax.axvline(x=b, linestyle="--")
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title(f"Інтегрування f(x) на [{a}, {b}]")
    ax.grid(True)
    plt.show()


# ---------- 5) запуск прикладу ----------
if __name__ == "__main__":
    N = 200_000  # кількість випадкових точок

    mc, mc_se = monte_carlo_integrate(f, a, b, n_samples=N, seed=42)
    print(f"Monte-Carlo (N={N}):  {mc:.6f}  ± {mc_se:.6f} (ст. похибка)")

    # Аналітичне значення для f(x)=x^2
    exact_demo = exact_integral_for_demo(a, b)
    print(f"Аналітичне:           {exact_demo:.6f}")

    # SciPy quad (якщо встановлено)
    quad_res = try_scipy_quad(f, a, b)
    if quad_res is not None:
        qv, qe = quad_res
        print(f"SciPy quad:           {qv:.6f}  ± {qe:.6f}")

    # Відносна похибка Монте-Карло (до аналітики)
    rel_err = abs(mc - exact_demo) / exact_demo
    print(f"Відносна похибка MC:  {100*rel_err:.4f}%")

    # графік
    plot_function(f, a, b)