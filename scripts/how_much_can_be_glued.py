"""
How much can be glued: exact checks
===================================

Companion to the note "How Much Can Be Glued". The theorem of the note is proved there,
and its steps are checked in lean/HowMuchCanBeGlued.lean. This script checks the examples
and the counts. All numbers are whole numbers or fractions, so nothing depends on rounding.

Nothing has to be installed. Run it with

    python3 how_much_can_be_glued.py

Each line of the output is one check and starts with "ok" or "FAILED".

How things are written down
---------------------------
* A relation with d values is a list of d numbers, one for each value.
* closing(x, y) is the relation with which x and y close a triangle. It is the product of
  the real numbers (d = 1), complex numbers (2), quaternions (4) and octonions (8), made
  one from the other by doubling. Doubling once more gives the sedenions (16), with which
  something is lost.
* A single value is a whole number from 0 to d - 1, read as a row of yes/no distinctions.
  Two values are compared distinction by distinction, which is  a ^ b  in Python. The
  value 0, no difference, is the reference.
* A table gives for each two values a and b the sign +1 if they close with the value
  a ^ b, and -1 if they contradict it.
"""

from fractions import Fraction
from itertools import combinations, permutations, product
import random

all_checks_passed = True


def check(description, passed):
    """Print one line of the report and remember whether anything failed."""
    global all_checks_passed
    all_checks_passed = all_checks_passed and bool(passed)
    print(("ok      " if passed else "FAILED  ") + description)


# ---------------------------------------------------------------------------
# Relations and how they close
# ---------------------------------------------------------------------------

def backwards(x):
    """The same relation seen from its other end: all values but the reference change sign."""
    return [x[0]] + [-entry for entry in x[1:]]


def plus(x, y, factor=1):
    return [a + factor * b for a, b in zip(x, y)]


def closing(x, y):
    """The relation with which x and y close, by doubling: (a, b)(c, d) = (ac - d*b, da + bc*)."""
    if len(x) == 1:
        return [x[0] * y[0]]
    half = len(x) // 2
    a, b, c, d = x[:half], x[half:], y[:half], y[half:]
    return (plus(closing(a, c), closing(backwards(d), b), -1)
            + plus(closing(d, a), closing(b, backwards(c))))


def overlap(x, y):
    """The inner product. Zero means that x and y can be told apart completely."""
    return sum(a * b for a, b in zip(x, y))


def value(number, size):
    """The relation that has one single value."""
    return [int(position == number) for position in range(size)]


def table_by_doubling(size):
    """The signs with which single values close."""
    values = [value(number, size) for number in range(size)]
    return [[closing(values[a], values[b])[a ^ b] for b in range(size)] for a in range(size)]


TABLE = {size: table_by_doubling(size) for size in (1, 2, 4, 8, 16)}


# ---------------------------------------------------------------------------
# Squares: two values on one side meet two on another
# ---------------------------------------------------------------------------

def squares(size):
    """All sets of four triangles in which a and a2 meet b and b2, where the triangles
    (a, b) and (a2, b2) have the same third value, and so have (a, b2) and (a2, b)."""
    found = []
    for a, a2 in combinations(range(size), 2):
        for b in range(size):
            b2 = a ^ b ^ a2
            if b < b2:
                found.append(((a, b), (a2, b2), (a, b2), (a2, b)))
    return found


def contradictions(table, triangles):
    return sum(table[a][b] == -1 for a, b in triangles)


def nothing_is_lost(table):
    """The law of the square: an odd number of contradictions in every square."""
    return all(contradictions(table, square) % 2 == 1 for square in squares(len(table)))


