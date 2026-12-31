"""
One after another: exact checks
===============================

Companion to the note "One After Another". All numbers are whole numbers or fractions, so zero
means exactly zero and not a small rounding error.

The tables of the octonions and the exact linear algebra are taken from hidden_from_below.py, the
groups of four perspectives and their rules from four_perspectives.py, and the electric charges
from a_space_of_ones_own.py. They have to lie in the same folder. Nothing has to be installed. Run
it with

    python3 one_after_another.py

Each line of the output is one check and starts with "ok" or "FAILED".

How things are written down
---------------------------
* An octonion is a list of 8 numbers, the coefficients of 1, i, j, k, l, il, jl, kl. My space is
  spanned by the first four, the line by the first two, and your space by 1, i, l, il.
* A step by the unit number u is the table LEFT[u].
* What stands between me and you is an 8 x 8 table psi. My step a turns it into  a psi,  and your
  step b into  psi b.
* The four perspectives are ME, YOU, A and B. A value between them is an even group of them, and
  UNIT_OF_GROUP says which unit of the octonions belongs to it.
"""

from fractions import Fraction
from itertools import combinations, product
import random

import hidden_from_below as octonions
from hidden_from_below import (
    COMPLEX, LEFT, QUATERNIONS, automorphisms_fixing, check, commutator, conjugate, doubled_product,
    flat, identity, is_zero, left_multiplication, plus, rank, scaled, times, transposed, unit,
)
from a_space_of_ones_own import (
    PARTS, acting, applied_to, charge_of, electric_charge, relations_from_part_to_part,
)
from four_perspectives import (
    A, B, ME, YOU, NOBODY, OPPOSITE, SAME, UNIT_OF_GROUP,
    all_ways_back, can_be_exchanged, even_groups, falls_apart, inner, pairs, rule_from_ways_back,
    same_up_to_names, seventh_number, silent_values, somewhere, square, volume_squared,
)

ONE = identity()


def random_octonion(generator, size=8):
    return [Fraction(generator.randint(-5, 5)) for _ in range(size)]


def random_table(generator):
    """Something that stands between me and you."""
    return [[Fraction(generator.randint(-3, 3)) for _ in range(8)] for _ in range(8)]


def difference(x, y):
    return [p - q for p, q in zip(x, y)]


def taken_apart(x, known):
    """
    Divides x into the part that is a mixture of the known octonions, and the part at right angles
    to all of them.
    """
    directions = []
    for other in known:
        for direction in directions:
            factor = Fraction(inner(other, direction)) / inner(direction, direction)
            other = [p - factor * q for p, q in zip(other, direction)]
        if any(other):
            directions.append(other)
    outside = x
    for direction in directions:
        factor = Fraction(inner(x, direction)) / inner(direction, direction)
        outside = [p - factor * q for p, q in zip(outside, direction)]
    return difference(x, outside), outside


# ---------------------------------------------------------------------------
# 1. One demand
# ---------------------------------------------------------------------------

def degree_depends_only_on_the_steps(size, generator):
    """
    Two steps x and y on the same z agree to the degree <x z, y z> / <z, z>. Tests whether this is
    <x, y>, whatever z is.
    """
    for _ in range(100):
        x, y, z = (random_octonion(generator, size) for _ in range(3))
        if inner(doubled_product(x, z), doubled_product(y, z)) != inner(x, y) * inner(z, z):
            return False
    return True


def check_one_demand():
    print("\n1. One demand")
    generator = random.Random(1)
    check("the degree to which two steps agree does not depend on what they are taken on, for relations "
          "with 1, 2, 4 and 8 values",
          all(degree_depends_only_on_the_steps(size, generator) for size in (1, 2, 4, 8)))
    check("with 16 values it does", not degree_depends_only_on_the_steps(16, generator))
    x, y, psi = left_multiplication(random_octonion(generator)), LEFT[1], random_table(generator)
    check("steps at both ends can be regrouped: (a psi) b = a (psi b)",
          times(times(x, psi), y) == times(x, times(psi, y)))


# ---------------------------------------------------------------------------
# 2. At one end, and at two
# ---------------------------------------------------------------------------

def back_and_out(first, second):
    """At one end: back along the first step, and out along the second."""
    return times(transposed(first), second)


