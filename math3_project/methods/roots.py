import sympy as sp


def build_function(expression):
    """Convert a user-entered expression into a numerical function f(x)."""
    x = sp.symbols("x")
    allowed = {
        "x": x, "sin": sp.sin, "cos": sp.cos, "tan": sp.tan,
        "asin": sp.asin, "acos": sp.acos, "atan": sp.atan,
        "exp": sp.exp, "log": sp.log, "sqrt": sp.sqrt,
        "abs": sp.Abs, "pi": sp.pi, "E": sp.E
    }
    expr = sp.sympify(expression, locals=allowed)
    fn = sp.lambdify(x, expr, modules=["math"])
    derivative = sp.diff(expr, x)
    dfn = sp.lambdify(x, derivative, modules=["math"])
    return fn, dfn, str(expr), str(derivative)


def bisection(expression, a, b, tolerance=1e-6, max_iterations=100):
    fn, _, expr, _ = build_function(expression)
    fa, fb = fn(a), fn(b)
    if fa == 0:
        return a, 0, []
    if fb == 0:
        return b, 0, []
    if fa * fb > 0:
        raise ValueError("Bisection needs f(a) and f(b) to have opposite signs.")

    rows, previous = [], None
    for iteration in range(1, max_iterations + 1):
        mid = (a + b) / 2
        fm = fn(mid)
        error = None if previous is None else abs(mid - previous)
        rows.append((iteration, a, b, mid, fm, error))
        if fm == 0 or (error is not None and error < tolerance):
            return mid, iteration, rows
        if fa * fm < 0:
            b, fb = mid, fm
        else:
            a, fa = mid, fm
        previous = mid
    return mid, max_iterations, rows


def newton_raphson(expression, x0, tolerance=1e-6, max_iterations=100):
    fn, dfn, expr, derivative = build_function(expression)
    rows = []
    x = x0
    for iteration in range(1, max_iterations + 1):
        fx, dfx = fn(x), dfn(x)
        if abs(dfx) < 1e-14:
            raise ValueError("Derivative is zero (or too close to zero). Choose another initial guess.")
        next_x = x - fx / dfx
        error = abs(next_x - x)
        rows.append((iteration, x, fx, dfx, next_x, error))
        x = next_x
        if abs(fn(x)) < tolerance or error < tolerance:
            return x, iteration, rows
    return x, max_iterations, rows


def secant(expression, x0, x1, tolerance=1e-6, max_iterations=100):
    fn, _, expr, _ = build_function(expression)
    rows = []
    for iteration in range(1, max_iterations + 1):
        f0, f1 = fn(x0), fn(x1)
        denominator = f1 - f0
        if abs(denominator) < 1e-14:
            raise ValueError("Secant denominator is zero. Choose different starting values.")
        next_x = x1 - f1 * (x1 - x0) / denominator
        error = abs(next_x - x1)
        rows.append((iteration, x0, x1, f0, f1, next_x, error))
        x0, x1 = x1, next_x
        if abs(fn(x1)) < tolerance or error < tolerance:
            return x1, iteration, rows
    return x1, max_iterations, rows
