import sys
import re

EPS = 1e-9

# ─────────────────────────────
# 1. PARSE SIDE
# ─────────────────────────────
def parse_side(expr):
    coeffs = {}
    expr = expr.replace(' ', '')

    if expr and expr[0] not in '+-':
        expr = '+' + expr

    pattern = re.compile(r'([+-])(\d+\.?\d*|\.\d+)?(?:\*?[Xx](?:\^(\d+))?)?(?=\+|-|$)')

    pos = 0
    while pos < len(expr):
        m = pattern.match(expr, pos)
        if not m:
            raise ValueError("Invalid term")

        sign, coef, power = m.group(1), m.group(2), m.group(3)

        sign = 1 if sign == '+' else -1
        coef = float(coef) if coef else 1.0

        has_x = 'x' in m.group(0).lower()

        if not has_x:
            degree = 0
        elif power is None:
            degree = 1
        else:
            degree = int(power)

        coeffs[degree] = coeffs.get(degree, 0) + sign * coef
        pos = m.end()

    return coeffs


# ─────────────────────────────
# 2. PARSE EQUATION
# ─────────────────────────────
def parse_equation(eq):
    eq = eq.strip().strip('"')
    parts = eq.split('=')

    if len(parts) != 2:
        raise ValueError("Invalid equation format")

    return parse_side(parts[0]), parse_side(parts[1])


# ─────────────────────────────
# 3. REDUCE
# ─────────────────────────────
def reduce_form(left, right):
    result = {}
    degrees = set(left) | set(right)

    for d in degrees:
        result[d] = left.get(d, 0) - right.get(d, 0)

    result = {d: c for d, c in result.items() if abs(c) > EPS}

    if not result:
        return {0: 0.0}

    return result


# ─────────────────────────────
# 4. DEGREE
# ─────────────────────────────
def get_degree(poly):
    return max(poly.keys())


# ─────────────────────────────
# 5. FORMAT POLY
# ─────────────────────────────
def format_poly(poly):
    max_deg = get_degree(poly)
    terms = []

    for d in range(max_deg + 1):
        c = poly.get(d, 0.0)

        if abs(c - int(c)) < EPS:
            c = int(c)

        sign = '+' if c >= 0 else '-'
        abs_c = abs(c)

        if not terms:
            terms.append(f"{abs_c} * X^{d}" if sign == '+' else f"-{abs_c} * X^{d}")
        else:
            terms.append(f"{sign} {abs_c} * X^{d}")

    return " ".join(terms) + " = 0"


# ─────────────────────────────
# 6. SQRT
# ─────────────────────────────
def custom_sqrt(n):
    if n == 0:
        return 0.0

    x = n
    for _ in range(50):
        x = (x + n / x) / 2
    return x


# ─────────────────────────────
# 7. SOLVER
# ─────────────────────────────
def solve(poly):
    deg = get_degree(poly)

    if deg > 2:
        print("The polynomial degree is strictly greater than 2, I can't solve.")
        return

    # degree 0
    if deg == 0:
        if abs(poly.get(0, 0)) < EPS:
            print("Any real number is a solution.")
        else:
            print("No solution.")
        return

    # degree 1
    if deg == 1:
        a = poly.get(0, 0)
        b = poly.get(1, 0)

        print("The solution is:")
        print(round(-a / b, 6))
        return

    # degree 2
    a = poly.get(2, 0)
    b = poly.get(1, 0)
    c = poly.get(0, 0)

    d = b * b - 4 * a * c

    if d > EPS:
        print("Discriminant is strictly positive, the two solutions are:")
        x1 = (-b + custom_sqrt(d)) / (2 * a)
        x2 = (-b - custom_sqrt(d)) / (2 * a)
        print(round(x1, 6))
        print(round(x2, 6))

    elif abs(d) < EPS:
        print("Discriminant is zero, the solution is:")
        print(round(-b / (2 * a), 6))

    else:
        print("Discriminant is strictly negative, the two complex solutions are:")

        sqrt_d = custom_sqrt(-d)
        real = -b / (2 * a)
        imag = sqrt_d / (2 * a)

        real = round(real, 6)
        imag = round(imag, 6)

        print(f"{real} + {imag}i")
        print(f"{real} - {imag}i")


# ─────────────────────────────
# 8. MAIN
# ─────────────────────────────
def main():
    try:
        if len(sys.argv) > 1:
            eq = sys.argv[1]
        else:
            eq = input("Enter equation: ")

        left, right = parse_equation(eq)
        reduced = reduce_form(left, right)

        print("Reduced form:", format_poly(reduced))

        deg = get_degree(reduced)
        print("Polynomial degree:", deg)

        solve(reduced)

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()