def agreement(psi, my_step, your_step):
    """The degree to which a step at my end and a step at yours come to the same on psi."""
    mine, yours = flat(times(my_step, psi)), flat(times(psi, your_step))
    return Fraction(inner(mine, yours)) / inner(flat(psi), flat(psi))


def two_halves(psi, my_step, your_step):
    """
    Divides psi into a part on which the two steps come to the same and one on which they come to the
    opposite. Both steps are at right angles to staying, so each of them taken twice gives the opposite.
    """
    both_steps = times(times(my_step, psi), your_step)
    half = Fraction(1, 2)
    return scaled(half, plus(psi, both_steps, -1)), scaled(half, plus(psi, both_steps))


def check_ends():
    print("\n2. At one end, and at two")
    check("at one end the way back between two different units is the opposite of the way there, also if "
          "one of them is staying",
          all(back_and_out(LEFT[v], LEFT[u]) == scaled(-1, back_and_out(LEFT[u], LEFT[v]))
              for u, v in combinations(range(8), 2)))
    check("at different ends it is the same, for units at right angles to staying",
          all(acting(transposed(LEFT[a]), LEFT[b]) == acting(LEFT[a], transposed(LEFT[b]))
              for a, b in product(range(1, 8), repeat=2)))

    generator = random.Random(2)
    halves_fit = True
    for a, b in ((1, 1), (2, 1), (5, 3)):
        psi = random_table(generator)
        same, opposite = two_halves(psi, LEFT[a], LEFT[b])
        halves_fit = (halves_fit and plus(same, opposite) == psi
                      and times(LEFT[a], same) == times(same, LEFT[b])
                      and times(LEFT[a], opposite) == scaled(-1, times(opposite, LEFT[b])))
    check("whatever stands between two ends has a part on which my step and yours come to the same, and "
          "one on which they come to the opposite", halves_fit)
    check("each of the two parts has 32 of the 64 dimensions",
          all(64 - rank(plus(acting(LEFT[a], ONE), acting(ONE, LEFT[b]), sign)) == 32
              for a, b in ((1, 1), (2, 1), (5, 3)) for sign in (1, -1)))
    start = [[int((r, c) == (0, 2)) for c in range(8)] for r in range(8)]
    same, opposite = two_halves(start, LEFT[2], LEFT[1])
    mixtures = [(1, 0), (2, 1), (1, 1), (1, 2), (0, 1)]
    check("for mixtures of the two parts the degree takes any value from 1 to -1",
          [agreement(plus(scaled(p, same), opposite, q), LEFT[2], LEFT[1]) for p, q in mixtures]
          == [1, Fraction(3, 5), 0, Fraction(-3, 5), -1])


# ---------------------------------------------------------------------------
# 3. Who has moved
# ---------------------------------------------------------------------------

TICK = LEFT[1]                                   # your step along the line, the clock


def degrees_along(psi, directions):
    """For each direction at my end: the degree to which my step and the tick of your clock agree."""
    return [agreement(psi, LEFT[n], TICK) for n in directions]


def step_of_length_one(generator, directions):
    """A mixture of the given directions with length one and fractions as coefficients."""
    coefficients = somewhere(generator, len(directions))[:len(directions)]
    result = [Fraction(0)] * 8
    for n, coefficient in zip(directions, coefficients):
        result[n] = coefficient
    return result