def check_four_cases():
    print("\nThe four cases")
    for size, table in TABLE.items():
        values = [value(number, size) for number in range(size)]
        check(f"{size} values: two single values close with a single value or its opposite",
              all(closing(values[a], values[b]) == [table[a][b] * entry for entry in values[a ^ b]]
                  for a in range(size) for b in range(size)))

    def lengths_are_kept(size):
        """Lengths are kept for all relations if this holds for all single values."""
        values = [value(number, size) for number in range(size)]
        closed = [[closing(x, y) for y in values] for x in values]
        return all(overlap(closed[a][b], closed[a2][b2]) + overlap(closed[a][b2], closed[a2][b])
                   == 2 * (a == a2) * (b == b2)
                   for a, a2, b, b2 in product(range(size), repeat=4))

    kept = {size: lengths_are_kept(size) for size in TABLE}
    check("lengths are kept with 1, 2, 4 and 8 values, and not with 16 made by doubling",
          kept == {1: True, 2: True, 4: True, 8: True, 16: False})
    check("every square has an odd number of contradictions in the same cases",
          {size: nothing_is_lost(table) for size, table in TABLE.items()} == kept)

    table, size = TABLE[16], 16
    even = [square for square in squares(size) if contradictions(table, square) % 2 == 0]
    vanishing = 0
    for (a, b), (a2, b2), _, _ in even:
        first = plus(value(a, size), value(a2, size))
        second = plus(value(b, size), value(b2, size), -table[a][b] * table[a2][b2])
        vanishing += not any(closing(first, second))
    check(f"16 values by doubling: {len(even)} of {len(squares(size))} squares have an even number, "
          "and in each of these two mixtures close to nothing", len(even) == vanishing == 168)


# ---------------------------------------------------------------------------
# All tables, and what can be changed by renaming
# ---------------------------------------------------------------------------
#
# A sign is written as a bit, 1 for a contradiction. "Odd number of contradictions" is then
# a linear equation between bits. An equation is a whole number: bit number a * size + b
# says whether the triangle (a, b) takes part, and the highest bit is the right-hand side.

def equation(triangles, odd, size):
    result = int(odd) << (size * size)
    for a, b in triangles:
        result ^= 1 << (a * size + b)
    return result


def solve(equations, size):
    """Returns (is there a solution, number of independent equations)."""
    unknowns = (1 << (size * size)) - 1
    reduced = {}
    for current in equations:
        while current & unknowns:
            lead = (current & unknowns).bit_length()
            if lead not in reduced:
                reduced[lead] = current
                break
            current ^= reduced[lead]
        else:
            if current:
                return False, len(reduced)
    return True, len(reduced)


def square_equations(size):
    return [equation(square, True, size) for square in squares(size)]


def renamings(size):
    """Independent ways to change signs by calling a relation by the name of its opposite,
    on any of the three sides."""
    changes = []
    for number in range(size):
        changes.append(equation([(number, b) for b in range(size)], False, size))
        changes.append(equation([(a, number) for a in range(size)], False, size))
        changes.append(equation([(a, a ^ number) for a in range(size)], False, size))
    return solve(changes, size)[1]


def check_tables():
    print("\nAll tables, and what can be changed by renaming")
    for size in (1, 2, 4, 8, 16):
        possible, independent = solve(square_equations(size), size)
        if size == 16:
            check("16 values: no table has an odd number of contradictions in every square",
                  not possible)
            continue
        tables = size * size - independent
        check(f"{size} values: such tables exist, and any two of them differ only by names "
              f"(2 to the {tables} tables, 2 to the {renamings(size)} renamings)",
              possible and tables == renamings(size))

    def can_be_arranged(size, wanted):
        return solve(square_equations(size) + wanted(size), size)[0]

    def no_contradiction(size):
        return [equation([(a, b)], False, size) for a, b in product(range(size), repeat=2)]

    def order_is_free(size):
        return [equation([(a, b), (b, a)], False, size) for a, b in product(range(size), repeat=2)]

    def grouping_is_free(size):
        return [equation([(a, b), (a ^ b, c), (b, c), (a, b ^ c)], False, size)
                for a, b, c in product(range(size), repeat=3)]

    for name, wanted, largest in (("no contradiction at all", no_contradiction, 1),
                                  ("the order does not matter", order_is_free, 2),
                                  ("the grouping does not matter", grouping_is_free, 4)):
        arranged = [size for size in (1, 2, 4, 8) if can_be_arranged(size, wanted)]
        check(f"names can be chosen so that {name}: with at most {largest} values",
              arranged == [size for size in (1, 2, 4, 8) if size <= largest])


