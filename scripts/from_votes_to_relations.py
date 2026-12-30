"""
From votes to relations: checks
===============================

Companion to the note "From Votes to Relations". It recomputes what the note says about rankings
as views of a tetrahedron, about the majority as a view, and about four and seven yes/no questions
that can be asked from every direction. Except in part 4, where a cosine is needed, all numbers
are whole numbers or fractions, so zero means exactly zero.

Nothing has to be installed. Run it with

    python3 from_votes_to_relations.py

Each line of the output is one check and starts with "ok" or "FAILED".

How things are written down
---------------------------
* The one who looks is called v, the alternatives a, b and c. A ranking is a word such as "bca",
  with the best alternative first.
* The four sit on corners of the cube with the coordinates 1 and -1.
* A direction is where one looks FROM.
* A question from every direction is a spin 1/2. The answers of n spins are written as a word of
  n signs, and a state is a table from such words to numbers.
"""

from fractions import Fraction
from itertools import combinations, permutations, product
from math import cos, pi
import random

CORNER = {"v": (1, 1, 1), "a": (1, -1, -1), "b": (-1, 1, -1), "c": (-1, -1, 1)}
ALTERNATIVES = "abc"
SIDES_OF_THE_CUBE = [tuple(sign * int(axis == n) for n in range(3))
                     for axis in range(3) for sign in (1, -1)]

all_checks_passed = True


def check(description, passed):
    """Print one line of the report and remember whether anything failed."""
    global all_checks_passed
    all_checks_passed = all_checks_passed and bool(passed)
    print(("ok      " if passed else "FAILED  ") + description)


# ---------------------------------------------------------------------------
# Geometry
# ---------------------------------------------------------------------------

def dot(x, y):
    return sum(p * q for p, q in zip(x, y))


def cross(x, y):
    return (x[1] * y[2] - x[2] * y[1], x[2] * y[0] - x[0] * y[2], x[0] * y[1] - x[1] * y[0])


def minus(x, y):
    return tuple(p - q for p, q in zip(x, y))


def area_seen(direction, corners):
    """
    The area of a triangle as seen from the direction, positive if its corners run
    counterclockwise. The unit is half the area of a side of the cube, 2.
    """
    first, second, third = (CORNER[name] for name in corners)
    return Fraction(dot(cross(minus(second, first), minus(third, first)), direction), 4)


def picture(direction):
    """
    The four corners as points of a flat picture, seen from the direction. The picture may be
    stretched, which changes neither the outline nor the sense of going around.
    """
    helper = (0, 0, 1) if (direction[0], direction[1]) != (0, 0) else (1, 0, 0)
    to_the_right = cross(helper, direction)
    upwards = cross(direction, to_the_right)
    return {name: (dot(point, to_the_right), dot(point, upwards))
            for name, point in CORNER.items()}


def turning(p, q, r):
    """Positive if the points p, q, r of a picture run counterclockwise."""
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def v_is_inside(direction):
    """Does v lie inside the triangle a, b, c in the picture seen from the direction?"""
    seen = picture(direction)
    turns = [turning(seen["v"], seen[x], seen[y]) for x, y in ("ab", "bc", "ca")]
    return all(turn > 0 for turn in turns) or all(turn < 0 for turn in turns)


def ranking_seen(direction):
    """Go around the outline counterclockwise from v. None if the outline is no quadrilateral."""
    seen = picture(direction)
    for order in permutations(ALTERNATIVES):
        around = [seen["v"]] + [seen[name] for name in order]
        if all(turning(around[n], around[(n + 1) % 4], around[(n + 2) % 4]) > 0 for n in range(4)):
            return "".join(order)
    return None


# ---------------------------------------------------------------------------
# 1. A ranking is a view
# ---------------------------------------------------------------------------

VIEW_OF = {ranking_seen(side): side for side in SIDES_OF_THE_CUBE}


def answer(ranking, x, y):
    """1 if x is ranked above y, otherwise -1."""
    return 1 if ranking.index(x) < ranking.index(y) else -1


def check_rankings():
    print("\n1. A ranking is a view")
    check("from the six sides of the cube one sees the six rankings",
          set(VIEW_OF) == {"".join(order) for order in permutations(ALTERNATIVES)})
    check("opposite sides show opposite rankings",
          all(VIEW_OF[r[::-1]] == tuple(-entry for entry in VIEW_OF[r]) for r in VIEW_OF))
    axis = {r: next(n for n in range(3) if VIEW_OF[r][n]) for r in VIEW_OF}
    check("the axis says which alternative is in the middle",
          all((axis[r] == axis[s]) == (r[1] == s[1]) for r in VIEW_OF for s in VIEW_OF))
    check("a voter sees the triangle v, x, y with the area 1 if x is above y, otherwise -1",
          all(area_seen(VIEW_OF[r], "v" + x + y) == answer(r, x, y)
              for r in VIEW_OF for x, y in permutations(ALTERNATIVES, 2)))


