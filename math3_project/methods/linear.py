import numpy as np


def gauss_jacobi(A, b, initial, tolerance=1e-6, max_iterations=100):
    """Solve A*x=b using simultaneous (Jacobi) updates."""
    A = np.array(A, dtype=float)
    b = np.array(b, dtype=float)
    x = np.array(initial, dtype=float)

    if A.ndim != 2 or A.shape[0] != A.shape[1]:
        raise ValueError("A must be a square matrix.")
    n = len(b)
    if A.shape != (n, n) or x.shape != (n,):
        raise ValueError("Dimensions of A, b, and initial guess do not match.")
    if np.any(np.isclose(np.diag(A), 0)):
        raise ValueError("All diagonal coefficients must be non-zero.")

    rows = []
    for iteration in range(1, max_iterations + 1):
        new_x = np.zeros(n)
        for i in range(n):
            total = sum(A[i, j] * x[j] for j in range(n) if j != i)
            new_x[i] = (b[i] - total) / A[i, i]
        error = float(np.max(np.abs(new_x - x)))
        rows.append((iteration, new_x.copy(), error))
        x = new_x
        if error < tolerance:
            return x, iteration, rows
    return x, max_iterations, rows
