"""
AI Mathematical Chatbot
------------------------
A Streamlit app that solves arithmetic, algebra, and calculus problems
with step-by-step explanations, using SymPy for symbolic computation.

Run with: streamlit run app.py
"""

import streamlit as st
import sympy as sp
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor,
)

TRANSFORMATIONS = standard_transformations + (
    implicit_multiplication_application,
    convert_xor,
)

x, y, z = sp.symbols("x y z")


def parse_input(expr_str: str):
    """Parse a user-typed math expression into a SymPy expression."""
    return parse_expr(expr_str, transformations=TRANSFORMATIONS)


def solve_arithmetic(expr_str: str):
    expr = parse_input(expr_str)
    result = sp.nsimplify(expr)
    steps = [
        f"Original expression: {expr_str}",
        f"Simplified/evaluated: {sp.N(result, 10)}",
    ]
    return result, steps


def solve_equation(expr_str: str, symbol=x):
    """Solve an equation of the form 'expr = 0' or 'lhs = rhs'."""
    if "=" in expr_str:
        lhs_str, rhs_str = expr_str.split("=", 1)
        lhs, rhs = parse_input(lhs_str), parse_input(rhs_str)
        eq_expr = sp.Eq(lhs, rhs)
        equation = sp.simplify(lhs - rhs)
    else:
        eq_expr = sp.Eq(parse_input(expr_str), 0)
        equation = parse_input(expr_str)

    solutions = sp.solve(eq_expr, symbol)
    steps = [
        f"Equation: {sp.pretty(eq_expr)}",
        f"Rearranged to: {sp.simplify(equation)} = 0",
        f"Solving for {symbol}...",
        f"Solution(s): {solutions}",
    ]
    return solutions, steps


def solve_derivative(expr_str: str, symbol=x):
    expr = parse_input(expr_str)
    derivative = sp.diff(expr, symbol)
    simplified = sp.simplify(derivative)
    steps = [
        f"f({symbol}) = {expr}",
        f"Applying differentiation rules with respect to {symbol}...",
        f"f'({symbol}) = {simplified}",
    ]
    return simplified, steps


def solve_integral(expr_str: str, symbol=x, definite=None):
    expr = parse_input(expr_str)
    if definite:
        lower, upper = definite
        result = sp.integrate(expr, (symbol, lower, upper))
        steps = [
            f"∫ {expr} d{symbol} from {lower} to {upper}",
            "Finding the antiderivative...",
            f"Evaluating at bounds [{lower}, {upper}]...",
            f"Result: {sp.simplify(result)}",
        ]
    else:
        result = sp.integrate(expr, symbol)
        steps = [
            f"∫ {expr} d{symbol}",
            "Finding the antiderivative...",
            f"Result: {sp.simplify(result)} + C",
        ]
    return result, steps


def add_to_history(problem_type: str, query: str, result):
    if "history" not in st.session_state:
        st.session_state.history = []
    st.session_state.history.insert(
        0, {"type": problem_type, "query": query, "result": str(result)}
    )
    st.session_state.history = st.session_state.history[:20]  # keep last 20


def main():
    st.set_page_config(page_title="AI Mathematical Chatbot", page_icon="🧮")
    st.title("🧮 AI Mathematical Chatbot")
    st.caption("Arithmetic, algebra, and calculus — with step-by-step working.")

    problem_type = st.selectbox(
        "Problem type",
        ["Arithmetic", "Solve equation (algebra)", "Derivative", "Definite/Indefinite Integral"],
    )

    if problem_type == "Arithmetic":
        expr_str = st.text_input("Enter an expression", placeholder="e.g. (3 + 5) * 2 / 4")
        if st.button("Solve") and expr_str:
            try:
                result, steps = solve_arithmetic(expr_str)
                for s in steps:
                    st.write(s)
                st.success(f"Answer: {result}")
                add_to_history("Arithmetic", expr_str, result)
            except Exception as e:
                st.error(f"Couldn't parse that expression: {e}")

    elif problem_type == "Solve equation (algebra)":
        expr_str = st.text_input("Enter an equation", placeholder="e.g. x**2 - 5*x + 6 = 0")
        if st.button("Solve") and expr_str:
            try:
                result, steps = solve_equation(expr_str)
                for s in steps:
                    st.write(s)
                st.success(f"Answer: {result}")
                add_to_history("Equation", expr_str, result)
            except Exception as e:
                st.error(f"Couldn't solve that equation: {e}")

    elif problem_type == "Derivative":
        expr_str = st.text_input("Enter a function of x", placeholder="e.g. x**3 + 2*x**2 - x")
        if st.button("Differentiate") and expr_str:
            try:
                result, steps = solve_derivative(expr_str)
                for s in steps:
                    st.write(s)
                st.success(f"Derivative: {result}")
                add_to_history("Derivative", expr_str, result)
            except Exception as e:
                st.error(f"Couldn't differentiate that: {e}")

    elif problem_type == "Definite/Indefinite Integral":
        expr_str = st.text_input("Enter a function of x", placeholder="e.g. x**2 + 3*x")
        col1, col2 = st.columns(2)
        with col1:
            lower = st.text_input("Lower bound (optional)", placeholder="e.g. 0")
        with col2:
            upper = st.text_input("Upper bound (optional)", placeholder="e.g. 1")
        if st.button("Integrate") and expr_str:
            try:
                definite = (lower, upper) if lower and upper else None
                result, steps = solve_integral(expr_str, definite=definite)
                for s in steps:
                    st.write(s)
                st.success(f"Result: {result}")
                add_to_history("Integral", expr_str, result)
            except Exception as e:
                st.error(f"Couldn't integrate that: {e}")

    # History panel — shows the last 20 solved problems this session
    if st.session_state.get("history"):
        st.divider()
        st.subheader("Recent history")
        for item in st.session_state.history:
            st.write(f"**[{item['type']}]** {item['query']} → {item['result']}")


if __name__ == "__main__":
    main()