# ---------------------------------------------------------------------------
# Units
# ---------------------------------------------------------------------------

def independent(*units):
    """None of the values can be made from the others."""
    made = {0}
    for unit in units:
        if unit in made:
            return False
        made |= {unit ^ other for other in made}
    return True


def regrouping_sign(table, a, b, c):
    """+1 if (ab)c and a(bc) agree, -1 if they are opposite."""
    return table[a][b] * table[a ^ b][c] * table[b][c] * table[a][b ^ c]


def check_units():
    print("\nUnits")
    table, units = TABLE[8], range(1, 8)
    check("8 values: every unit closed with itself gives the opposite of the reference",
          all(table[a][a] == -1 for a in units))
    check("8 values: exchanging two different units changes the sign",
          all(table[a][b] == -table[b][a] for a, b in permutations(units, 2)))
    triples = list(product(units, repeat=3))
    changing = [triple for triple in triples if regrouping_sign(table, *triple) == -1]
    check(f"8 values: regrouping changes the sign for the {len(changing)} ordered triples of "
          "independent units and for no others",
          changing == [triple for triple in triples if independent(*triple)]
          and len(changing) == 168)

    # From ((ab)c)d to a(b(cd)) in two steps, and in three.
    quadruples = [units for units in product(range(1, 16), repeat=4) if independent(*units)]
    check(f"16 values: for all {len(quadruples)} ordered quadruples of independent units, both the "
          "two steps and the three steps regroup independent units each time",
          len(quadruples) == 20160 and
          all(independent(a ^ b, c, d) and independent(a, b, c ^ d)
              and independent(a, b, c) and independent(a, b ^ c, d) and independent(b, c, d)
              for a, b, c, d in quadruples))


# ---------------------------------------------------------------------------
# Four and five perspectives
# ---------------------------------------------------------------------------

def rank(rows):
    """Number of independent rows, by Gaussian elimination with fractions."""
    rows = [[Fraction(entry) for entry in row] for row in rows]
    found = 0
    for column in range(len(rows[0])):
        lead = next((r for r in range(found, len(rows)) if rows[r][column]), None)
        if lead is None:
            continue
        rows[found], rows[lead] = rows[lead], rows[found]
        for r in range(found + 1, len(rows)):
            factor = rows[r][column] / rows[found][column]
            if factor:
                rows[r] = plus(rows[r], rows[found], -factor)
        found += 1
    return found


def difference_of_groupings(x, y, z):
    return plus(closing(closing(x, y), z), closing(x, closing(y, z)), -1)


def check_references():
    print("\nReferences that one perspective can turn without the others")
    for size, expected in ((1, 1), (2, 2), (4, 4), (8, 1)):
        # all u with (x u) y = x (u y): one row for each value that u can have
        noticed = [[entry for x in range(size) for y in range(size)
                    for entry in difference_of_groupings(value(x, size), value(u, size), value(y, size))]
                   for u in range(size)]
        free = size - rank(noticed)
        check(f"{size} values: they fill {free} of {size} dimensions", free == expected)