def check_velocity():
    print("\n3. Who has moved")
    generator = random.Random(3)
    my_directions, all_directions = (1, 2, 3), tuple(range(1, 8))
    distances_fit = True
    for _ in range(10):
        psi, e = random_table(generator), step_of_length_one(generator, my_directions)
        velocity = degrees_along(psi, my_directions)
        apart = flat(plus(times(left_multiplication(e), psi), times(psi, TICK), -1))
        size = inner(flat(psi), flat(psi))
        distances_fit = distances_fit and inner(apart, apart) == 2 * (1 - inner(velocity, e[1:4])) * size
    check("for every psi and every direction e of my space |e psi - psi i|^2 = 2 (1 - v.e) |psi|^2. So the "
          "speed is at most 1, and it is 1 only if my step and your tick come to the same", distances_fit)

    free_particles = light = True
    for _ in range(5):
        a = step_of_length_one(generator, all_directions)
        psi, _ = two_halves(random_table(generator), left_multiplication(a), TICK)
        free_particles = (free_particles and times(left_multiplication(a), psi) == times(psi, TICK)
                          and degrees_along(psi, all_directions) == a[1:])
        e = step_of_length_one(generator, my_directions)
        psi, _ = two_halves(random_table(generator), left_multiplication(e), TICK)
        velocity = degrees_along(psi, my_directions)
        light = light and velocity == e[1:4] and inner(velocity, velocity) == 1
    check("for a free particle, a psi = psi i, the degrees are the parts of a: the velocity in my space, and "
          "the mass outside", free_particles)
    check("what moves with the speed of light is what my step and your tick agree on completely", light)

    psi = random_table(generator)
    seen_by_me = [agreement(psi, LEFT[n], LEFT[1]) for n in (1, 2, 3)]
    seen_by_you = [agreement(psi, LEFT[1], LEFT[n]) for n in (1, 4, 5)]
    check("I compare my three directions with your step along the line, and you compare yours with mine. Only "
          "the degree for the line itself is the same for both",
          seen_by_me[0] == seen_by_you[0] and seen_by_me[1:] != seen_by_you[1:])


# ---------------------------------------------------------------------------
# 4. Four, and no fact for all
# ---------------------------------------------------------------------------

def ways_to_stand(number_of_perspectives):
    """
    All ways to distribute the perspectives over ends. Given as the number of the end for each of them.
    A new end always gets the next free number, so that no way is listed twice.
    """
    ways = [()]
    for _ in range(number_of_perspectives):
        ways = [ends + (end,) for ends in ways for end in range(max(ends, default=-1) + 2)]
    return ways


def sizes(ends):
    """How many stand at each end, the largest number first."""
    return sorted((ends.count(end) for end in set(ends)), reverse=True)


def way_back_by_ends(ends):
    return {pair: OPPOSITE if len({ends[n] for n in pair}) == 1 else SAME for pair in pairs(len(ends))}


def rule_of_steps(ends):
    """
    Every perspective n takes a step of its own at its end. Taken twice it gives the opposite. Two steps
    at one end change the sign if they are exchanged, and steps at different ends do not. An even group
    stands for the product of its steps in the order of their numbers. To combine two groups, the steps of
    the second are moved to their places one by one.
    """
    def rule(first, second):
        sign = 1
        for m, n in product(first, second):
            if m == n or (m > n and ends[m] == ends[n]):
                sign = -sign
        return sign
    return rule


def facts_for_all(rule, values):
    """Yes/no questions about the perspectives with an answer that none of their relations changes."""
    return [c for c in silent_values(rule, values) if c and square(rule, c) == 1]


def largest_sets_of_steps(size):
    """
    Which values of the table with the given size can all be steps that lose nothing, also when they are
    mixed? For two of them, a and b, this asks that <a c, b d> + <a d, b c> = 0 for all c and d. Returns
    all sets that are as large as possible.
    """
    leads_to = {}
    for a, c in product(range(size), repeat=2):
        result = doubled_product(unit(a, size), unit(c, size))
        place = next(n for n, entry in enumerate(result) if entry)
        leads_to[a, c] = place, result[place]

    def together(a, b):
        for c in range(size):
            place, sign = leads_to[a, c]
            d = next(d for d in range(size) if leads_to[b, d][0] == place)
            if sign * leads_to[b, d][1] + leads_to[a, d][1] * leads_to[b, c][1]:
                return False
        return True

    fits = {(a, b) for a, b in combinations(range(size), 2) if together(a, b)}
    sets = [(a,) for a in range(size)]
    while True:
        larger = [s + (b,) for s in sets for b in range(s[-1] + 1, size) if all((a, b) in fits for a in s)]
        if not larger:
            return sets
        sets = larger


# Each of the four stands for a side of a triangle: I, A and B for the opposite side of my triangle, and
# you for the opposite side of yours. The step is taken at the end where the one stands.
SIDE = {ME: UNIT_OF_GROUP[frozenset((A, B))], A: UNIT_OF_GROUP[frozenset((ME, B))],
        B: UNIT_OF_GROUP[frozenset((ME, A))], YOU: UNIT_OF_GROUP[frozenset((A, B))]}


