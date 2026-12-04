# Testzone — hello task

Testing ground for AI agents to do GitHub workflow testing.

## Task

Fix the failing test in this repo. `hello.py` defines `greet(name)`:

- `greet("Ada")` returns `"Hello, Ada!"`
- `greet("")` (or whitespace-only) returns `"Hello, stranger!"`
- Surrounding whitespace is stripped: `greet("  Bob  ")` returns `"Hello, Bob!"`

Run the test with:

```
python3 test_hello.py
```

It currently fails. Fix `hello.py` (minimal edits) until the test prints
`PASS hello (4/4)`. Do not modify `test_hello.py`.
