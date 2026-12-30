"""
Hidden from below: exact checks
===============================

Companion to the note "Hidden from Below". The statements of the note that rest on a
computation are recomputed here, except for three that the note names. All numbers are
whole numbers or fractions, so zero means exactly zero and not a small rounding error.

Nothing has to be installed. Run it with

    python3 hidden_from_below.py

Each line of the output is one check and starts with "ok" or "FAILED".

How things are written down
---------------------------
* An octonion is a list of 8 numbers, the coefficients of 1, i, j, k, l, il, jl, kl.
  The first four are the quaternions H, the first two the complex numbers C.
* A linear map from octonions to octonions is an 8 x 8 table (list of rows).
* LEFT[u] is the map "multiply from the left by the unit number u", a step by a relation.
* A relation psi between two perspectives is a linear map from the octonions of the one to those
  of the other. The first end acts as  a psi,  the second as  psi b.
  The infinitesimal change made by a pair (a, b) is therefore  a psi - psi b.
"""

from fractions import Fraction
from itertools import combinations, product
import random

# The algebras, given by the numbers of the units they contain.
REALS = (0,)
COMPLEX = (0, 1)
QUATERNIONS = (0, 1, 2, 3)
OCTONIONS = tuple(range(8))

# Two further subalgebras, used to test what happens without nesting.
COMPLEX_OUTSIDE_H = (0, 4)              # spanned by 1 and l, not inside H
OTHER_QUATERNIONS = (0, 1, 4, 5)        # spanned by 1, i, l, il, shares C with H

all_checks_passed = True


def check(description, passed):
    """Print one line of the report and remember whether anything failed."""
    global all_checks_passed
    all_checks_passed = all_checks_passed and bool(passed)
    print(("ok      " if passed else "FAILED  ") + description)


# ---------------------------------------------------------------------------
# Tables (matrices) with exact entries
# ---------------------------------------------------------------------------

def identity(size=8):
    return [[int(row == column) for column in range(size)] for row in range(size)]


def zero(size=8):
    return [[0] * size for _ in range(size)]


def times(first, second):
    """Matrix product. Skips zeros, because most entries are zero."""
    result = [[0] * len(second[0]) for _ in first]
    for r, row in enumerate(first):
        for middle, factor in enumerate(row):
            if factor:
                for c, entry in enumerate(second[middle]):
                    if entry:
                        result[r][c] += factor * entry
    return result


def plus(first, second, factor=1):
    """first + factor * second"""
    return [[a + factor * b for a, b in zip(row_a, row_b)]
            for row_a, row_b in zip(first, second)]


def scaled(factor, table):
    return [[factor * entry for entry in row] for row in table]


def transposed(table):
    return [list(column) for column in zip(*table)]


def commutator(first, second):
    return plus(times(first, second), times(second, first), -1)


def flat(table):
    """All entries of a table in one list."""
    return [entry for row in table for entry in row]


def is_zero(table):
    return not any(flat(table))


def combination(coefficients, tables):
    result = zero(len(tables[0]))
    for coefficient, table in zip(coefficients, tables):
        if coefficient:
            result = plus(result, table, coefficient)
    return result


# ---------------------------------------------------------------------------
# Exact linear algebra
# ---------------------------------------------------------------------------

def reduced_rows(rows):
    """Gaussian elimination. Returns {pivot column: row}, rows stored as {column: value}."""
    pivots = {}
    for row in rows:
        current = {c: Fraction(value) for c, value in enumerate(row) if value}
        for column in sorted(current):
            if column in current and column in pivots:
                factor = current[column]
                for c, value in pivots[column].items():
                    new_value = current.get(c, 0) - factor * value
                    if new_value:
                        current[c] = new_value
                    else:
                        current.pop(c, None)
        if current:
            lead = min(current)
            lead_value = current[lead]
            current = {c: value / lead_value for c, value in current.items()}
            for other in pivots.values():
                factor = other.get(lead, 0)
                if factor:
                    for c, value in current.items():
                        new_value = other.get(c, 0) - factor * value
                        if new_value:
                            other[c] = new_value
                        else:
                            other.pop(c, None)
            pivots[lead] = current
    return pivots


def rank(rows):
    return len(reduced_rows(rows))


def solutions(equations, unknowns):
    """A basis of all solutions x of the equations  sum(row[n] * x[n]) = 0."""
    pivots = reduced_rows(equations)
    basis = []
    for free in range(unknowns):
        if free not in pivots:
            solution = [Fraction(0)] * unknowns
            solution[free] = Fraction(1)
            for column, row in pivots.items():
                solution[column] = -row.get(free, Fraction(0))
            basis.append(solution)
    return basis


def is_negative_definite(form):
    """Tests a symmetric table by eliminating step by step and looking at the pivots."""
    work = [[Fraction(entry) for entry in row] for row in form]
    for step in range(len(work)):
        pivot = work[step][step]
        if pivot >= 0:
            return False
        for r in range(step + 1, len(work)):
            factor = work[r][step] / pivot
            work[r] = [a - factor * b for a, b in zip(work[r], work[step])]
    return True


# ---------------------------------------------------------------------------
# Quaternions, octonions and one step further
# ---------------------------------------------------------------------------

def doubled_product(x, y, square_of_new_unit=-1):
    """
    The Cayley-Dickson step: numbers of twice the size are pairs (a, b) = a + b l with
        (a + b l)(c + d l) = (a c + s conj(d) b) + (d a + b conj(c)) l,    s = l * l.
    Applied to lists of length 1, 2, 4, 8, 16. All inner steps use s = -1.
    """
    if len(x) == 1:
        return [x[0] * y[0]]
    half = len(x) // 2
    a, b, c, d = x[:half], x[half:], y[:half], y[half:]
    first = [p + square_of_new_unit * q for p, q in
             zip(doubled_product(a, c), doubled_product(conjugate(d), b))]
    second = [p + q for p, q in zip(doubled_product(d, a), doubled_product(b, conjugate(c)))]
    return first + second


def conjugate(x):
    return [x[0]] + [-entry for entry in x[1:]]


