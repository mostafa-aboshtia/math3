# math3

Numerical and symbolic mathematics toolkit built in Python for the **Numerical Methods (Math 3)** course at the **Faculty of Artificial Intelligence**[cite: 5].

## Overview

`math3` provides modular implementations of core numerical and mathematical methods alongside a graphical user interface (`gui.py`) and a main entry point (`main.py`) for running experiments, testing methods, and inspecting results cleanly[cite: 3, 4, 5].

## Project Structure

```text
math3/
├── .gitignore          # Ignores virtual environments, cache files, and local secrets
├── README.md           # Project documentation and usage guide
├── requirements.txt    # Python dependencies
├── main.py             # Application entry point
├── gui.py              # Graphical user interface
└── methods/            # Modular implementations of mathematical & numerical methods
    ├── __init__.py
    ├── roots.py
    ├── linear.py
    └── integration.py
```

## Features & Methods

- **Root Finding (`methods/roots.py`):** Numerical methods for locating roots of equations (such as Bisection and Newton-Raphson).
- **Linear Systems & Fitting (`methods/linear.py`):** Iterative/linear solvers and least-squares / linear fitting routines.
- **Numerical Integration (`methods/integration.py`):** Definite integral approximation methods.
- **Interactive Interface (`gui.py` & `main.py`):** Clean launch flow for selecting methods, entering inputs, and viewing outputs.

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/mostafa-aboshtia/math3.git](https://github.com/mostafa-aboshtia/math3.git)
   cd math3
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the project from the repository root with the virtual environment activated:

```bash
python3 main.py
```

## Tech Stack

- **Python** (`numpy`,`sympy`)
- **Git & GitHub** for version control and repository structure