def check_four():
    print("\n4. Four, and no fact for all")
    four, everyone = even_groups(4), frozenset(range(4))
    ways = ways_to_stand(4)
    check("there are 15 ways to distribute four perspectives over ends", len(set(ways)) == 15)
    check("steps that lose nothing at each end follow the rule with free grouping in which the way back is "
          "the opposite at one end and the same between different ends",
          all(same_up_to_names(rule_of_steps(ends), rule_from_ways_back(way_back_by_ends(ends)), four)
              for ends in ways))
    without = [ends for ends in ways if not facts_for_all(rule_of_steps(ends), four)]
    check("only if three stand at one end and one at another there is no fact that holds for all",
          len(without) == 4 and all(sizes(ends) == [3, 1] for ends in without))

    def fact_is(ends, group):
        return group in facts_for_all(rule_of_steps(ends), four)
    alone = lambda ends: [n for n in range(4) if ends.count(ends[n]) == 1]
    check("two who both stand alone at their ends: their relation is such a fact",
          all(fact_is(ends, frozenset(pair)) for ends in ways for pair in combinations(alone(ends), 2)))
    check("all four at one end, or two and two: the value of all four is the only one",
          all(facts_for_all(rule_of_steps(ends), four) == [everyone]
              for ends in ways if sizes(ends) in ([4], [2, 2])))
    check("for three and one the value of all four can be exchanged with every relation as well, but taken "
          "twice it gives the opposite",
          all(silent_values(rule_of_steps(ends), four) == [NOBODY, everyone]
              and square(rule_of_steps(ends), everyone) == -1 for ends in without))
    whole = [way for way in all_ways_back(4) if not falls_apart(rule_from_ways_back(way), four)]
    by_ends = [way_back_by_ends(ends) for ends in ways]
    check("of the 28 rules with free grouping that do not fall apart, 4 come from standing at ends",
          (len(whole), sum(way in by_ends for way in whole)) == (28, 4))
    at_one_end = {n: not facts_for_all(rule_of_steps((0,) * n), even_groups(n)) for n in range(2, 9)}
    check("two, three, five, six and seven can all stand at one end without such a fact, four and eight "
          "cannot", [n for n, possible in at_one_end.items() if possible] == [2, 3, 5, 6, 7])

    # The same with the steps that are known at the two ends.
    my_triangle = (ME, A, B)
    amounts_to = lambda p, q: [row[0] for row in back_and_out(LEFT[SIDE[p]], LEFT[SIDE[q]])]
    check("if I, A and B each stand for the opposite side of my triangle, the way from the one to the other "
          "amounts to the relation between them",
          all(amounts_to(p, q) in (unit(value), scaled(-1, [unit(value)])[0])
              for p, q in combinations(my_triangle, 2) for value in [UNIT_OF_GROUP[frozenset((p, q))]]))
    step = {n: acting(LEFT[SIDE[n]], ONE) for n in my_triangle}
    step[YOU] = acting(ONE, LEFT[SIDE[YOU]])
    relations = [back_and_out(step[p], step[q]) for p, q in combinations(range(4), 2)]
    all_four = times(times(step[ME], step[B]), times(step[A], step[YOU]))
    check("with you at your end, all four together can be exchanged with all six relations, and taken twice "
          "they give the opposite",
          all(is_zero(commutator(all_four, r)) for r in relations)
          and times(all_four, all_four) == scaled(-1, identity(64)))

    largest = {n: largest_sets_of_steps(2 ** (n - 1)) for n in (2, 3, 4, 5)}
    check("with two, three and four perspectives every value between them can be a step that loses nothing, "
          "with five in this table only 9 of 16",
          [len(sets[0]) for sets in largest.values()] == [2, 4, 8, 9])


# ---------------------------------------------------------------------------
# 5. What a chain adds
# ---------------------------------------------------------------------------

def step_between(p, q):
    return UNIT_OF_GROUP[frozenset((p, q))]


def amounts_to_the_same(chain):
    """
    The units of the chain multiplied to a single relation. Returns the number of the unit and its sign.
    """
    result = unit(chain[-1])
    for u in reversed(chain[:-1]):
        result = doubled_product(unit(u), result)
    number = next(n for n, entry in enumerate(result) if entry)
    return number, result[number]


def taken_on(chain, z):
    """The steps of the chain one after another, the last one first, on the unit z."""
    result = unit(z)
    for u in reversed(chain):
        result = [inner(row, result) for row in LEFT[u]]
    return result


