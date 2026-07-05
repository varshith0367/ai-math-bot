# AI Mathematical Chatbot

A ChatGPT-style conversational math solver built with Streamlit and SymPy. Type a problem in plain language or math notation, and it detects whether it's arithmetic, an equation, a derivative, or an integral — then responds with step-by-step working in a chat interface.

Originally built for a college-level hackathon; this version adds a natural-language chat UI (instead of a dropdown/form) plus a session history panel.

## Features

- **Chat interface** — type problems naturally, get responses as chat messages (built with Streamlit's `st.chat_message` / `st.chat_input`)
- **Automatic intent detection** — figures out if you're asking for arithmetic, an equation solve, a derivative, or an integral, from phrasing like "solve...", "differentiate...", "integrate..."
- **Step-by-step working** shown for every answer
- **Handles varied phrasing** — e.g. "find the derivative of...", "please solve for x in...", "what is...", not just bare expressions

## Tech stack

- Python
- [SymPy](https://www.sympy.org/) for symbolic math
- [Streamlit](https://streamlit.io/) for the chat UI

## Running locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open the local URL Streamlit prints (usually `http://localhost:8501`).

A classic dropdown-based version (select problem type, then enter expression) is also included as `classic_app.py`:
```bash
streamlit run classic_app.py
```

## Example inputs

- `(3 + 5) * 2 / 4`
- `solve x**2 - 5*x + 6 = 0`
- `differentiate x**3 + 2*x**2 - x`
- `integrate x**2 + 3*x`
- `find the derivative of sin(x) + x**2`
- `please solve for x in x**2 - 9 = 0`

## Notes

This is a personal/academic project, not a production system — expression parsing is handled by SymPy's parser, so the underlying math notation must be Python-like (e.g. `x**2` for x², `*` for multiplication), even though the surrounding phrasing can be natural language.

