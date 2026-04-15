"""
Automated test suite for computor.py
Run with:  python tests.py
"""

import subprocess
import sys

PYTHON = sys.executable


def run(equation):
    """Run computor.py with the given equation and return stdout as a string."""
    result = subprocess.run(
        [PYTHON, 'computor.py', equation],
        capture_output=True, text=True
    )
    return result.stdout.strip()


# ──────────────────────────────────────────────────────────
#  Test cases: (description, equation, expected_lines)
#  expected_lines is a list of strings that must ALL appear
#  in the output (order-insensitive within the list).
# ──────────────────────────────────────────────────────────
TESTS = [
    # ── Subject mandatory examples ──────────────────────────
    (
        "Degree 2 – positive discriminant",
        "5 * X^0 + 4 * X^1 - 9.3 * X^2 = 1 * X^0",
        [
            "Reduced form: 4 * X^0 + 4 * X^1 - 9.3 * X^2 = 0",
            "Polynomial degree: 2",
            "Discriminant is strictly positive",
            "0.905239",
            "-0.475131",
        ],
    ),
    (
        "Degree 1",
        "5 * X^0 + 4 * X^1 = 4 * X^0",
        [
            "Reduced form: 1 * X^0 + 4 * X^1 = 0",
            "Polynomial degree: 1",
            "The solution is:",
            "-0.25",
        ],
    ),
    (
        "Degree 3 – unsolvable",
        "8 * X^0 - 6 * X^1 + 0 * X^2 - 5.6 * X^3 = 3 * X^0",
        [
            "Polynomial degree: 3",
            "The polynomial degree is strictly greater than 2, I can't solve.",
        ],
    ),
    (
        "Degree 0 – all cancel (infinite solutions)",
        "6 * X^0 = 6 * X^0",
        [
            "Any real number is a solution.",
        ],
    ),
    (
        "Degree 0 – no solution",
        "10 * X^0 = 15 * X^0",
        [
            "No solution.",
        ],
    ),
    (
        "Degree 2 – negative discriminant (complex solutions)",
        "1 * X^0 + 2 * X^1 + 5 * X^2 = 0",
        [
            "Reduced form: 1 * X^0 + 2 * X^1 + 5 * X^2 = 0",
            "Polynomial degree: 2",
            "Discriminant is strictly negative",
        ],
    ),
    # ── Degree 2 – zero discriminant ────────────────────────
    (
        "Degree 2 – zero discriminant",
        "1 * X^0 + 2 * X^1 + 1 * X^2 = 0",
        [
            "Polynomial degree: 2",
            "Discriminant is zero",
            "-1",
        ],
    ),
    # ── Bonus free-form ─────────────────────────────────────
    (
        "Free-form – bonus",
        "5 + 4 * X + X^2 = X^2",
        [
            "Polynomial degree: 1",
            "The solution is:",
            "-1.25",
        ],
    ),
]


def run_tests():
    passed = 0
    failed = 0

    for desc, equation, expected_lines in TESTS:
        output = run(equation)
        ok = all(line in output for line in expected_lines)
        status = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
        else:
            failed += 1

        print(f"[{status}] {desc}")
        if not ok:
            print(f"       Equation : {equation}")
            print(f"       Output   :\n{output}")
            missing = [l for l in expected_lines if l not in output]
            print(f"       Missing  : {missing}")
        print()

    total = passed + failed
    print(f"Results: {passed}/{total} passed", end='')
    print(" [OK]" if failed == 0 else " -- some tests failed")


if __name__ == '__main__':
    run_tests()
