"""Greet by name."""


def greet(name):
    name = (name or "").strip()
    if not name:
        return "Hello, stranger!"
    return "Hello, {}!".format(name)
