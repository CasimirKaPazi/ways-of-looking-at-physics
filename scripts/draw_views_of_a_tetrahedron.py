"""
Draws the figure of the note "From Votes to Relations"
======================================================

One tetrahedron, as three voters see it and as their majority sees it. The positions of the
corners are computed from the directions, the rest is layout. The result is written to
notes/figures/views-of-a-tetrahedron.svg.

Nothing has to be installed. Run it with

    python3 draw_views_of_a_tetrahedron.py
"""

from math import cos, radians, sin, sqrt
from pathlib import Path

TARGET = Path(__file__).resolve().parent.parent / "notes" / "figures" / "views-of-a-tetrahedron.svg"

# The one who ranks (v) and the three alternatives, on corners of a cube.
CORNER = {"v": (1, 1, 1), "a": (1, -1, -1), "b": (-1, 1, -1), "c": (-1, -1, 1)}
EDGES = ("va", "vb", "vc", "ab", "bc", "ca")

WIDTH, HEIGHT = 940, 292
COLOUR = {"v": "#222222", "a": "#0072B2", "b": "#C44E00", "c": "#00795A"}
INK, HIDDEN_EDGE, SOFT, CUBE, MAJORITY = "#222222", "#8A8A8A", "#6B6B6B", "#BDBDBD", "#A3195B"

elements = []                                   # the lines of the picture, in drawing order


# ---------------------------------------------------------------------------
# Geometry
# ---------------------------------------------------------------------------

def dot(x, y):
    return sum(p * q for p, q in zip(x, y))


def cross(x, y):
    return (x[1] * y[2] - x[2] * y[1], x[2] * y[0] - x[0] * y[2], x[0] * y[1] - x[1] * y[0])


def of_length_one(x):
    length = sqrt(dot(x, x))
    return tuple(entry / length for entry in x)


class View:
    """The picture seen from a direction, with another direction pointing upwards in it."""

    def __init__(self, direction, upwards, centre, scale):
        self.direction = of_length_one(direction)
        self.right = of_length_one(cross(upwards, self.direction))
        self.up = cross(self.direction, self.right)
        self.centre, self.scale = centre, scale

    def place(self, point):
        """Position on the page, where the second coordinate counts downwards."""
        return (self.centre[0] + self.scale * dot(point, self.right),
                self.centre[1] - self.scale * dot(point, self.up))

    def nearness(self, point):
        return dot(point, self.direction)

    def is_hidden(self, edge):
        """An edge is hidden if the opposite edge crosses it in the picture and is nearer."""
        ends = [CORNER[name] for name in edge]
        others = [CORNER[name] for name in CORNER if name not in edge]
        p, q = (self.place(point) for point in ends)
        r, s = (self.place(point) for point in others)

        def side(first, second, point):
            return ((second[0] - first[0]) * (point[1] - first[1])
                    - (second[1] - first[1]) * (point[0] - first[0]))

        if side(p, q, r) * side(p, q, s) > -1e-6 or side(r, s, p) * side(r, s, q) > -1e-6:
            return False                                                      # they do not cross
        along = side(r, s, p) / (side(r, s, p) - side(r, s, q))               # where, on the edge
        along_other = side(p, q, r) / (side(p, q, r) - side(p, q, s))         # and on the other one
        nearness = (1 - along) * self.nearness(ends[0]) + along * self.nearness(ends[1])
        nearness_of_other = ((1 - along_other) * self.nearness(others[0])
                             + along_other * self.nearness(others[1]))
        return nearness < nearness_of_other


# ---------------------------------------------------------------------------
# Pieces of the picture
# ---------------------------------------------------------------------------

def draw_line(p, q, colour=INK, width=2.4, dashed=False, tip=None):
    dash = ' stroke-dasharray="5 4"' if dashed else ""
    arrow = f' marker-end="url(#{tip})"' if tip else ""
    elements.append(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" '
                    f'stroke="{colour}" stroke-width="{width}"{dash}{arrow}/>')


def draw_text(p, words, size=14, colour=SOFT, weight="normal"):
    elements.append(f'<text x="{p[0]:.1f}" y="{p[1]:.1f}" font-size="{size}" fill="{colour}" '
                    f'text-anchor="middle" font-weight="{weight}">{words}</text>')


