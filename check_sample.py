import sys

expected = "8\n-1\n"
got = sys.stdin.read()
if got != expected:
    print("FAIL")
    print("expected:", repr(expected))
    print("got:     ", repr(got))
    sys.exit(1)
print("PASS")