def check_perspectives():
    print("\nFour and five perspectives")
    numbers = random.Random(2026)

    def some_relation(size):
        return [numbers.randint(-9, 9) for _ in range(size)]

    # x, y, z relate three perspectives to a fourth one. The relation of the first to the
    # second is x and then y backwards, and so on around the triangle of the three.
    def twice_the_closing(x, y, z):
        around = closing(closing(closing(x, backwards(y)), closing(y, backwards(z))),
                         closing(z, backwards(x)))
        return 2 * around[0]

    def twice_the_lengths(x, y, z):
        return 2 * overlap(x, x) * overlap(y, y) * overlap(z, z)

    for size in (1, 2, 4, 8):
        agrees = closes = True
        for _ in range(200):
            x, y, z = (some_relation(size) for _ in range(3))
            difference = difference_of_groupings(x, y, z)
            agrees &= (twice_the_closing(x, y, z)
                       == twice_the_lengths(x, y, z) - overlap(difference, difference))
            closes &= twice_the_closing(x, y, z) == twice_the_lengths(x, y, z)
        check(f"{size} values: the fourth triangle closes to the degree 1 - |(xy)z - x(yz)|²/2"
              + (", and so completely" if size < 8 else ", and not always completely"),
              agrees and closes == (size < 8))

    # Four perspectives 0, 1, 2, 3 in a row, one step after the other related by the units
    # a, b, c. Every pair is related by one value, and the sign of each relation is free.
    pairs = list(combinations(range(4), 2))
    corners = list(combinations(range(4), 3))

    def triangle_signs(size, steps, relation_signs):
        place = [0, steps[0], steps[0] ^ steps[1], steps[0] ^ steps[1] ^ steps[2]]
        signs = dict(zip(pairs, relation_signs))
        return {(i, j, k): TABLE[size][place[i] ^ place[j]][place[j] ^ place[k]]
                * signs[i, j] * signs[j, k] * signs[i, k] for i, j, k in corners}

    def number_of_contradictions(size, steps):
        return {sum(sign == -1 for sign in triangle_signs(size, steps, choice).values()) % 2
                for choice in product((1, -1), repeat=6)}

    triples = [steps for steps in product(range(1, 8), repeat=3) if independent(*steps)]
    check("8 values: four perspectives related by independent units have an odd number of "
          "contradicting triangles, whatever the signs of the relations",
          all(number_of_contradictions(8, steps) == {1} for steps in triples))
    check("4 values: four perspectives always have an even number",
          all(number_of_contradictions(4, steps) == {0}
              for steps in product(range(1, 4), repeat=3)))

    def sees_contradiction_among_the_others(steps, viewer):
        """With some choice of signs all triangles with the viewer close, and whenever they
        do, the triangle of the other three contradicts."""
        outcomes = set()
        for choice in product((1, -1), repeat=6):
            signs = triangle_signs(8, steps, choice)
            if all(sign == 1 for corner, sign in signs.items() if viewer in corner):
                outcomes |= {sign for corner, sign in signs.items() if viewer not in corner}
        return outcomes == {-1}

    check("8 values: each of the four can make all its own triangles close, and then the "
          "triangle of the other three contradicts",
          all(sees_contradiction_among_the_others(steps, viewer)
              for steps in triples for viewer in range(4)))

    closes_with_both = True
    for _ in range(40):
        x, y = some_relation(8), some_relation(8)
        images = [difference_of_groupings(x, y, value(number, 8)) for number in range(8)]
        closes_with_both &= 8 - rank(images) == 4
        inside = [value(0, 8), x, y, closing(x, y)]
        closes_with_both &= rank(inside) == 4
        closes_with_both &= not any(any(difference_of_groupings(x, y, z)) for z in inside)
    check("8 values: the relations that can be grouped freely with two given ones x and y are "
          "the mixtures of the reference, x, y and xy, so four dimensions", closes_with_both)

    fours = list(combinations(range(5), 4))
    check("five perspectives: there are five sets of four, and each triangle lies in two of them",
          len(fours) == 5 and all(sum(set(corner) <= set(four) for four in fours) == 2
                                  for corner in combinations(range(5), 3)))


# ---------------------------------------------------------------------------
# Separate observers
# ---------------------------------------------------------------------------

def cancels(questions):
    """Remove two equal neighbours again and again. Is nothing left?"""
    left = []
    for question in questions:
        if left and left[-1] == question:
            left.pop()
        else:
            left.append(question)
    return not left


