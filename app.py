"""
AI Mathematical Chatbot — Chat Interface
------------------------------------------
A ChatGPT-style conversational math solver. Type a problem in natural
language / math notation, and it detects the type (arithmetic, equation,
derivative, integral) automatically and responds with step-by-step working.

Run with: streamlit run chat_app.py
"""

import re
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

x = sp.symbols("x")


def parse_input(expr_str: str):
    return parse_expr(expr_str, transformations=TRANSFORMATIONS)


def detect_intent(query: str) -> str:
    """Guess what kind of math problem this is, from natural-language phrasing."""
    q = query.lower().strip()

    if any(word in q for word in ["differentiate", "derivative", "d/dx"]):
        return "derivative"
    if any(word in q for word in ["integrate", "integral", "∫"]):
        return "integral"
    if "=" in query or any(word in q for word in ["solve", "find x", "equation"]):
        return "equation"
    return "arithmetic"


def extract_expression(query: str, intent: str) -> str:
    """Extract the raw math expression from a natural-language query,
    using explicit patterns per intent rather than blindly stripping words
    (blind word-stripping breaks on phrasings like 'please solve for x in ...')."""
    q = query.strip()

    # Strip common leading filler words first
    q = re.sub(r"^(can you|could you|please|kindly)\s+", "", q, flags=re.IGNORECASE).strip()

    patterns = {
        "derivative": [
            r"find the derivative of\s+(.+)",
            r"derivative of\s+(.+)",
            r"differentiate\s+(.+)",
            r"d/dx of\s+(.+)",
            r"d/dx\s+(.+)",
        ],
        "integral": [
            r"find the integral of\s+(.+)",
            r"integral of\s+(.+)",
            r"integrate\s+(.+)",
        ],
        "equation": [
            r"solve for x in\s+(.+)",
            r"solve for x\s+(.+)",
            r"find x in\s+(.+)",
            r"find x for\s+(.+)",
            r"solve\s+(.+)",
        ],
        "arithmetic": [
            r"what is\s+(.+)",
            r"calculate\s+(.+)",
            r"evaluate\s+(.+)",
        ],
    }

    for pattern in patterns.get(intent, []):
        match = re.search(pattern, q, flags=re.IGNORECASE)
        if match:
            return match.group(1).strip(" ?.")

    # No template matched — assume the whole (filler-stripped) query is the expression
    return q.strip(" ?.")


def solve_arithmetic(expr_str: str):
    expr = parse_input(expr_str)
    result = sp.nsimplify(expr)
    steps = [f"Evaluating **{expr_str}**", f"= {sp.N(result, 10)}"]
    return result, steps


def solve_equation(expr_str: str):
    if "=" in expr_str:
        lhs_str, rhs_str = expr_str.split("=", 1)
        lhs, rhs = parse_input(lhs_str), parse_input(rhs_str)
        eq_expr = sp.Eq(lhs, rhs)
        rearranged = sp.simplify(lhs - rhs)
    else:
        eq_expr = sp.Eq(parse_input(expr_str), 0)
        rearranged = parse_input(expr_str)

    solutions = sp.solve(eq_expr, x)
    steps = [
        f"Equation: **{eq_expr}**",
        f"Rearranged: **{rearranged} = 0**",
        f"Solving for x...",
        f"**Solution(s): {solutions}**",
    ]
    return solutions, steps


def solve_derivative(expr_str: str):
    expr = parse_input(expr_str)
    derivative = sp.simplify(sp.diff(expr, x))
    steps = [
        f"f(x) = **{expr}**",
        "Differentiating with respect to x...",
        f"**f'(x) = {derivative}**",
    ]
    return derivative, steps


def solve_integral(expr_str: str):
    expr = parse_input(expr_str)
    result = sp.integrate(expr, x)
    steps = [
        f"∫ **{expr}** dx",
        "Finding the antiderivative...",
        f"**Result: {sp.simplify(result)} + C**",
    ]
    return result, steps


def solve(query: str):
    """Route a natural-language query to the right solver and return a chat-style reply."""
    intent = detect_intent(query)
    expr_str = extract_expression(query, intent)

    try:
        if intent == "derivative":
            _, steps = solve_derivative(expr_str)
        elif intent == "integral":
            _, steps = solve_integral(expr_str)
        elif intent == "equation":
            _, steps = solve_equation(expr_str)
        else:
            _, steps = solve_arithmetic(expr_str)
        return "\n\n".join(steps)
    except Exception:
        return (
            "I couldn't quite parse that. Try something like:\n"
            "- `(3 + 5) * 2 / 4`\n"
            "- `solve x**2 - 5*x + 6 = 0`\n"
            "- `differentiate x**3 + 2*x**2 - x`\n"
            "- `integrate x**2 + 3*x`"
        )


def main():
    st.set_page_config(page_title="AI Math Chatbot", page_icon="🧮")
    st.title("🧮 AI Mathematical Chatbot")
    st.caption("Chat with me about arithmetic, algebra, derivatives, and integrals.")

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": (
                    "Hi! I can solve arithmetic, algebra, derivatives, and integrals. "
                    "Try: `solve x**2 - 5*x + 6 = 0` or `differentiate x**3 + 2*x`."
                ),
            }
        ]

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("Type a math problem..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        response = solve(prompt)
        st.session_state.messages.append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.markdown(response)


if __name__ == "__main__":
    main()