def around(loop, value):
    """
    Goes around the loop of perspectives once, on the given value. The signs of the steps are chosen such
    that they cancel as relations. Returns 1 if the value comes back, and -1 for its opposite.
    """
    chain = [step_between(p, q) for p, q in zip(loop, loop[1:] + loop[:1])]
    number, sign = amounts_to_the_same(chain)
    assert number == 0
    z = UNIT_OF_GROUP[value]
    return sign * taken_on(chain, z)[z]


def check_chains():
    print("\n5. What a chain adds")
    quaternion_steps = [left_multiplication(unit(u, 4)) for u in range(4)]
    check("with three perspectives a chain of two steps is always one relation",
          all(times(quaternion_steps[u], quaternion_steps[v])
              == left_multiplication(doubled_product(unit(u, 4), unit(v, 4)))
              for u, v in product(range(4), repeat=2)))
    generator = random.Random(5)
    chain_law = True
    for _ in range(40):
        x, y, z = (random_octonion(generator) for _ in range(3))
        xy, yx = doubled_product(x, y), doubled_product(y, x)
        inside, outside = taken_apart(z, (unit(0), x, y, xy))
        one_after_the_other = doubled_product(x, doubled_product(y, z))
        chain_law = chain_law and one_after_the_other == [
            p + q for p, q in zip(doubled_product(xy, inside), doubled_product(yx, outside))]
    check("x(yz) = (xy)z for what lies in the space of x and y, and (yx)z for what lies outside, for any "
          "octonions", chain_law)

    four, everyone = even_groups(4), frozenset(range(4))
    triangles = list(combinations(range(4), 3))
    check("around a triangle a value comes back as its opposite exactly if the fourth is involved in it",
          all((around(t, z) == -1) == bool(z & (everyone - set(t))) for t in triangles for z in four))
    squares = [(0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 1, 3)]
    check("around a square exactly if it leads across from the one pair of opposite corners to the other",
          all((around(s, z) == -1) == bool(len(z & {s[0], s[2]}) % 2) for s in squares for z in four))


# ---------------------------------------------------------------------------
# 6. Three ways from A to B
# ---------------------------------------------------------------------------

WAYS = {"directly": (step_between(A, B),),
        "through me": (step_between(A, ME), step_between(ME, B)),
        "through you": (step_between(A, YOU), step_between(YOU, B))}
SEEN_AT_MY_END, SEEN_AT_YOURS = {1, 2, 3}, {1}


def chain_as_table(chain):
    """The steps of the chain one after another, as one table."""
    result = ONE
    for u in chain:
        result = times(result, LEFT[u])
    return result


def who_stands_out(z):
    """Which of the three ways gives the opposite of the two others on the unit z. "nobody" if they agree."""
    results = {way: taken_on(chain, z) for way, chain in WAYS.items()}
    opposite = lambda result: [-entry for entry in result]
    for way in WAYS:
        others = [results[other] for other in WAYS if other != way]
        if all(results[way] == opposite(other) for other in others):
            return way
    assert all(result == results["directly"] for result in results.values())
    return "nobody"


def products_of(steps):
    """All chains in which every one of the steps occurs at most once, in the given order."""
    chains = [identity(len(steps[0]))]
    for further in steps:
        chains += [times(chain, further) for chain in chains]
    return chains


def facts_among(steps):
    """The chains that ask a yes/no question whose answer none of the steps changes."""
    everything = identity(len(steps[0]))
    return [chain for chain in products_of(steps)
            if chain != everything and times(chain, chain) == everything
            and all(is_zero(commutator(chain, s)) for s in steps)]


