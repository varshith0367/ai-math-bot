# AI Mathematical Chatbot

A Streamlit app that solves arithmetic, algebra, and calculus problems with step-by-step working, powered by SymPy.

Originally built for a college-level hackathon; this version cleans up the core logic and adds a session history panel.

## Features

- **Arithmetic** — evaluates expressions with full working shown.
- **Algebra** — solves equations (linear, quadratic, etc.) for `x`, showing rearrangement and solution steps.
- **Derivatives** — differentiates functions of `x` step by step.
- **Integrals** — computes definite and indefinite integrals.
- **History** — keeps a running log of the last 20 problems solved in the session.

## Tech stack

- Python
- [SymPy](https://www.sympy.org/) for symbolic math
- [Streamlit](https://streamlit.io/) for the UI

## Running locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open the local URL Streamlit prints (usually `http://localhost:8501`).

## Example inputs

| Type | Example |
|---|---|
| Arithmetic | `(3 + 5) * 2 / 4` |
| Equation | `x**2 - 5*x + 6 = 0` |
| Derivative | `x**3 + 2*x**2 - x` |
| Integral | `x**2 + 3*x` (with optional bounds `0` to `1`) |

## Notes

This is a personal/academic project, not a production system — expression parsing is handled by SymPy's parser, so inputs must be written in Python-like math syntax (e.g. `x**2` for x², `*` for multiplication).
