"""
Draws the figure of the note "A Space of One's Own"
===================================================

Three spaces around a line, drawn like three pages of a book around its spine, with one dimension
less than they have. The three pictures show what is known of them at the other end of a relation,
at one's own end, and at one's own end once the space of the other is marked. The result is
written to notes/figures/spaces-around-a-line.svg.

The geometry is that of draw_views_of_a_tetrahedron.py, which has to lie in the same folder.
Nothing has to be installed. Run it with

    python3 draw_spaces_around_a_line.py
"""

from math import cos, radians, sin
from pathlib import Path

from draw_views_of_a_tetrahedron import INK, SOFT, View, draw_line, draw_text, elements

TARGET = Path(__file__).resolve().parent.parent / "notes" / "figures" / "spaces-around-a-line.svg"

WIDTH, HEIGHT = 940, 322
MINE, YOURS, UNKNOWN = "#0072B2", "#C44E00", "#8A8A8A"

HALF_LINE, PAGE_DEPTH = 1.05, 1.10              # in the units of the picture
# The view is chosen so that a good part of each page can be seen: the first page lies above the line,
# the second in front of it, and the third behind the second.
LOOKING_FROM = (-0.38, -0.66, 0.64)
PAGE_ANGLES = (36, 156, 276)                    # around the line, in degrees
WORDS_AT = ((0.0, 0.55), (0.05, 0.50), (-0.62, 0.62))         # on each page: along the line, outwards


def outwards_at(angle):
    """From the line to the far edge of the page at this angle."""
    return 0, PAGE_DEPTH * cos(radians(angle)), PAGE_DEPTH * sin(radians(angle))


def paler(colour, share):
    """A colour mixed with white. The pages are solid, so that a nearer one covers one behind it."""
    channels = (int(colour[n:n + 2], 16) for n in (1, 3, 5))
    return "#" + "".join(f"{round(255 - share * (255 - channel)):02X}" for channel in channels)


def draw_page(view, angle, words_at, words, colour, known):
    """One space around the line: a page from the line outwards, at an angle around the line."""
    outwards = outwards_at(angle)
    corners = [(-HALF_LINE, 0, 0), (HALF_LINE, 0, 0),
               (HALF_LINE, *outwards[1:]), (-HALF_LINE, *outwards[1:])]
    points = " ".join("{:.1f},{:.1f}".format(*view.place(corner)) for corner in corners)
    dash = "" if known else ' stroke-dasharray="5 4"'
    elements.append(f'<polygon points="{points}" fill="{paler(colour, 0.32 if known else 0.12)}" '
                    f'stroke="{colour}" stroke-width="1.8" stroke-linejoin="round"{dash}/>')
    along, out = words_at
    x, y = view.place((along * HALF_LINE, out * outwards[1], out * outwards[2]))
    draw_text((x, y + 5), words, 15, colour if known else SOFT, "bold")


def draw_book(centre, pages):
    """Three pages around the line. Each is given by its words, its colour and whether it is known."""
    view = View(LOOKING_FROM, (0, 0, 1), centre, 96)
    farthest_first = sorted(zip(PAGE_ANGLES, WORDS_AT, pages),
                            key=lambda item: view.nearness(outwards_at(item[0])))
    for angle, words_at, page in farthest_first:
        draw_page(view, angle, words_at, *page)
    start, end = (view.place((side * 1.16 * HALF_LINE, 0, 0)) for side in (-1, 1))
    draw_line(start, end, INK, 4)
    draw_text((end[0] + 23, end[1] + 3), "both", 15, INK, "bold")


def draw_figure():
    title, middle, caption = 22, 160, 284                                     # heights on the page
    not_known = ("?", UNKNOWN, False)
    mine, yours = ("mine", MINE, True), ("yours", YOURS, True)
    pictures = (
        ("Your end", (not_known, not_known, not_known),
         "I know only the line", "strong force"),
        ("My end", (mine, not_known, not_known),
         "I know my own space", "weak force"),
        ("My end, with your space marked", (mine, yours, ("neither", UNKNOWN, False)),
         "one part is left that is in neither", "electric charge"),
    )
    for n, (heading, pages, known, force) in enumerate(pictures):
        x = 160 + 310 * n
        draw_text((x, title), heading, 16, INK, "bold")
        draw_book((x, middle), pages)
        draw_text((x, caption), known)
        draw_text((x, caption + 22), force, 15, INK)


def as_svg():
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" '
        'font-family="Helvetica, Arial, sans-serif" role="img">',
        "  <title>What I know of the three spaces around the line between us</title>",
        "  <desc>Three pages around a line, in three pictures. The line is in both spaces. At your "
        "end none of the three pages is known, which is the strong force. At my end one is mine and "
        "two are not known, which is the weak force. With your space marked, one part is left that "
        "lies in neither space, and its turn is electric charge.</desc>",
        f'  <rect width="{WIDTH}" height="{HEIGHT}" fill="#FFFFFF"/>',
    ]
    return "\n".join(lines + ["  " + element for element in elements] + ["</svg>"]) + "\n"


if __name__ == "__main__":
    draw_figure()
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(as_svg(), encoding="utf-8")
    print(f"written: {TARGET}")
