"""Greet by name. Fix the bug so the test suite passes."""


def greet(name):
    stripped = (name or "").strip()
    if not stripped:
        return "Hello, stranger!"
    return f"Hello, {stripped}!"
