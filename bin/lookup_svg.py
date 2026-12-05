"""Draws lookup.svg: a precinct on city blocks in perspective. Usage: python3 bin/lookup_svg.py > lookup.svg"""

# Map coordinates are in blocks: u to the right, v away from the viewer, origin where the P's base meets its middle
# street. Streets running away meet at a vanishing point straight above that street; the frame centers the P.
STREET = 10 / 150    # street width as a share of a block
DEPTH = 4.2          # how far the viewer stands from the P's base, in blocks
WIDE = 0.4           # a block's screen width over its screen distance below the vanishing point
FRAME_TOP = 0.25     # the frame's top edge, the P's base below the vanishing point being 1
FRAME_SIDE = 1.1     # the frame's side, in the same units


def screen(u, v):
    # one-point perspective: the vanishing point is at (0, 0) and the P's base is 1000 below it
    s = 1000 * DEPTH / (DEPTH + v)
    return u * WIDE * s, s


def clip(pts, x0, y0, x1, y1):
    # Sutherland-Hodgman against each side of the frame in turn
    for inside, cut in [
        (lambda p: p[0] >= x0, lambda p, q: (x0, p[1] + (q[1] - p[1]) * (x0 - p[0]) / (q[0] - p[0]))),
        (lambda p: p[0] <= x1, lambda p, q: (x1, p[1] + (q[1] - p[1]) * (x1 - p[0]) / (q[0] - p[0]))),
        (lambda p: p[1] >= y0, lambda p, q: (p[0] + (q[0] - p[0]) * (y0 - p[1]) / (q[1] - p[1]), y0)),
        (lambda p: p[1] <= y1, lambda p, q: (p[0] + (q[0] - p[0]) * (y1 - p[1]) / (q[1] - p[1]), y1)),
    ]:
        out = []
        for i, p in enumerate(pts):
            q = pts[i - 1]
            if inside(p):
                if not inside(q):
                    out.append(cut(q, p))
                out.append(p)
            elif inside(q):
                out.append(cut(q, p))
        pts = out
    return pts


def path(pts):
    return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z'


# The precinct, a P for precinct: two blocks wide, three deep, every corner on an intersection, the bowl closed by
# a diagonal across one block.
CELLS = [(-1, 0), (-1, 3), (1, 3), (1, 2), (0, 1), (0, 0)]
SHAPE = [screen(u, v) for u, v in CELLS]

SIDE = FRAME_SIDE * 1000
xs = [x for x, _ in SHAPE]
X0, Y0 = (min(xs) + max(xs) - SIDE) / 2, FRAME_TOP * 1000
X1, Y1 = X0 + SIDE, Y0 + SIDE

blocks = []
h = STREET / 2
for v in range(-3, 30):
    for u in range(-15, 15):
        corners = [(u + h, v + h), (u + 1 - h, v + h), (u + 1 - h, v + 1 - h), (u + h, v + 1 - h)]
        if DEPTH + v + h > 0.5:
            pts = clip([screen(*c) for c in corners], X0, Y0, X1, Y1)
            if len(pts) >= 3:
                blocks.append(path(pts))

print(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{X0:.1f} {Y0:.1f} {SIDE:.1f} {SIDE:.1f}">
  <rect x="{X0:.1f}" y="{Y0:.1f}" width="{SIDE:.1f}" height="{SIDE:.1f}" fill="#fff"/>
  <path d="{''.join(blocks)}" fill="#f0efeb"/>
  <path d="{path(SHAPE)}" fill="#e7c357" fill-opacity="0.6" stroke="#7a7a7a" stroke-width="{SIDE / 150:.1f}" stroke-linejoin="round"/>
</svg>''')