def unit(number, size=8):
    return [int(position == number) for position in range(size)]


def left_multiplication(x):
    """Table of the map y -> x y."""
    return transposed([doubled_product(x, unit(n, len(x))) for n in range(len(x))])


def right_multiplication(x):
    """Table of the map y -> y x."""
    return transposed([doubled_product(unit(n, len(x)), x) for n in range(len(x))])


LEFT = [left_multiplication(unit(u)) for u in range(8)]
RIGHT = [right_multiplication(unit(u)) for u in range(8)]


def projection_onto(algebra):
    return [[int(row == column and row in algebra) for column in range(8)] for row in range(8)]


def units_outside(algebra):
    return [u for u in range(8) if u not in algebra]


def hidden_rotations(algebra):
    """Products u v of two different units outside the algebra, as maps x -> u (v x)."""
    return [times(LEFT[u], LEFT[v]) for u, v in combinations(units_outside(algebra), 2)]


def compatible_pairs(first_algebra, second_algebra, shared_algebra):
    """
    All pairs (a, b) of infinitesimal hidden rotations with  a P = P b,
    where P is the projection onto the shared algebra. Returned as a list of (a, b).
    """
    first, second = hidden_rotations(first_algebra), hidden_rotations(second_algebra)
    projection = projection_onto(shared_algebra)
    columns = [flat(times(a, projection)) for a in first]
    columns += [flat(scaled(-1, times(projection, b))) for b in second]
    if not columns:
        return []
    found = []
    for solution in solutions(transposed(columns), len(columns)):
        a = combination(solution[:len(first)], first) if first else zero()
        b = combination(solution[len(first):], second) if second else zero()
        found.append((a, b))
    return found


def automorphisms_fixing(algebra):
    """
    Infinitesimal automorphisms D of the octonions that leave the algebra alone:
    D(x y) = D(x) y + x D(y)  and  D(x) = 0 for x in the algebra.
    """
    def position(row, column):
        return 8 * row + column

    equations = []
    for x, y in product(range(8), repeat=2):
        xy = doubled_product(unit(x), unit(y))
        for r in range(8):
            row = [0] * 64
            for n in range(8):
                row[position(r, n)] += xy[n]                 # D(x y)
                row[position(n, x)] -= RIGHT[y][r][n]        # D(x) y
                row[position(n, y)] -= LEFT[x][r][n]         # x D(y)
            equations.append(row)
    for fixed in algebra:
        for r in range(8):
            equations.append([int(n == position(r, fixed)) for n in range(64)])
    return [[solution[8 * r:8 * r + 8] for r in range(8)] for solution in solutions(equations, 64)]


# ---------------------------------------------------------------------------
# 1. The octonions
# ---------------------------------------------------------------------------

def check_octonions():
    print("\n1. The octonions")
    random.seed(1)
    lengths_multiply = True
    for _ in range(200):
        x = [random.randint(-9, 9) for _ in range(8)]
        y = [random.randint(-9, 9) for _ in range(8)]
        squared_length = lambda z: sum(entry * entry for entry in z)
        lengths_multiply &= (squared_length(doubled_product(x, y))
                             == squared_length(x) * squared_length(y))
    check("the length of a product is the product of the lengths", lengths_multiply)
    check("different imaginary units anticommute as maps, and each squares to -1",
          all(plus(times(LEFT[u], LEFT[v]), times(LEFT[v], LEFT[u]))
              == scaled(-2 if u == v else 0, identity())
              for u, v in product(range(1, 8), repeat=2)))
    triple = times(LEFT[1], times(LEFT[2], LEFT[3]))
    check("i(j(k x)) is -x on H and +x outside H, which tells the two halves apart",
          triple == [[(-1 if r in QUATERNIONS else 1) * int(r == c) for c in range(8)]
                     for r in range(8)])


# ---------------------------------------------------------------------------
# 1b. Chains of steps
# ---------------------------------------------------------------------------

def part_that_is_no_step(table):
    """What is left of a map if its best approximation by a single step is taken away."""
    coefficients = [Fraction(sum(x * y for x, y in zip(flat(table), flat(step))), 8)
                    for step in LEFT]
    return plus(table, combination(coefficients, LEFT), -1)


def check_chains():
    print("\n1b. Chains of steps")
    for name, algebra in (("R", REALS), ("C", COMPLEX), ("H", QUATERNIONS), ("O", OCTONIONS)):
        size = len(algebra)
        steps = [left_multiplication(unit(u, size)) for u in range(size)]
        reached, chains = [], steps
        for _ in range(3):
            reached.append(rank([flat(chain) for chain in chains]))
            chains = [times(step, chain) for step in steps for chain in chains]
        expected = [8, 29, 64] if name == "O" else [size] * 3
        check(f"with relations in {name}, chains of one, two and three steps span "
              f"{reached[0]}, {reached[1]} and {reached[2]} dimensions", reached == expected)
    rotations = []
    for p, q in combinations(range(8), 2):
        table = zero()
        table[p][q], table[q][p] = 1, -1
        rotations.append(table)
    leftover = [sum((flat(part_that_is_no_step(commutator(a, step))) for step in LEFT), [])
                for a in rotations]
    size = len(rotations) - rank(leftover)
    check(f"rotations after which a step is still a step: dimension {size}, as Spin(7)", size == 21)
    check("they are the products of two units, the hidden rotations of R",
          all(is_zero(part_that_is_no_step(commutator(a, step)))
              for a in hidden_rotations(REALS) for step in LEFT)
          and rank([flat(a) for a in hidden_rotations(REALS)]) == 21)


# ---------------------------------------------------------------------------
# 2. What an algebra does not notice
# ---------------------------------------------------------------------------