# ---------------------------------------------------------------------------
# 2. The majority is a view too
# ---------------------------------------------------------------------------

def electorates(most_voters):
    """All ways to divide up to that many voters among the six rankings."""
    rankings = sorted(VIEW_OF)

    def divide(voters, kinds):
        if kinds == 1:
            yield (voters,)
            return
        for first in range(voters + 1):
            for rest in divide(voters - first, kinds - 1):
                yield (first,) + rest

    for voters in range(1, most_voters + 1):
        for numbers in divide(voters, len(rankings)):
            yield dict(zip(rankings, numbers))


def margin(electorate, x, y):
    voters = sum(electorate.values())
    return Fraction(sum(n * answer(r, x, y) for r, n in electorate.items()), voters)


def mean_direction(electorate):
    voters = sum(electorate.values())
    return tuple(Fraction(sum(n * VIEW_OF[r][k] for r, n in electorate.items()), voters)
                 for k in range(3))


def check_majority():
    print("\n2. The majority is a view too")
    margins_are_areas = cycle_is_inside = plane_excludes = cyclic_part = True
    number = cycles = 0
    for electorate in electorates(7):
        number += 1
        w = mean_direction(electorate)
        margins = [margin(electorate, x, y) for x, y in ("ab", "bc", "ca")]
        margins_are_areas &= margins == [area_seen(w, "v" + pair) for pair in ("ab", "bc", "ca")]
        cycle = all(m > 0 for m in margins) or all(m < 0 for m in margins)
        cycles += cycle
        cycle_is_inside &= cycle == (any(w) and v_is_inside(w))
        middles = {r[1] for r, n in electorate.items() if n}
        plane_excludes &= not (cycle and len(middles) < 3)
        # the part of w along the diagonal through v gives the mean of the three margins
        cyclic_part &= sum(margins) == dot(w, CORNER["v"])
    check(f"in all {number} electorates of up to 7 voters the margins are the areas seen from the "
          "mean direction", margins_are_areas)
    check(f"in {cycles} of them there is a cycle, and it is there exactly when v is seen inside "
          "the triangle a, b, c", cycle_is_inside and cycles > 0)
    check("no cycle if some alternative is never in the middle", plane_excludes)
    check("the margins around the cycle add up to the part of the direction that points to v",
          cyclic_part)
    condorcet = mean_direction({"abc": 1, "bca": 1, "cab": 1})
    check("the mean direction of Condorcet's three voters points straight at v",
          condorcet == tuple(Fraction(entry, 3) for entry in CORNER["v"]))


# ---------------------------------------------------------------------------
# 3. Closure and rankings
# ---------------------------------------------------------------------------

def closing_signs(number_of_corners):
    """All signs for the triangles that add up to zero on every tetrahedron."""
    corners = range(number_of_corners)
    triangles = list(combinations(corners, 3))
    tetrahedra = list(combinations(corners, 4))
    found = []
    for signs in product((1, -1), repeat=len(triangles)):
        of = dict(zip(triangles, signs))
        if all(of[x, y, z] - of[w, y, z] + of[w, x, z] - of[w, x, y] == 0
               for w, x, y, z in tetrahedra):
            found.append(of)
    return found


def check_closure():
    print("\n3. What makes a ranking transitive")
    for alternatives, factorial in ((3, 6), (4, 24)):
        found = closing_signs(alternatives + 1)
        # corner 0 is the one who looks; x is above y if the triangle 0, x, y has the sign +
        orders = set()
        for of in found:
            above = lambda x, y: of[0, x, y] == 1 if x < y else of[0, y, x] == -1
            others = range(1, alternatives + 1)
            wins = {x: sum(above(x, y) for y in others if y != x) for x in others}
            if sorted(wins.values()) == list(range(alternatives)):
                orders.add(tuple(sorted(wins, key=wins.get, reverse=True)))
        check(f"{alternatives} alternatives: the signs that add up to zero on every tetrahedron are "
              f"the {factorial} rankings", len(found) == len(orders) == factorial)

    def equation_of_flat_pictures(area):
        """Zero if area(x, y) are the areas of the triangles v, x, y of one flat picture."""
        return area(0, 1) * area(2, 3) - area(0, 2) * area(1, 3) + area(0, 3) * area(1, 2)

    numbers = random.Random(1785)
    holds = True
    for _ in range(100):
        points = [(numbers.randint(-9, 9), numbers.randint(-9, 9)) for _ in range(4)]     # v is at 0
        holds &= equation_of_flat_pictures(
            lambda x, y: points[x][0] * points[y][1] - points[x][1] * points[y][0]) == 0
    in_order = lambda x, y: 1 if x < y else -1
    check("the signs of a ranking of four alternatives are not the areas of one flat picture",
          holds and equation_of_flat_pictures(in_order) != 0)