def draw_going_around(centre, start, sweep, radius=27):
    """An arrow along a circle, counterclockwise. Angles in degrees."""
    def at(angle):
        return centre[0] + radius * cos(radians(angle)), centre[1] - radius * sin(radians(angle))

    p, q = at(start), at(start + sweep)
    elements.append(f'<path d="M {p[0]:.1f} {p[1]:.1f} A {radius} {radius} 0 {int(sweep > 180)} 0 '
                    f'{q[0]:.1f} {q[1]:.1f}" fill="none" stroke="{SOFT}" stroke-width="1.6" '
                    'marker-end="url(#tip)"/>')


def draw_tetrahedron(view, radius=12):
    for edge in sorted(EDGES, key=lambda edge: not view.is_hidden(edge)):     # hidden ones first
        hidden = view.is_hidden(edge)
        draw_line(view.place(CORNER[edge[0]]), view.place(CORNER[edge[1]]),
                  HIDDEN_EDGE if hidden else INK, 1.8 if hidden else 2.4, hidden)
    for name, point in CORNER.items():
        x, y = view.place(point)
        elements.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{radius}" fill="{COLOUR[name]}"/>')
        draw_text((x, y + 5), name, 15, "#FFFFFF", "bold")


def draw_cube_with_directions(centre):
    view = View((1.0, 0.15, 0.5), (0, 0, 1), centre, 44)
    points = [(x, y, z) for x in (1, -1) for y in (1, -1) for z in (1, -1)]
    for n, p in enumerate(points):
        for q in points[n + 1:]:
            if sum(a != b for a, b in zip(p, q)) == 1:
                draw_line(view.place(p), view.place(q), CUBE, 1.2)
    draw_tetrahedron(view, radius=11)
    # each voter looks straight at a side, the majority straight at the corner v
    for start, end in (((3.0, 0, 0), (1.05, 0, 0)), ((0, 2.05, 0), (0, 1.08, 0)),
                       ((0, 0, 2.05), (0, 0, 1.08))):
        draw_line(view.place(start), view.place(end), SOFT, 2.0, tip="tip")
    draw_line(view.place((2.6, 2.6, 2.6)), view.place((1.32, 1.32, 1.32)), MAJORITY, 3.0,
              tip="bold-tip")


# ---------------------------------------------------------------------------
# The figure
# ---------------------------------------------------------------------------

def draw_figure():
    title, ranking, middle, caption = 20, 42, 158, 262                        # heights on the page

    draw_cube_with_directions((140, middle + 10))
    draw_text((140, title), "One tetrahedron")
    draw_text((140, caption), "seen from four directions")

    # ranking, direction to look from, what points upwards, place on the page
    voters = (("abc", (0, 1, 0), (1, 0, 0), 342),
              ("bca", (0, 0, 1), (0, 1, 0), 502),
              ("cab", (1, 0, 0), (0, 0, 1), 662))
    for order, direction, upwards, x in voters:
        draw_tetrahedron(View(direction, upwards, (x, middle), 46))
        draw_going_around((x, middle), 62, 248)
        draw_text((x, ranking), " &gt; ".join(order), 16, INK)
        draw_text((x, caption), f"{order[1]} is in the middle")
    draw_text((502, title), "as three voters see it")

    x, lower = 836, middle + 14
    draw_tetrahedron(View(CORNER["v"], CORNER["a"], (x, lower), 46))
    draw_going_around((x, lower), 100, 320)
    draw_text((x, title), "as their majority sees it", colour=MAJORITY)
    draw_text((x, ranking), "a &gt; b &gt; c &gt; a", 16, INK)
    draw_text((x, caption), "v is in the middle")


def as_svg():
    def arrow_head(name, colour, size):
        return (f'<marker id="{name}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="{size}" '
                f'markerHeight="{size}" orient="auto"><path d="M 0 1 L 9 5 L 0 9 z" fill="{colour}"/>'
                '</marker>')

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" '
        'font-family="Helvetica, Arial, sans-serif" role="img">',
        "  <title>One tetrahedron, seen by three voters and by their majority</title>",
        "  <desc>Four corners: v, who ranks, and the alternatives a, b and c. Each of three voters "
        "sees a square, and going around it counterclockwise from v gives a ranking. The majority "
        "looks from the mean of their directions and sees v in the middle of the triangle a, b, c."
        "</desc>",
        "  <defs>",
        "    " + arrow_head("tip", SOFT, 6),
        "    " + arrow_head("bold-tip", MAJORITY, 4.5),
        "  </defs>",
        f'  <rect width="{WIDTH}" height="{HEIGHT}" fill="#FFFFFF"/>',
    ]
    return "\n".join(lines + ["  " + element for element in elements] + ["</svg>"]) + "\n"


if __name__ == "__main__":
    draw_figure()
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(as_svg(), encoding="utf-8")
    print(f"written: {TARGET}")