def check_observers():
    print("\nSeparate observers")
    # Each observer is asked for one relation on a side of its own. A triangle is written as
    # the three questions and the product of the answers that is wanted.
    square = [(("1", "1", "1"), 1), (("a", "a", "1"), -1), (("1", "a", "a"), 1), (("a", "1", "a"), 1)]

    best = 0
    names = [(side, name) for side in range(3) for name in ("1", "a")]
    for answers in product((1, -1), repeat=6):
        fixed = dict(zip(names, answers))
        best = max(best, sum(fixed[0, x] * fixed[1, y] * fixed[2, z] == wanted
                             for (x, y, z), wanted in square))
    check("two values: with answers fixed beforehand three of the four triangles of a square come "
          "out right, and never all four", best == 3)

    # The state of Greenberger, Horne and Zeilinger is |000> + |111>. The question with the
    # phase i to the power p sends |0> to i^p |1> and |1> to i^-p |0>. The third observer
    # takes the relation backwards. Amplitudes are written as powers of i.
    phase = {"1": (0, 0, 0), "a": (1, 1, -1)}

    def answer(questions):
        """The factor by which the state changes, or None if it becomes another state."""
        powers = [phase[question][side] for side, question in enumerate(questions)]
        # |000> becomes i^sum |111>, and |111> becomes i^-sum |000>.
        forward, back = sum(powers) % 4, -sum(powers) % 4
        return {0: 1, 2: -1}.get(forward) if forward == back else None

    check("two values: the state of Greenberger, Horne and Zeilinger gets all four right",
          all(answer(questions) == wanted for questions, wanted in square))

    six = [(("a", "b", "ab"), 1), (("b", "a", "ab"), -1), (("b", "1", "b"), 1),
           (("a", "1", "a"), 1), (("1", "a", "a"), 1), (("1", "b", "b"), 1)]
    name = {"1": 0, "a": 1, "b": 2, "ab": 3}
    check("four values: the six triangles have these signs in the table",
          all(TABLE[4][name[x]][name[y]] * TABLE[4][1][2] ** (z == "ab") == wanted
              and name[x] ^ name[y] == name[z] for (x, y, z), wanted in six))
    check("four values: in the order given every observer's questions cancel in pairs, "
          "and one triangle of the six contradicts",
          all(cancels([questions[side] for questions, _ in six]) for side in range(3))
          and sum(wanted == -1 for _, wanted in six) == 1)
    rows, columns = [0, 2, 4], [1, 3, 5]
    crossings = {(row, column): [side for side in range(3)
                                 if six[row][0][side] == six[column][0][side]]
                 for row in rows for column in columns}
    check("four values: the six triangles are the rows and columns of a square of nine questions, "
          "as in the magic square of Mermin and Peres",
          all(len(shared) == 1 for shared in crossings.values())
          and len({(shared[0], six[row][0][shared[0]])
                   for (row, _), shared in crossings.items()}) == 9)


# ---------------------------------------------------------------------------
# How many triangles can be right at once
# ---------------------------------------------------------------------------