def check_hidden_rotations():
    print("\n2. Hidden rotations")
    for name, algebra in (("R", REALS), ("C", COMPLEX), ("H", QUATERNIONS), ("O", OCTONIONS)):
        rotations = hidden_rotations(algebra)
        outside = 8 - len(algebra)
        size = rank([flat(a) for a in rotations]) if rotations else 0
        check(f"seen from {name}: {outside} directions outside, hidden rotations have dimension {size}",
              size == outside * (outside - 1) // 2)
        check(f"seen from {name}: they commute with left multiplication by {name}",
              all(is_zero(commutator(a, LEFT[u])) for a in rotations for u in algebra))
    check("a single unit outside H is noticed: it anticommutes with i, j and k",
          all(is_zero(plus(times(LEFT[h], LEFT[a]), times(LEFT[a], LEFT[h])))
              for h in units_outside(QUATERNIONS) for a in (1, 2, 3)))


# ---------------------------------------------------------------------------
# 3. What is visible at the two ends together: 3 + 1
# ---------------------------------------------------------------------------

def visible_products():
    """
    The products of two visible units, for H at the first end and C at the second.
    Rotations use two units at the first end, boosts use one unit from each end.
    """
    rotation = {1: lambda psi: times(times(LEFT[2], LEFT[3]), psi),
                2: lambda psi: times(times(LEFT[3], LEFT[1]), psi),
                3: lambda psi: times(times(LEFT[1], LEFT[2]), psi)}
    boost = {a: (lambda psi, a=a: times(times(LEFT[a], psi), LEFT[1])) for a in (1, 2, 3)}
    return rotation, boost


def check_lorentz_group():
    print("\n3. Visible part for H at the first end and C at the second")
    matrix_units = [[[int((r, c) == (row, column)) for c in range(8)] for r in range(8)]
                    for row in range(8) for column in range(8)]

    rotation, boost = visible_products()

    def bracket_is(first, second, factor, result):
        """first(second(psi)) - second(first(psi)) = factor * result(psi) for every psi"""
        return all(plus(first(second(psi)), second(first(psi)), -1) == scaled(factor, result(psi))
                   for psi in matrix_units)

    cyclic = ((1, 2, 3), (2, 3, 1), (3, 1, 2))
    check("a rotation applied twice gives -1, a boost applied twice gives +1",
          all(rotation[a](rotation[a](psi)) == scaled(-1, psi) and boost[a](boost[a](psi)) == psi
              for a in (1, 2, 3) for psi in matrix_units))
    check("they satisfy the relations of rotations and boosts in 3 + 1 dimensions",
          all(bracket_is(rotation[a], rotation[b], 2, rotation[c])
              and bracket_is(rotation[a], boost[b], 2, boost[c])
              and bracket_is(boost[a], boost[b], -2, rotation[c]) for a, b, c in cyclic))

    def handedness(rows, sign):
        """boost = sign * (rotation, then the complex unit of the second end) on these rows"""
        chosen = [psi for psi in matrix_units if any(any(psi[r]) for r in rows)]
        return all(boost[a](psi) == scaled(sign, times(rotation[a](psi), LEFT[1]))
                   for a in (1, 2, 3) for psi in chosen)

    check("the two halves of the first end have opposite handedness",
          handedness(QUATERNIONS, 1) and handedness(units_outside(QUATERNIONS), -1))


# ---------------------------------------------------------------------------
# 4. The theorem: hidden rotations that respect what the two ends share
# ---------------------------------------------------------------------------

def check_theorem():
    print("\n4. Hidden rotations compatible with the shared algebra")
    automorphisms = {len(algebra): len(automorphisms_fixing(algebra))
                     for algebra in (REALS, COMPLEX, QUATERNIONS, OCTONIONS)}
    check("automorphisms of O that fix R, C, H, O have dimension 14, 8, 3, 0",
          automorphisms == {1: 14, 2: 8, 4: 3, 8: 0})
    units = {1: 0, 2: 1, 4: 3}             # dimension of the unit elements of R, C, H
    cases = [
        ("R and R", REALS, REALS, REALS, "space, time = 0, 0"),
        ("C and R", COMPLEX, REALS, REALS, "1, 0"),
        ("C and C", COMPLEX, COMPLEX, COMPLEX, "1, 1"),
        ("H and R", QUATERNIONS, REALS, REALS, "3, 0"),
        ("H and C", QUATERNIONS, COMPLEX, COMPLEX, "3, 1"),
        ("H and H", QUATERNIONS, QUATERNIONS, QUATERNIONS, "3, 3"),
        ("H and a C outside H", QUATERNIONS, COMPLEX_OUTSIDE_H, REALS, "3, 1"),
        ("H and another H sharing C", QUATERNIONS, OTHER_QUATERNIONS, COMPLEX, "3, 3"),
    ]
    for name, first, second, shared, visible in cases:
        found = len(compatible_pairs(first, second, shared))
        parts = (automorphisms[len(first)], automorphisms[len(second)], units[len(shared)])
        check(f"{name} ({visible}): dimension {found} = {parts[0]} + {parts[1]} + {parts[2]}",
              found == sum(parts))
    for name, algebra in (("R", REALS), ("C", COMPLEX), ("H", QUATERNIONS), ("O", OCTONIONS)):
        projection = projection_onto(algebra)
        agreeing = [plus(times(LEFT[u], projection), times(projection, LEFT[u]), -1)
                    for u in range(8)]
        check(f"multiplying by u is the same at both ends of the projection onto {name} "
              f"exactly for u in {name}",
              8 - rank(transposed([flat(t) for t in agreeing])) == len(algebra)
              and all(is_zero(agreeing[u]) for u in algebra))


# ---------------------------------------------------------------------------
# 5. The case H and C: group and charges
# ---------------------------------------------------------------------------

def trace_form(tables):
    """Table of the numbers trace(x y). Negative definite for the algebra of a compact group."""
    return [[sum(x[r][n] * y[n][r] for r in range(8) for n in range(8)) for y in tables]
            for x in tables]


def hypercharge():
    """The pair (a, b): a is x -> x i on H and 0 outside, b is i on C and -i/3 outside."""
    inside_h = projection_onto(QUATERNIONS)
    inside_c = projection_onto(COMPLEX)
    outside_c = projection_onto(units_outside(COMPLEX))
    first = times(RIGHT[1], inside_h)
    second = plus(times(LEFT[1], inside_c), times(LEFT[1], outside_c), Fraction(-1, 3))
    return first, second


def charge_count(pair, rows, columns, charge):
    """
    Real dimension of the relations with these ends that carry the given charge.
    A relation psi has charge q under the pair (a, b) if  a psi - psi b = q psi i,
    that is, if  -(a psi - psi b) i = q psi.
    """
    a, b = pair
    cells = [(r, c) for r in rows for c in columns]
    equations = []
    for row, column in cells:
        psi = [[int((r, c) == (row, column)) for c in range(8)] for r in range(8)]
        change = plus(times(a, psi), times(psi, b), -1)
        image = plus(scaled(-1, times(change, LEFT[1])), psi, -charge)
        equations.append(flat(image))
    return len(cells) - rank(equations)


def phases_on_complex_lines(table):
    """
    The octonions are four complex lines (1, i), (j, k), (l, il), (jl, kl) for the complex
    unit "multiply from the left by i". Returns the number q on each line for which the
    table acts as q times that unit.
    """
    phases = []
    for start in range(0, 8, 2):
        target = [LEFT[1][r][start] for r in range(8)]          # i times the first unit of the line
        image = [table[r][start] for r in range(8)]
        q = sum(x * y for x, y in zip(image, target))
        assert image == [q * entry for entry in target]
        phases.append(Fraction(q))
    return phases


def check_standard_model():
    print("\n5. H and C: the group and the charges of the 64 relations")
    pairs = compatible_pairs(QUATERNIONS, COMPLEX, COMPLEX)
    weak = [(a, zero()) for a in automorphisms_fixing(QUATERNIONS)]
    colour = [(zero(), b) for b in automorphisms_fixing(COMPLEX)]
    phase = [hypercharge()]
    as_row = lambda pair: flat(pair[0]) + flat(pair[1])
    everything = [as_row(pair) for pair in pairs]
    check("the 12 dimensions are 3 (first end only) + 8 (second end only) + 1 (both ends)",
          len(pairs) == 12
          and rank([as_row(p) for p in weak + colour + phase]) == 12
          and rank(everything + [as_row(p) for p in weak + colour + phase]) == 12)
    check("the parts of dimension 3 and 8 are compact and have no centre: su(2) and su(3)",
          is_negative_definite(trace_form([a for a, _ in weak]))
          and is_negative_definite(trace_form([b for _, b in colour]))
          and rank([flat(commutator(x, y)) for (x, _), (y, _) in combinations(weak, 2)]) == 3
          and rank([flat(commutator(x, y)) for (_, x), (_, y) in combinations(colour, 2)]) == 8)
    y_first, y_second = hypercharge()
    check("the single remaining part commutes with all others: a U(1)",
          all(is_zero(commutator(y_first, a)) and is_zero(commutator(y_second, b)) for a, b in pairs))

    outside_h, outside_c = units_outside(QUATERNIONS), units_outside(COMPLEX)
    third = Fraction(1, 3)
    table = [
        ("first end in H, second in C (right-handed leptons)", QUATERNIONS, COMPLEX, {0: 4, -2: 4}),
        ("first end outside H, second in C (left-handed leptons)", outside_h, COMPLEX, {-1: 8}),
        ("first end in H, second outside C (right-handed quarks)", QUATERNIONS, outside_c,
         {4 * third: 12, -2 * third: 12}),
        ("first end outside H, second outside C (left-handed quarks)", outside_h, outside_c, {third: 24}),
    ]
    for name, rows, columns, expected in table:
        found = {charge: charge_count(hypercharge(), rows, columns, charge) for charge in expected}
        listing = ", ".join(f"{charge}: {count}" for charge, count in found.items())
        check(f"{name}: hypercharge and real dimension {listing}", found == expected)
    check("SU(2) acts only on relations whose first end lies outside H",
          all(is_zero(times(a, projection_onto(QUATERNIONS))) for a, _ in weak))
    check("SU(3) acts only on relations whose second end lies outside C",
          all(is_zero(times(projection_onto(COMPLEX), b)) for _, b in colour))

    # Adding the same phase to both ends changes nothing in  a psi - psi b.
    half = Fraction(1, 2)
    at_first_end = [half * q + half for q in phases_on_complex_lines(y_first)]
    at_second_end = [half * q + half for q in phases_on_complex_lines(y_second)]
    check("half the hypercharge plus a common 1/2 is 1, 0, 1/2, 1/2 at the first end "
          "and 1, 1/3, 1/3, 1/3 at the second",
          at_first_end == [1, 0, half, half] and at_second_end == [1, third, third, third])


# ---------------------------------------------------------------------------
# 6. By degree: C turned out of H
# ---------------------------------------------------------------------------

def check_turning_the_complex_numbers():
    """
    What happens to hypercharge if C is turned out of H by an angle?
    The turned copy of C is spanned by 1 and  i' = cosine * i + sine * l.  The part that both
    ends still share is described by the relation that projects first onto it and then onto H.
    Cosine and sine are taken from right triangles with whole sides, so they are fractions.
    """
    print("\n6. C turned out of H by an angle")
    onto_h = projection_onto(QUATERNIONS)
    phase_at_first_end = times(RIGHT[1], onto_h)
    fades_as_expected = True
    for short, long, hypotenuse in ((0, 1, 1), (3, 4, 5), (5, 12, 13), (9, 40, 41), (4, 3, 5), (1, 0, 1)):
        cosine, sine = Fraction(long, hypotenuse), Fraction(short, hypotenuse)
        turned_i = [0, cosine, 0, 0, sine, 0, 0, 0]
        onto_turned_c = [[int(r == c == 0) + turned_i[r] * turned_i[c] for c in range(8)] for r in range(8)]
        outside = plus(identity(), onto_turned_c, -1)
        left_by_turned_i = left_multiplication(turned_i)
        phase_at_second_end = plus(times(left_by_turned_i, onto_turned_c),
                                   times(left_by_turned_i, outside), Fraction(-1, 3))
        shared = times(onto_h, onto_turned_c)
        mismatch = plus(times(phase_at_first_end, shared), times(shared, phase_at_second_end), -1)
        # Expected: 1 goes to (1 - cosine) i,  i' goes to (1 - cosine) 1,  all else to 0.
        expected = [[(1 - cosine) * (int(r == 1 and c == 0) + int(r == 0) * turned_i[c])
                     for c in range(8)] for r in range(8)]
        fades_as_expected &= mismatch == expected
    check("if both ends turn by the same phase, what they share changes by the factor 1 - cos(angle)",
          fades_as_expected)


# ---------------------------------------------------------------------------
# 7. Products with one hidden unit from each end
# ---------------------------------------------------------------------------

def hidden_products():
    """
    The 45 products of two hidden directions, for H at the first end and C at the second.
    Directions 0 to 3 are the units outside H, directions 4 to 9 the units outside C.
    Returns a list of pairs (change, turn):
        change  is what the product does to a relation psi (a function),
        turn    is what it does to the ten directions themselves (a 10 x 10 table).
    A direction counts -1 at the first end and +1 at the second, so a turn is a rotation
    if both directions belong to the same end and a boost if they do not.
    The 21 products within one end come first.
    """
    outside_h, outside_c = units_outside(QUATERNIONS), units_outside(COMPLEX)
    counts = [-1] * 4 + [1] * 6

    def turn(p, q, sign):
        table = zero(10)
        table[p][q], table[q][p] = sign * counts[q], -sign * counts[p]
        return table

    products = []
    for p, q in combinations(range(4), 2):
        a = times(LEFT[outside_h[p]], LEFT[outside_h[q]])
        products.append((lambda psi, a=a: times(a, psi), turn(p, q, 1)))
    for p, q in combinations(range(6), 2):
        b = times(LEFT[outside_c[p]], LEFT[outside_c[q]])
        products.append((lambda psi, b=b: scaled(-1, times(psi, b)), turn(4 + p, 4 + q, -1)))
    for p, q in product(range(4), range(6)):
        u, v = LEFT[outside_h[p]], LEFT[outside_c[q]]
        products.append((lambda psi, u=u, v=v: times(times(u, psi), v), turn(p, 4 + q, -1)))
    return products


def where_entries_go(change):
    """
    A product of units sends a table with a single 1 to a table with a single 1 or -1.
    It is therefore described completely by noting, for each of the 64 entries,
    where it goes and with which sign. Returns a list of 64 pairs (target, sign).
    """
    moves = []
    for row, column in product(range(8), repeat=2):
        image = flat(change([[int((r, c) == (row, column)) for c in range(8)] for r in range(8)]))
        targets = [n for n, entry in enumerate(image) if entry]
        assert len(targets) == 1
        moves.append((targets[0], image[targets[0]]))
    return moves


def one_after_the_other(second, first):
    """The combined moves of doing first and then second."""
    combined = []
    for middle, first_sign in first:
        target, second_sign = second[middle]
        combined.append((target, first_sign * second_sign))
    return combined


def with_sign(sign, moves):
    return [(target, sign * old_sign) for target, old_sign in moves]


def same_brackets(moves, turns):
    """
    Tests that the turns are a faithful picture of the products described by the moves:
    where two turns commute the products commute, and where the bracket of two turns is
    plus or minus a third turn, the bracket of the products is plus or minus twice the third.
    """
    known = {tuple(flat(t)): (number, 1) for number, t in enumerate(turns)}
    known.update({tuple(flat(scaled(-1, t))): (number, -1) for number, t in enumerate(turns)})
    for i, j in combinations(range(len(turns)), 2):
        bracket = commutator(turns[i], turns[j])
        i_after_j = one_after_the_other(moves[i], moves[j])
        j_after_i = one_after_the_other(moves[j], moves[i])
        if is_zero(bracket):
            agrees = i_after_j == j_after_i
        else:
            third, sign = known[tuple(flat(bracket))]
            agrees = i_after_j == with_sign(-1, j_after_i) == with_sign(sign, moves[third])
        if not agrees:
            return False
    return True


def check_mixed_products():
    print("\n7. One hidden unit from each end")
    changes, turns = zip(*hidden_products())
    within_one_end = 21
    some_relation = [[(3 * r + 5 * c + r * c) % 7 - 3 for c in range(8)] for r in range(8)]
    check("applied twice, products within one end give -1 and products between the ends +1",
          all(change(change(some_relation)) == scaled(-1 if n < within_one_end else 1, some_relation)
              for n, change in enumerate(changes)))
    moves = [where_entries_go(change) for change in changes]
    rotation, boost = visible_products()
    visible_moves = [where_entries_go(change) for change in (*rotation.values(), *boost.values())]
    check("all 45 commute with the rotations and boosts of 3 + 1 dimensions",
          all(one_after_the_other(hidden, visible) == one_after_the_other(visible, hidden)
              for hidden in moves for visible in visible_moves))
    outside_unit = where_entries_go(lambda psi: times(LEFT[4], psi))
    check("a single outside unit does not commute with the boosts",
          all(one_after_the_other(outside_unit, visible) != one_after_the_other(visible, outside_unit)
              for visible in visible_moves[3:]))
    check("the 45 products turn ten directions, four of one kind and six of the other: so(4,6)",
          rank([flat(t) for t in turns]) == 45 and same_brackets(moves, turns))

    # Which combinations leave the projection onto C in place?
    projection = projection_onto(COMPLEX)
    effect = transposed([flat(change(projection)) for change in changes])
    compatible = [combination(solution, turns) for solution in solutions(effect, len(changes))]
    preserving = within_one_end - rank([row[:within_one_end] for row in effect])
    check(f"compatible with the projection onto C: dimension {len(compatible)}, "
          f"of which {preserving} preserve lengths", (len(compatible), preserving) == (24, 12))

    # su(2,3) consists of the turns that commute with a complex unit and have complex trace
    # zero. It has dimension 24, so it is enough to find the complex unit.
    equations = []
    for t in compatible:
        for r, c in product(range(10), repeat=2):
            row = [0] * 100
            for n in range(10):
                row[10 * r + n] += t[n][c]
                row[10 * n + c] -= t[r][n]
            equations.append(row)
    commuting = [[solution[10 * r:10 * r + 10] for r in range(10)]
                 for solution in solutions(equations, 100)]

    def trace(table):
        return sum(table[n][n] for n in range(len(table)))

    without_trace = [plus(t, identity(10), -Fraction(trace(t), 10)) for t in commuting]
    complex_unit = next(t for t in without_trace if not is_zero(t))
    square = times(complex_unit, complex_unit)
    check("exactly one complex unit commutes with these 24, so the ten directions are five complex ones",
          len(commuting) == 2 and square[0][0] < 0
          and square == scaled(square[0][0], identity(10)))
    check("their complex trace is zero, so they are all of su(2,3)",
          rank([flat(t) for t in compatible]) == 24
          and all(trace(times(complex_unit, t)) == 0 == trace(t) for t in compatible))


# ---------------------------------------------------------------------------
# 8. The finite algebra of noncommutative geometry
# ---------------------------------------------------------------------------

def check_finite_algebra():
    print("\n8. Pairs of maps instead of rotations")

    def commuting_with(algebra):
        """All maps that commute with left multiplication by the algebra."""
        equations = []
        for u in algebra[1:]:
            for r, c in product(range(8), repeat=2):
                row = [0] * 64
                for n in range(8):
                    row[8 * r + n] += LEFT[u][n][c]
                    row[8 * n + c] -= LEFT[u][r][n]
                equations.append(row)
        return [[solution[8 * r:8 * r + 8] for r in range(8)] for solution in solutions(equations, 64)]

    first, second = commuting_with(QUATERNIONS), commuting_with(COMPLEX)
    check("maps not noticed by H: dimension 8 (H + H). Maps not noticed by C: 32 (4 x 4 over C)",
          (len(first), len(second)) == (8, 32))
    projection = projection_onto(COMPLEX)
    columns = [flat(times(a, projection)) + flat(times(transposed(a), projection)) for a in first]
    columns += [flat(scaled(-1, times(projection, b))) + flat(scaled(-1, times(projection, transposed(b))))
                for b in second]
    size = len(columns) - rank(transposed(columns))
    check(f"pairs with a P = P b, also for the transposed maps: dimension {size} = 2 + 4 + 18, "
          "as C + H + M3(C)", size == 24)


# ---------------------------------------------------------------------------
# 9 and 10. The two halves, what connects them, and electric charge
# ---------------------------------------------------------------------------

def relation_between(x, y):
    """
    The relation of the perspective reached by the step x to the one reached by y, if all
    triangles close that the common starting point takes part in. Lengths are not divided out.
    """
    return doubled_product(conjugate(x), y)


def check_two_patches():
    print("\n9. The two halves of the first end")
    random.seed(4)
    in_h = first_closes = reversed_closes = turning_unnoticed = turning_noticed = True
    given_order_fails = False
    turn = [Fraction(entry, 2) for entry in (1, 1, 1, 1)]                 # a quaternion of length one
    for _ in range(50):
        a, b, c = ([random.randint(-5, 5) for _ in range(4)] for _ in range(3))
        first = [q + [0] * 4 for q in (a, b, c)]                          # steps inside H
        second = [[0] * 4 + q for q in (a, b, c)]                         # steps outside H
        turned = [[0] * 4 + doubled_product(turn, q) for q in (a, b, c)]
        length = sum(entry * entry for entry in b)                        # squared, of the middle step

        def way_through_the_middle(patch, in_order):
            one, two = relation_between(patch[0], patch[1]), relation_between(patch[1], patch[2])
            return doubled_product(one, two) if in_order else doubled_product(two, one)

        def direct(patch):
            return [length * entry for entry in relation_between(patch[0], patch[2])]

        in_h &= not any(relation_between(second[0], second[1])[4:])
        first_closes &= way_through_the_middle(first, True) == direct(first)
        reversed_closes &= way_through_the_middle(second, False) == direct(second)
        given_order_fails |= way_through_the_middle(second, True) != direct(second)
        turning_unnoticed &= relation_between(turned[0], turned[1]) == relation_between(second[0], second[1])
        turning_noticed &= (relation_between(first[0], turned[1]) != relation_between(first[0], second[1])
                            or not any(a) or not any(b))
    check("perspectives reached by steps outside H are related to each other by quaternions", in_h)
    sides = all(doubled_product(p + [0] * 4, q + [0] * 4) == doubled_product(p, q) + [0] * 4
                and doubled_product(p + [0] * 4, [0] * 4 + q) == [0] * 4 + doubled_product(q, p)
                for p in (unit(n, 4) for n in range(4)) for q in (unit(n, 4) for n in range(4)))
    check("a step in H multiplies x from the left and in y l the quaternion y from the right", sides)
    check("triangles close in the first patch, and in the second with the order of the steps reversed",
          first_closes and reversed_closes and given_order_fails)
    check("turning the second patch as a whole changes no relation inside it, but those between the "
          "patches", turning_unnoticed and turning_noticed)

    # maps from H to the four directions outside that commute with the rotations of space
    rotations = [times(LEFT[2], LEFT[3]), times(LEFT[3], LEFT[1]), times(LEFT[1], LEFT[2])]
    entries = []
    for row, column in product(range(4, 8), range(4)):
        table = zero()
        table[row][column] = 1
        entries.append(table)
    noticed = [sum((flat(commutator(table, turn_of_space)) for turn_of_space in rotations), [])
               for table in entries]
    scalars = [combination(solution, entries)
               for solution in solutions(transposed(noticed), len(entries))]
    steps = [times(LEFT[h], projection_onto(QUATERNIONS)) for h in units_outside(QUATERNIONS)]
    check("the maps from one half to the other that no rotation changes are the four steps outside H",
          len(scalars) == 4 and rank([flat(m) for m in scalars + steps]) == 4)

    # P is the right-handed neutrino, and phi P a left-handed lepton
    neutrino = projection_onto(COMPLEX)
    leptons = {h: times(LEFT[h], neutrino) for h in units_outside(QUATERNIONS)}
    behaves_alike = all(
        plus(times(a, leptons[h]), times(leptons[h], b), -1)
        == times(commutator(a, LEFT[h]), neutrino)
        for a, b in compatible_pairs(QUATERNIONS, COMPLEX, COMPLEX) for h in leptons)
    check("the four steps outside H make four left-handed leptons from P, and these behave under the "
          "group exactly as the steps do",
          rank([flat(lepton) for lepton in leptons.values()]) == 4 and behaves_alike)


def check_mass():
    print("\n9b. The four directions outside H")
    outside_h = units_outside(QUATERNIONS)
    inside, outside = projection_onto(QUATERNIONS), projection_onto(outside_h)
    check("a unit outside H exchanges the two halves of the first end, so it flips handedness",
          all(is_zero(times(times(p, LEFT[h]), p)) for h in outside_h for p in (inside, outside)))
    random.seed(2)
    w = [0] + [random.randint(-9, 9) for _ in range(7)]
    table = left_multiplication(w)
    check("for w = momentum in Im H + Higgs outside H:  w (w x) = -(|p|^2 + |phi|^2) x",
          times(table, table) == scaled(-sum(entry * entry for entry in w), identity()))

    def common_solutions(first_step, second_step):
        """The number of dimensions of all psi with  first_step psi = psi second_step."""
        at_first, at_second = left_multiplication(first_step), left_multiplication(second_step)
        rows = []
        for row, column in product(range(8), repeat=2):
            equation = [0] * 64
            for n in range(8):
                equation[8 * n + column] += at_first[row][n]
                equation[8 * row + n] -= at_second[n][column]
            rows.append(equation)
        return 64 - rank(rows)

    # p = 2i, phi = 2l + il, so |p|^2 + |phi|^2 = 9; at the second end E i with E = 3, or
    # E = 1 and chi = 2j + 2k with |chi|^2 = 8
    p_and_phi = [0, 2, 0, 0, 2, 1, 0, 0]
    check("(p + phi) psi = psi (E i + chi) has solutions for E^2 = |p|^2 + |phi|^2 - |chi|^2",
          common_solutions(p_and_phi, [0, 3, 0, 0, 0, 0, 0, 0]) == 32
          and common_solutions(p_and_phi, [0, 1, 2, 2, 0, 0, 0, 0]) == 32)
    check("and none for another E",
          common_solutions(p_and_phi, [0, 2, 0, 0, 0, 0, 0, 0]) == 0
          and common_solutions(p_and_phi, [0, 3, 2, 2, 0, 0, 0, 0]) == 0)

    def turned(a, h):
        """Coefficients of the commutator [a, h] in terms of the four units outside H."""
        change = commutator(a, LEFT[h])
        coefficients = [Fraction(sum(x * y for x, y in zip(flat(change), flat(LEFT[g]))), 8)
                        for g in outside_h]
        assert is_zero(plus(change, combination(coefficients, [LEFT[g] for g in outside_h]), -1))
        return coefficients

    y_first, _ = hypercharge()
    turn = [turned(y_first, h) for h in outside_h]
    check("hypercharge turns the four directions with charge +1 or -1",
          times(turn, turn) == scaled(-1, identity(4)))
    weak = [[turned(a, h) for h in outside_h] for a in automorphisms_fixing(QUATERNIONS)]
    check("the weak group acts on them without a fixed direction: one doublet",
          rank([flat(t) for t in weak]) == 3 and rank([row for t in weak for row in transposed(t)]) == 4)


def third_weak_generator():
    """The table that turns y l into (-i y) l / 2 for a quaternion y and leaves H alone."""
    table = zero()
    for y in range(4):
        minus_i_times_y = [-entry for entry in doubled_product(unit(1, 4), unit(y, 4))]
        for r in range(4):
            table[4 + r][4 + y] = Fraction(minus_i_times_y[r], 2)
    return table


def check_electric_charge():
    print("\n10. One marked direction outside H")
    # Mark one of the four directions, l, and keep only the pairs that leave it in place.
    pairs = compatible_pairs(QUATERNIONS, COMPLEX, COMPLEX)
    moved = [flat(commutator(a, LEFT[4])) for a, _ in pairs]
    check("with one direction outside H marked, 9 = 8 + 1 of the 12 dimensions remain",
          len(pairs) - rank(moved) == 9)
    # Electric charge is the third weak generator (a_weak, 0) plus half the hypercharge.
    half = Fraction(1, 2)
    y_first, y_second = hypercharge()
    a_weak = third_weak_generator()
    electric = (plus(a_weak, y_first, half), scaled(half, y_second))
    check("the third weak generator belongs to the weak group",
          rank([flat(a) for a in automorphisms_fixing(QUATERNIONS)] + [flat(a_weak)]) == 3)
    check("electric charge leaves the marked direction in place",
          is_zero(commutator(electric[0], LEFT[4])))
    third = Fraction(1, 3)
    everything = range(8)
    lepton_charges = {q: charge_count(electric, everything, COMPLEX, q) for q in (0, -1)}
    quark_charges = {q: charge_count(electric, everything, units_outside(COMPLEX), q)
                     for q in (2 * third, -third)}
    check("electric charges: leptons 0 and -1 (8 each), quarks 2/3 and -1/3 (24 each)",
          lepton_charges == {0: 8, -1: 8} and quark_charges == {2 * third: 24, -third: 24})

    def sum_of_squares(charges):
        return sum(charge * charge * count for charge, count in charges.items())

    def weak_charges(columns):
        return {q: charge_count((a_weak, zero()), everything, columns, q) for q in (half, -half)}

    lepton_part = sum_of_squares(weak_charges(COMPLEX)), sum_of_squares(lepton_charges)
    quark_part = sum_of_squares(weak_charges(units_outside(COMPLEX))), sum_of_squares(quark_charges)
    check("at equal strengths the squared sine of the mixing angle is 3/8 over all relations "
          "and 1/4 over the leptons alone",
          Fraction(lepton_part[0] + quark_part[0]) / (lepton_part[1] + quark_part[1]) == Fraction(3, 8)
          and Fraction(lepton_part[0]) / lepton_part[1] == Fraction(1, 4))


# ---------------------------------------------------------------------------
# 11. Three places where a three could come from
# ---------------------------------------------------------------------------

def triality_images(a):
    """
    The same infinitesimal rotation of 8 dimensions acting on vectors, spinors and
    conjugate spinors. The input is its action on spinors, a sum of products of units.
    """
    planes = list(combinations(range(8), 2))
    half = Fraction(1, 2)
    spinor, conjugate_spinor, vector = [], [], []
    for u, v in planes:
        bar_u = left_multiplication(conjugate(unit(u)))
        bar_v = left_multiplication(conjugate(unit(v)))
        spinor.append(scaled(half, times(bar_u, LEFT[v])))
        conjugate_spinor.append(scaled(half, times(LEFT[u], bar_v)))
        turn = zero()
        turn[u][v], turn[v][u] = 1, -1
        vector.append(turn)
    # The 28 spinor tables are orthogonal to each other with squared length 2.
    coefficients = [Fraction(sum(x * y for x, y in zip(flat(a), flat(s)))) / 2 for s in spinor]
    assert combination(coefficients, spinor) == [[Fraction(e) for e in row] for row in a]
    return tuple(combination(coefficients, tables) for tables in (vector, spinor, conjugate_spinor))


def check_generations():
    print("\n11. Three generations: where the chain stops")
    weak_and_colour = automorphisms_fixing(QUATERNIONS) + automorphisms_fixing(COMPLEX)
    alike = True
    for a in weak_and_colour:
        vector, spinor, conjugate_spinor = triality_images(a)
        alike &= vector == spinor == conjugate_spinor
    check("triality: weak and colour act by the same table on all three spaces", alike)

    def power_traces(a):
        square = times(a, a)
        fourth = times(square, square)
        return tuple(sum(t[n][n] for n in range(8)) for t in (square, fourth))

    _, y_second = hypercharge()
    vector, spinor, conjugate_spinor = triality_images(y_second)
    check("triality: hypercharge agrees on the two spinor spaces and differs on the vectors",
          power_traces(spinor) == power_traces(conjugate_spinor) != power_traces(vector))
    turn = scaled(Fraction(1, 2), times(LEFT[2], LEFT[3]))
    vector, spinor, conjugate_spinor = triality_images(turn)
    check("triality: a rotation of space has spin 1/2 on the spinors and spin 0 and 1 on the vectors",
          times(spinor, spinor) == scaled(Fraction(-1, 4), identity())
          and times(times(vector, vector), vector) == scaled(-1, vector))

    def meet_in_the_product(a):
        """
        Tests the rule  image(w x) = (turned w) x + w (turned x)  for all units w and x,
        where w is turned as a vector, x as a spinor and w x as a conjugate spinor.
        """
        vector, spinor, conjugate_spinor = triality_images(a)
        for w in range(8):
            turned_w = combination([vector[r][w] for r in range(8)], LEFT)
            if times(conjugate_spinor, LEFT[w]) != plus(turned_w, times(LEFT[w], spinor)):
                return False
        return True

    all_rotations = hidden_rotations(REALS) + [scaled(1, LEFT[u]) for u in range(1, 8)]
    check("triality: a direction w, what it acts on and the result w x are the three kinds, "
          "for all 28 rotations of eight dimensions",
          rank([flat(a) for a in all_rotations]) == 28
          and all(meet_in_the_product(a) for a in all_rotations))

    # Sedenions a + b w. The new unit w is stretched so that w w = -3. The directions at
    # 0, 60 and 120 degrees are then (1, 0), (1, 1)/2 and (-1, 1)/2 without square roots.
    def sedenion_product(x, y):
        return doubled_product(x, y, square_of_new_unit=-3)

    half = Fraction(1, 2)
    directions = {"0": (Fraction(1), Fraction(0)), "60": (half, half), "120": (-half, half),
                  "90, for comparison": (Fraction(0), Fraction(1)),
                  "45, for comparison": (Fraction(3), Fraction(1))}

    def octonions_along(direction):
        """The number 1 and the seven imaginary units, turned from O towards O w."""
        along, across = direction
        copy = [unit(0, 16)]
        for u in range(1, 8):
            element = [Fraction(0)] * 16
            element[u], element[8 + u] = along, across
            copy.append(element)
        return copy

    def is_closed(copy):
        products = [sedenion_product(x, y) for x, y in product(copy, repeat=2)]
        return rank(copy + products) == 8

    closed = {name: is_closed(octonions_along(direction)) for name, direction in directions.items()}
    check("sedenions: the directions at 0, 60 and 120 degrees are closed under multiplication, "
          "those at 45 and 90 are not",
          [closed[name] for name in ("0", "60", "120")] == [True] * 3
          and not any(closed[name] for name in closed if "comparison" in name))
    copies = [octonions_along(directions[name]) for name in ("0", "60", "120")]
    relations = [[x * y for x in first for y in second]
                 for copy in copies for first, second in product(copy, repeat=2)]
    size = rank(relations)
    check(f"sedenions: the three sets of 64 relations span {size} of 192 dimensions", size == 176)

    def on_both_halves(a, x):
        apply = lambda part: [sum(a[r][n] * part[n] for n in range(8)) for r in range(8)]
        return apply(x[:8]) + apply(x[8:])

    extends = True
    for a in weak_and_colour:
        for x, y in product([unit(n, 16) for n in range(16)], repeat=2):
            left_side = on_both_halves(a, sedenion_product(x, y))
            right_side = [p + q for p, q in zip(sedenion_product(on_both_halves(a, x), y),
                                                sedenion_product(x, on_both_halves(a, y)))]
            extends &= left_side == right_side
    check("sedenions: weak and colour extend to symmetries of the whole", extends)


if __name__ == "__main__":
    check_octonions()
    check_chains()
    check_hidden_rotations()
    check_lorentz_group()
    check_theorem()
    check_standard_model()
    check_turning_the_complex_numbers()
    check_mixed_products()
    check_finite_algebra()
    check_two_patches()
    check_mass()
    check_electric_charge()
    check_generations()
    print("\nAll checks passed." if all_checks_passed else "\nSome checks FAILED.")