def check_three_ways():
    print("\n6. Three ways from A to B")
    check("directly, through me and through you come to the same as relations",
          {amounts_to_the_same(chain) for chain in WAYS.values()} == {(step_between(A, B), 1)})
    stands_out = {part: {who_stands_out(z) for z in units} for part, units in PARTS.items()}
    check("as chains they agree on both. On mine the way through you stands out, on yours the way through "
          "me, and on neither the direct way",
          stands_out == {"both": {"nobody"}, "mine": {"through you"}, "yours": {"through me"},
                         "neither": {"directly"}})

    # What comes along the line towards me starts in one of the four parts and arrives in one of the four.
    kinds, charges_fit = {}, True
    for starts, arrives in product(PARTS, repeat=2):
        at_yours, at_mine = who_stands_out(PARTS[starts][0]), who_stands_out(PARTS[arrives][0])
        charge = {charge_of(psi, electric_charge())
                  for psi in relations_from_part_to_part(starts, arrives, 1)}
        kinds[at_yours, at_mine] = charge
        through_me_or_you_is_alike = at_mine in ("nobody", "directly")
        expected = (0 if through_me_or_you_is_alike else -1) + (0 if at_yours == "nobody" else Fraction(2, 3))
        charges_fit = charges_fit and charge == {expected}
    check("sixteen kinds: at each end nobody stands out or one of the three ways", len(kinds) == 16)
    check("electric charge: 0 if the ways through me and through you agree at my end and -1 if not, and 2/3 "
          "more if one of the ways stands out at yours", charges_fit)
    in_my_space = lambda z: z in QUATERNIONS
    check("what lies in my space, and is right-handed, is that for which the direct way and the way through me "
          "agree", all((taken_on(WAYS["directly"], z) == taken_on(WAYS["through me"], z)) == in_my_space(z)
                       for z in range(8)))

    known = lambda steps: [way for way, chain in WAYS.items() if set(chain) <= steps]
    check("with the steps that are known at my end I can go directly and through me, at yours only directly",
          known(SEEN_AT_MY_END) == ["directly", "through me"] and known(SEEN_AT_YOURS) == ["directly"])
    unnoticed_by = lambda turns: [way for way, chain in WAYS.items()
                                  if all(is_zero(commutator(turn, chain_as_table(chain))) for turn in turns)]
    check("the weak turns at my end change the way through you and no other, the turns of colour at yours change "
          "the ways through me and through you",
          unnoticed_by(automorphisms_fixing(QUATERNIONS)) == ["directly", "through me"]
          and unnoticed_by(automorphisms_fixing(COMPLEX)) == ["directly"])

    steps = [acting(LEFT[u], ONE) for u in sorted(SEEN_AT_MY_END)]
    steps += [acting(ONE, LEFT[u]) for u in sorted(SEEN_AT_YOURS)]
    direct_against_through_me = acting(
        back_and_out(chain_as_table(WAYS["directly"]), chain_as_table(WAYS["through me"])), ONE)
    facts = facts_among(steps)
    check("among all chains of the steps that are known there is one fact for all: whether the direct way and "
          "the way through me agree",
          len(facts) == 1 and facts[0] in (direct_against_through_me, scaled(-1, direct_against_through_me)))
    check("with any one step more at my end, which leads out of my space, there is none",
          all(not facts_among(steps + [acting(LEFT[mark], ONE)]) for mark in (4, 5, 6, 7)))


# ---------------------------------------------------------------------------
# 7. Each loss is the one before
# ---------------------------------------------------------------------------

def table_of(size):
    """The products of all units of the numbers with the given size."""
    units = [unit(n, size) for n in range(size)]
    return {(a, b): doubled_product(units[a], units[b]) for a, b in product(range(size), repeat=2)}


def what_holds(size):
    """
    Four questions to the table with 1, 2, 4, 8 or 16 values. It is enough to ask them for the units,
    because the products of mixtures are mixtures of the products.
    """
    units, table = range(size), table_of(size)
    sign_and_place = {}
    for pair, result in table.items():
        place = next(n for n, entry in enumerate(result) if entry)
        sign_and_place[pair] = place, result[place]

    def grouped(a, b, c, first_two_first):
        if first_two_first:
            place, sign = sign_and_place[a, b]
            end, other_sign = sign_and_place[place, c]
        else:
            place, sign = sign_and_place[b, c]
            end, other_sign = sign_and_place[a, place]
        return end, sign * other_sign

    lengths_kept = True
    for a, b, c in product(units, repeat=3):
        # The unit d for which c d leads to the same place as a b
        place, sign = sign_and_place[a, b]
        d = next(d for d in units if sign_and_place[c, d][0] == place)
        crossed = sign_and_place[a, d], sign_and_place[c, b]
        total = sign * sign_and_place[c, d][1]
        total += crossed[0][1] * crossed[1][1] if crossed[0][0] == crossed[1][0] else 0
        lengths_kept = lengths_kept and total == (2 if a == c and b == d else 0)
    return {
        "there is back": all(conjugate(unit(a, size)) == unit(a, size) for a in units),
        "the order is free": all(table[a, b] == table[b, a] for a, b in table),
        "the grouping is free": all(grouped(a, b, c, True) == grouped(a, b, c, False)
                                    for a, b, c in product(units, repeat=3)),
        "nothing is lost": lengths_kept,
    }