def most_consistent(table):
    """The largest number of triangles that close after renaming relations on the three sides."""
    size, best = len(table), 0
    for first in product((1, -1), repeat=size - 1):
        first = (1,) + first
        for second in product((1, -1), repeat=size - 1):
            second = (1,) + second
            # For each value on the third side the better of its two names is taken.
            total = sum(abs(sum(table[a][a ^ c] * first[a] * second[a ^ c] for a in range(size)))
                        for c in range(size))
            best = max(best, (total + size * size) // 2)
    return best


def check_counts():
    print("\nHow many triangles of single values can be consistent at once")
    for size, expected in ((1, 1), (2, 3), (4, 12), (8, 42)):
        check(f"{size} values: {expected} of {size * size}",
              most_consistent(TABLE[size]) == expected)


# ---------------------------------------------------------------------------
# The same tables in voting
# ---------------------------------------------------------------------------

def table_from_cycles(cycles, size):
    """The table in which a then b closes for a before b in a cycle, and contradicts for b
    before a. A unit with itself contradicts, and the reference changes nothing."""
    table = [[1] * size for _ in range(size)]
    for unit in range(1, size):
        table[unit][unit] = -1
    for a, b, c in cycles:
        for before, after in ((a, b), (b, c), (c, a)):
            table[before][after], table[after][before] = 1, -1
    return table


def check_voters():
    print("\nA table without contradictions is an electorate")
    numbers = random.Random(1951)
    for size in (2, 4, 8):
        def close_without_signs(x, y):
            result = [0] * size
            for a, b in product(range(size), repeat=2):
                result[a ^ b] += x[a] * y[b]
            return result

        def seen_by_voter(x, voter):
            """A voter answers every single value with 1 or -1, and mixtures accordingly."""
            return sum(entry * (-1) ** bin(a & voter).count("1") for a, entry in enumerate(x))

        answers = {tuple(seen_by_voter(value(a, size), voter) for a in range(size))
                   for voter in range(size)}
        voter_by_voter = len(answers) == size                 # all voters differ
        for _ in range(50):
            x, y = ([numbers.randint(-9, 9) for _ in range(size)] for _ in range(2))
            together = close_without_signs(x, y)
            voter_by_voter &= all(seen_by_voter(together, voter)
                                  == seen_by_voter(x, voter) * seen_by_voter(y, voter)
                                  for voter in range(size))
        those_who_say_yes = plus(value(0, size), value(1, size))
        those_who_say_no = plus(value(0, size), value(1, size), -1)
        check(f"{size} values without signs: closing goes voter by voter for {size} voters, and what "
              "belongs to yes and what belongs to no give nothing together",
              voter_by_voter and not any(close_without_signs(those_who_say_yes, those_who_say_no)))


def check_voting():
    print("\nThe same tables in voting: a beats b if a and b, in this order, close")
    check("4 values: nothing is lost if the three units form a majority cycle, in either direction",
          all(nothing_is_lost(table_from_cycles([cycle], 4)) for cycle in ((1, 2, 3), (1, 3, 2))))

    units = range(1, 8)
    lines = [line for line in combinations(units, 3) if line[0] ^ line[1] == line[2]]

    def common_superior_for_every_two(table):
        return all(any(table[s][x] == 1 == table[s][y] for s in units if s not in (x, y))
                   for x, y in combinations(units, 2))

    outcomes = []
    for turned in product((False, True), repeat=7):
        table = table_from_cycles([(a, c, b) if turn else (a, b, c)
                                   for (a, b, c), turn in zip(lines, turned)], 8)
        outcomes.append((nothing_is_lost(table), common_superior_for_every_two(table)))
    check(f"8 values: of the {len(outcomes)} ways to turn the seven lines into cycles, nothing is "
          "lost in 16, and these are the 16 in which every two units have a common superior",
          outcomes.count((True, True)) == 16 and outcomes.count((False, False)) == 112)

    # The tournament of seven: each beats those one, two and four places on.
    beats = {(i, (i + step) % 7) for i in range(7) for step in (1, 2, 4)}
    cycles = [(a, b, c) for a, b, c in permutations(range(7), 3)
              if a == min(a, b, c) and {(a, b), (b, c), (c, a)} <= beats]
    pairs_once = [chosen for chosen in combinations(cycles, 7)
                  if len({frozenset(pair) for cycle in chosen
                          for pair in combinations(cycle, 2)}) == 21]
    check(f"the tournament of seven has {len(cycles)} cycles, and they fall into two classes that "
          "contain every pair once",
          len(cycles) == 14 and len(pairs_once) == 2
          and not set(pairs_once[0]) & set(pairs_once[1]))

    def as_table(cycles_on_seven, naming):
        return frozenset(tuple(naming[i] for i in rotated) for cycle in cycles_on_seven
                         for rotated in (cycle, cycle[1:] + cycle[:1], cycle[2:] + cycle[:2]))

    every_line = {frozenset(line) for line in lines}
    tables = [{as_table(chosen, naming) for naming in permutations(units)} for chosen in pairs_once]
    comparable = [[table for table in of_one_class if {frozenset(cycle) for cycle in table} == every_line]
                  for of_one_class in tables]
    check("both classes give tables of the octonions: with names for which a and b close with a ^ b, "
          "nothing is lost", all(of_one_class and all(nothing_is_lost(table_from_cycles(table, 8))
                                                      for table in of_one_class)
                                 for of_one_class in comparable))
    check(f"with all names this makes {len(tables[0] | tables[1])} tables, "
          "the known number of tables of the octonions", len(tables[0] | tables[1]) == 480)


if __name__ == "__main__":
    check_four_cases()
    check_tables()
    check_units()
    check_perspectives()
    check_references()
    check_observers()
    check_counts()
    check_voters()
    check_voting()
    print("\nAll checks passed." if all_checks_passed else "\nSome checks FAILED.")
