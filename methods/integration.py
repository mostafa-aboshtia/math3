import sympy as sp


def simpson_one_third(expression, a, b, n):
    """Composite Simpson's 1/3 rule (multiple application)."""
    if n <= 0 or n % 2 != 0:
        raise ValueError("For composite Simpson's 1/3 rule, n must be a positive even integer.")
    x = sp.symbols("x")
    allowed = {
        "x": x, "sin": sp.sin, "cos": sp.cos, "tan": sp.tan,
        "exp": sp.exp, "log": sp.log, "sqrt": sp.sqrt,
        "pi": sp.pi, "E": sp.E
    }
    expr = sp.sympify(expression, locals=allowed)
    fn = sp.lambdify(x, expr, modules=["math"])
    h = (b - a) / n
    values = [fn(a + i * h) for i in range(n + 1)]
    odd_sum = sum(values[i] for i in range(1, n, 2))
    even_sum = sum(values[i] for i in range(2, n, 2))
    result = (h / 3) * (values[0] + values[n] + 4 * odd_sum + 2 * even_sum)
    table = [(i, a + i * h, values[i], 4 if i % 2 else (2 if i not in (0, n) else 1))
             for i in range(n + 1)]
    return result, h, table