def check_losses():
    print("\n7. Each loss is the one before")
    generator = random.Random(7)
    way_back = order = grouping = sizes_fit = True
    for _ in range(40):
        x, y, z = (random_octonion(generator) for _ in range(3))
        xy, yx = doubled_product(x, y), doubled_product(y, x)
        # What lies outside: of 1, of the line of x, and of the space of x and y.
        _, x_outside = taken_apart(x, (unit(0),))
        _, y_outside = taken_apart(y, (unit(0), x))
        _, z_outside = taken_apart(z, (unit(0), x, y, xy))
        there_and_back = difference(x, conjugate(x))
        two_orders = difference(xy, yx)
        two_groupings = difference(doubled_product(xy, z), doubled_product(x, doubled_product(y, z)))
        way_back = way_back and there_and_back == [2 * entry for entry in x_outside]
        order = order and two_orders == doubled_product(there_and_back, y_outside)
        grouping = grouping and two_groupings == doubled_product(two_orders, z_outside)
        length = inner(x_outside, x_outside)
        area = length * inner(y_outside, y_outside)
        volume = area * inner(z_outside, z_outside)
        sizes_fit = sizes_fit and [inner(d, d) for d in (there_and_back, two_orders, two_groupings)] == [
            4 * length, 4 * area, 4 * volume]
    check("there and back differ by twice the part of x outside 1", way_back)
    check("two orders differ by this, times the part of y outside the line of x", order)
    check("two groupings differ by this, times the part of z outside the space of x and y", grouping)
    check("so these differences are twice a length, an area and a volume", sizes_fit)
    volumes_fit = True
    for _ in range(4):
        x, y, z = (somewhere(generator) for _ in range(3))
        two_groupings = difference(doubled_product(doubled_product(x, y), z),
                                   doubled_product(x, doubled_product(y, z)))
        # The steps z, y and x lead from conj(z) to 1, on to y, and on to x y. The one who stands at 1
        # glues. From the first of the four to the last it is then (x y) z directly, and x (y z) through
        # the third.
        places = [conjugate(z), unit(0), y, doubled_product(x, y)]
        volumes_fit = volumes_fit and inner(two_groupings, two_groupings) == 4 * (
            volume_squared(places) - seventh_number(places) ** 2)
    check("the volume is the one from Four Perspectives, V V - s s", volumes_fit)

    lost = True
    for size in (1, 2, 4, 8):
        for _ in range(20):
            a, b, c, d = (random_octonion(generator, size) for _ in range(4))
            result = doubled_product(a + b, c + d)
            missing = inner(result, result) - inner(a + b, a + b) * inner(c + d, c + d)
            two_ways = difference(doubled_product(doubled_product(d, a), c),
                                  doubled_product(d, doubled_product(a, c)))
            lost = lost and missing == 2 * inner(two_ways, b)
    check("with one more perspective |(a + b l)(c + d l)|^2 - |a + b l|^2 |c + d l|^2 = 2 <(da)c - d(ac), b>, "
          "the difference of two groupings without it", lost)
    holds = {size: what_holds(size) for size in (1, 2, 4, 8, 16)}
    questions = ["there is back", "the order is free", "the grouping is free", "nothing is lost"]
    check("what holds: " + ", ".join(questions) + ": 4, 3, 2, 1 and 0 of these for 1, 2, 4, 8 and 16 values",
          [[holds[size][q] for q in questions] for size in holds]
          == [[False] * lost_so_far + [True] * (4 - lost_so_far) for lost_so_far in range(5)])
    check("each of them holds with one more perspective exactly if the one before it holds without",
          all(holds[2 * size][later] == holds[size][earlier]
              for size in (1, 2, 4, 8) for earlier, later in zip(questions, questions[1:])))


if __name__ == "__main__":
    check_one_demand()
    check_ends()
    check_velocity()
    check_four()
    check_chains()
    check_three_ways()
    check_losses()
    print("\nAll checks passed." if octonions.all_checks_passed else "\nSome checks FAILED.")
