# math3

Numerical and symbolic mathematics toolkit built in Python for the **Numerical Methods (Math 3)** course at the **Faculty of Artificial Intelligence**.

## Overview

`math3` provides modular implementations of core numerical and mathematical methods alongside a graphical user interface (`gui.py`) and a main entry point (`main.py`) for running experiments, testing methods, and inspecting results cleanly.

## Project Structure

```text
math3/
├── .gitignore          # Ignores virtual environments, cache files, and local secrets
├── README.md           # Project documentation and usage guide
├── main.py             # Application entry point
├── gui.py              # Graphical user interface
└── methods/            # Modular implementations of mathematical & numerical methods
    ├── __init__.py
    ├── roots.py
    ├── linear.py
    └── integration.py