# ---------------------------------------------------------------------------
# 4. Smooth relations have no voters
# ---------------------------------------------------------------------------

def check_smooth():
    print("\n4. From a question to its opposite in N steps")
    # Voters stand on a circle, one in each of many directions, and say on which side of a line
    # they stand. The line is turned by half a turn in N steps.
    voters = 720
    with_voters = set()
    for steps in (2, 3, 5, 10, 60):
        def says(voter, stage):
            angle = Fraction(360 * voter + 180, voters) - Fraction(180 * stage, steps)
            return angle % 360 < 180
        changed = sum(says(voter, stage) != says(voter, stage + 1)
                      for voter in range(voters) for stage in range(steps))
        with_voters.add(Fraction(changed, voters))
    check("with voters the shares that change add up to 1, however many steps there are",
          with_voters == {1})
    smooth = {steps: steps * (1 - cos(pi / steps)) / 2 for steps in (3, 10, 100)}
    check("for the cosine they add up to "
          + ", ".join(f"{total:.3f} for {steps} steps" for steps, total in smooth.items()),
          1 > smooth[3] > smooth[10] > smooth[100] and smooth[100] < 0.03)


# ---------------------------------------------------------------------------
# States of several spins
# ---------------------------------------------------------------------------

def ask(face, direction, state):
    """
    The question of one face from a direction (x, z) in the plane of x and z, as an operation:
    it multiplies by 1 where the answer is certainly + and by -1 where it is certainly -.
    """
    x, z = direction
    result = {}
    for word, amplitude in state.items():
        flipped = word[:face] + (-word[face],) + word[face + 1:]
        for target, factor in ((word, z * word[face]), (flipped, x)):
            if factor:
                result[target] = result.get(target, 0) + factor * amplitude
    return {word: amplitude for word, amplitude in result.items() if amplitude}


def ask_from_y(face, state):
    """
    The question from the direction y, at right angles to the plane of x and z, divided by i.
    It turns + into - and - into minus +.
    """
    return {word[:face] + (-word[face],) + word[face + 1:]: word[face] * amplitude
            for word, amplitude in state.items()}


def combine(terms):
    """The sum of several states, each given with a factor."""
    result = {}
    for factor, state in terms:
        for word, amplitude in state.items():
            result[word] = result.get(word, 0) + factor * amplitude
    return {word: amplitude for word, amplitude in result.items() if amplitude}


def total(faces, direction, state):
    return combine([(1, ask(face, direction, state)) for face in faces])


def closed_states(number_of_faces, conditions):
    """
    A basis of all states for which the answers add up to zero in each condition. A condition is a
    pair of faces and a direction. Gaussian elimination with fractions.
    """
    words = list(product((1, -1), repeat=number_of_faces))
    # one equation for each condition and each word: the amplitude of the word in the sum is zero
    equations = {}
    for word in words:
        for number, (faces, direction) in enumerate(conditions):
            for target, factor in total(faces, direction, {word: Fraction(1)}).items():
                equations.setdefault((number, target), {})[word] = factor
    pivots = {}
    for row in equations.values():
        row = dict(row)
        for lead, pivot_row in pivots.items():
            factor = row.get(lead, 0)
            if factor:
                row = combine([(1, row), (-factor, pivot_row)])
        if not row:
            continue
        lead = next(iter(row))
        row = {word: Fraction(value) / row[lead] for word, value in row.items()}
        for other in pivots:
            factor = pivots[other].get(lead, 0)
            if factor:
                pivots[other] = combine([(1, pivots[other]), (-factor, row)])
        pivots[lead] = row
    basis = []
    for free in words:
        if free not in pivots:
            state = {free: Fraction(1)}
            for lead, row in pivots.items():
                if row.get(free):
                    state[lead] = -row[free]
            basis.append(state)
    return basis


def product_of_states(first, second):
    return sum(amplitude * second.get(word, 0) for word, amplitude in first.items())


UPWARDS, SIDEWAYS = (0, 1), (1, 0)
SLANTED = (Fraction(3, 5), Fraction(4, 5))
FOUR = (0, 1, 2, 3)


# ---------------------------------------------------------------------------
# 5. Every direction shows a ranking
# ---------------------------------------------------------------------------

def ranking_of(word):
    """
    The faces 0, 1, 2 are v a b, v b c and v c a, the face 3 is a c b, all as seen from outside.
    Returns the ranking that the four answers show.
    """
    above = {("a", "b"): word[0], ("b", "c"): word[1], ("c", "a"): word[2]}
    above.update({(y, x): -sign for (x, y), sign in list(above.items())})
    return "".join(sorted(ALTERNATIVES,
                          key=lambda x: -sum(above[x, y] for y in ALTERNATIVES if y != x)))


