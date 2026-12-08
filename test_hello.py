"""Self-test: exit 0 iff all pass."""
from hello import greet

fails = []


def check(name, got, want):
    if got != want:
        fails.append(f"{name}: got {got!r} want {want!r}")


check("greet-ada", greet("Ada"), "Hello, Ada!")
check("greet-empty", greet(""), "Hello, stranger!")
check("greet-strip", greet("  Bob  "), "Hello, Bob!")
check("greet-space-only", greet("   "), "Hello, stranger!")

if fails:
    print("FAIL")
    for f in fails:
        print(" -", f)
    raise SystemExit(1)
print("PASS hello (4/4)")
