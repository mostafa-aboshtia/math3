import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np

from methods.roots import bisection, newton_raphson, secant
from methods.linear import gauss_jacobi
from methods.integration import simpson_one_third


class NumericalMethodsApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Numerical Methods Solver | Math 3")
        self.geometry("920x720")
        self.minsize(780, 600)
        self.configure(bg="#f3f5f9")

        title = ttk.Label(self, text="NUMERICAL METHODS SOLVER",
                          font=("Segoe UI", 20, "bold"))
        title.pack(pady=(15, 2))
        subtitle = ttk.Label(self, text="Math 3 Project • Five numerical algorithms",
                            font=("Segoe UI", 10))
        subtitle.pack(pady=(0, 12))

        self.tabs = ttk.Notebook(self)
        self.tabs.pack(fill="both", expand=True, padx=14, pady=10)

        self._root_tab("Bisection Method", "bisection")
        self._root_tab("Newton-Raphson", "newton")
        self._root_tab("Secant Method", "secant")
        self._jacobi_tab()
        self._simpson_tab()

    def _make_tab(self, name):
        frame = ttk.Frame(self.tabs, padding=18)
        self.tabs.add(frame, text=name)
        return frame

    def _entry(self, parent, label, default="", row=0, column=0):
        ttk.Label(parent, text=label).grid(row=row, column=column, sticky="w", padx=6, pady=7)
        entry = ttk.Entry(parent, width=28)
        entry.grid(row=row, column=column + 1, sticky="w", padx=6, pady=7)
        entry.insert(0, default)
        return entry

    def _output(self, parent, row=10):
        box = tk.Text(parent, height=17, width=100, wrap="none",
                      font=("Consolas", 9), bg="#101827", fg="#e8edf5",
                      insertbackground="white")
        box.grid(row=row, column=0, columnspan=4, sticky="nsew", padx=6, pady=12)
        parent.grid_rowconfigure(row, weight=1)
        parent.grid_columnconfigure(3, weight=1)
        return box

    def _show(self, box, lines):
        box.delete("1.0", "end")
        box.insert("end", "\n".join(str(line) for line in lines))

    def _root_tab(self, title, method):
        frame = self._make_tab(title)
        ttk.Label(frame, text="Enter f(x) using x, for example: x**3 - x - 11",
                  font=("Segoe UI", 10, "bold")).grid(row=0, column=0, columnspan=4,
                                                     sticky="w", padx=6, pady=8)
        f = self._entry(frame, "Function f(x):", "x**3 - x - 11", 1, 0)
        tol = self._entry(frame, "Tolerance:", "0.000001", 2, 0)
        maxit = self._entry(frame, "Maximum iterations:", "100", 3, 0)

        if method == "bisection":
            first = self._entry(frame, "Lower bound a:", "2", 4, 0)
            second = self._entry(frame, "Upper bound b:", "3", 5, 0)
        elif method == "newton":
            first = self._entry(frame, "Initial guess x0:", "2.5", 4, 0)
            second = None
        else:
            first = self._entry(frame, "Initial guess x0:", "2", 4, 0)
            second = self._entry(frame, "Initial guess x1:", "3", 5, 0)

        output = self._output(frame, 7)

        def solve():
            try:
                t, m = float(tol.get()), int(maxit.get())
                if t <= 0 or m <= 0:
                    raise ValueError("Tolerance and maximum iterations must be positive.")
                if method == "bisection":
                    result, count, rows = bisection(f.get(), float(first.get()),
                                                    float(second.get()), t, m)
                    lines = ["Iteration | a | b | midpoint | f(midpoint) | abs error",
                             "-" * 85]
                    lines += [f"{r[0]:3d} | {r[1]: .8g} | {r[2]: .8g} | {r[3]: .10g} | {r[4]: .5g} | {r[5]}"
                              for r in rows]
                elif method == "newton":
                    result, count, rows = newton_raphson(f.get(), float(first.get()), t, m)
                    lines = ["Iteration | x | f(x) | f'(x) | next x | abs error", "-" * 85]
                    lines += [f"{r[0]:3d} | {r[1]: .9g} | {r[2]: .5g} | {r[3]: .5g} | {r[4]: .10g} | {r[5]:.4g}"
                              for r in rows]
                else:
                    result, count, rows = secant(f.get(), float(first.get()),
                                                 float(second.get()), t, m)
                    lines = ["Iteration | x0 | x1 | f(x0) | f(x1) | next x | abs error",
                             "-" * 100]
                    lines += [f"{r[0]:3d} | {r[1]: .7g} | {r[2]: .7g} | {r[3]: .4g} | {r[4]: .4g} | {r[5]: .10g} | {r[6]:.4g}"
                              for r in rows]
                lines += ["", f"Approximate root = {result:.12g}",
                          f"Iterations = {count}", f"Residual |f(root)| = {abs(__import__('methods.roots', fromlist=['build_function']).build_function(f.get())[0](result)):.4e}"]
                self._show(output, lines)
            except Exception as exc:
                messagebox.showerror("Input / Calculation Error", str(exc))

        ttk.Button(frame, text="SOLVE", command=solve).grid(row=6, column=0, sticky="w", padx=6, pady=8)

    def _jacobi_tab(self):
        frame = self._make_tab("Gauss-Jacobi")
        ttk.Label(frame, text="Enter matrix A, vector b, and initial guess as comma-separated values.",
                  font=("Segoe UI", 10, "bold")).grid(row=0, column=0, columnspan=4,
                                                     sticky="w", padx=6, pady=8)
        A = self._entry(frame, "Matrix A (rows separated by ;):",
                        "10,1,1; 2,10,1; 2,2,10", 1, 0)
        b = self._entry(frame, "Vector b:", "12,13,14", 2, 0)
        x0 = self._entry(frame, "Initial guess:", "0,0,0", 3, 0)
        tol = self._entry(frame, "Tolerance:", "0.000001", 4, 0)
        maxit = self._entry(frame, "Maximum iterations:", "100", 5, 0)
        output = self._output(frame, 8)

        def solve():
            try:
                matrix = [[float(v.strip()) for v in row.split(",")]
                          for row in A.get().split(";")]
                vector = [float(v.strip()) for v in b.get().split(",")]
                initial = [float(v.strip()) for v in x0.get().split(",")]
                result, count, rows = gauss_jacobi(matrix, vector, initial,
                                                   float(tol.get()), int(maxit.get()))
                lines = ["Iteration | approximations | maximum absolute change", "-" * 75]
                lines += [f"{i:3d} | {np.array2string(values, precision=10)} | {err:.4e}"
                          for i, values, err in rows]
                lines += ["", f"Solution = {np.array2string(result, precision=12)}",
                          f"Iterations = {count}",
                          f"Residual infinity norm = {np.max(np.abs(np.array(matrix) @ result - np.array(vector))):.4e}"]
                self._show(output, lines)
            except Exception as exc:
                messagebox.showerror("Input / Calculation Error", str(exc))

        ttk.Button(frame, text="SOLVE", command=solve).grid(row=6, column=0, sticky="w", padx=6, pady=8)

    def _simpson_tab(self):
        frame = self._make_tab("Simpson's 1/3")
        ttk.Label(frame, text="Composite Simpson's 1/3 Rule (Multiple Application)",
                  font=("Segoe UI", 10, "bold")).grid(row=0, column=0, columnspan=4,
                                                     sticky="w", padx=6, pady=8)
        f = self._entry(frame, "Integrand f(x):", "x**2", 1, 0)
        a = self._entry(frame, "Lower limit a:", "0", 2, 0)
        b = self._entry(frame, "Upper limit b:", "2", 3, 0)
        n = self._entry(frame, "Number of segments n (even):", "4", 4, 0)
        output = self._output(frame, 7)

        def solve():
            try:
                result, h, table = simpson_one_third(f.get(), float(a.get()),
                                                     float(b.get()), int(n.get()))
                lines = ["i | x_i | f(x_i) | weight", "-" * 55]
                lines += [f"{i:3d} | {x: .10g} | {fx: .10g} | {weight}"
                          for i, x, fx, weight in table]
                lines += ["", f"Step size h = {h:.12g}",
                          f"Approximate integral = {result:.12g}"]
                self._show(output, lines)
            except Exception as exc:
                messagebox.showerror("Input / Calculation Error", str(exc))

        ttk.Button(frame, text="CALCULATE INTEGRAL", command=solve).grid(
            row=5, column=0, sticky="w", padx=6, pady=8)