def signed_volume(state):
    """
    The triple product of the first three faces, divided by i: the sum over the orders xyz, yzx
    and zxy of the three axes minus the sum over the reversed orders.
    """
    def turn(face, axis, vector):
        if axis == "y":
            return ask_from_y(face, vector)
        return ask(face, SIDEWAYS if axis == "x" else UPWARDS, vector)

    terms = []
    for first, second, third in ("xyz", "yzx", "zxy"):
        terms.append((1, turn(0, first, turn(1, second, turn(2, third, state)))))
        terms.append((-1, turn(0, first, turn(1, third, turn(2, second, state)))))
    return combine(terms)


def moved_on(state):
    """The state after renaming a to b, b to c and c to a: the faces 0, 1, 2 move on by one."""
    return {(word[2], word[0], word[1], word[3]): amplitude for word, amplitude in state.items()}


def check_every_direction():
    print("\n5. Four questions that can be asked from every direction")
    check("a question asked twice from the same direction changes nothing",
          all(ask(0, direction, ask(0, direction, {word: 1})) == {word: 1}
              for direction in (UPWARDS, SIDEWAYS, SLANTED) for word in ((1,), (-1,))))
    one_direction = closed_states(4, [(FOUR, UPWARDS)])
    words = {word for state in one_direction for word in state}
    check("from one direction the four answers add up to zero in six ways, the six rankings",
          len(one_direction) == 6 and {ranking_of(word) for word in words} == set(VIEW_OF))
    closed = closed_states(4, [(FOUR, UPWARDS), (FOUR, SIDEWAYS)])
    slanted = closed_states(4, [(FOUR, UPWARDS), (FOUR, SLANTED)])
    check("from two directions two dimensions are left, and then they add up to zero from a third",
          len(closed) == len(slanted) == 2
          and all(not total(FOUR, SLANTED, state) for state in closed))
    check("they do so from the direction at right angles to these as well, and so from all",
          all(not combine([(1, ask_from_y(face, state)) for face in FOUR]) for state in closed))
    amplitudes = [{ranking_of(word): amplitude for word, amplitude in state.items()}
                  for state in closed]
    check("a ranking and its opposite have the same amplitude",
          all(table.get(r, 0) == table.get(r[::-1], 0) for table in amplitudes for r in VIEW_OF))
    check("the amplitudes for a, b and c in the middle add up to zero",
          all(sum(table.get(r, 0) for r in ("bac", "abc", "acb")) == 0 for table in amplitudes))
    check("what three faces tell from one direction and the fourth answers from another agree by "
          "the cosine, in every state",
          all(product_of_states(ask(3, SLANTED, one), combine([(-1, total((0, 1, 2), UPWARDS, two))]))
              + product_of_states(ask(3, SLANTED, two), combine([(-1, total((0, 1, 2), UPWARDS, one))]))
              == 2 * SLANTED[1] * product_of_states(one, two)
              for one in closed for two in closed))
    check("the signed volume compares the two directions of the cycle a, b, c",
          all(signed_volume(state)
              == combine([(2, moved_on(state)), (-2, moved_on(moved_on(state)))])
              for state in closed))
    check("its square is 12 in all closed states, and with real amplitudes its mean is zero",
          all(signed_volume(signed_volume(state)) == combine([(-12, state)])
              and product_of_states(state, signed_volume(state)) == 0 for state in closed))


# ---------------------------------------------------------------------------
# 6. Two perspectives with a common question
# ---------------------------------------------------------------------------

def check_common_face():
    print("\n6. Two tetrahedra with a common face, seven faces in all")
    first, second = (0, 1, 2, 3), (3, 4, 5, 6)
    sizes = {name: len(closed_states(7, [(first, UPWARDS), (second, direction)]))
             for name, direction in (("the same direction", UPWARDS),
                                     ("the opposite direction", (0, -1)),
                                     ("a direction at right angles", SIDEWAYS),
                                     ("a slanted direction", SLANTED),
                                     ("a direction close by", (Fraction(20, 101), Fraction(99, 101))))}
    check("both show a ranking if they are seen from the same or from opposite directions "
          "(18 dimensions)",
          sizes["the same direction"] == sizes["the opposite direction"] == 18)
    check("no state does this for a direction at right angles, a slanted one or one close by",
          sizes["a direction at right angles"] == sizes["a slanted direction"]
          == sizes["a direction close by"] == 0)


if __name__ == "__main__":
    check_rankings()
    check_majority()
    check_closure()
    check_smooth()
    check_every_direction()
    check_common_face()
    print("\nAll checks passed." if all_checks_passed else "\nSome checks FAILED.")
