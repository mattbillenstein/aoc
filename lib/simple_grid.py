'''
faster, simpler grid interface using just functions, lists, and chars
'''

from types import SimpleNamespace

_gfx = None

def gprint(g):
    for row in g:
        print(row if isinstance(row, str) else ''.join(row))

def giter(g):
    for y, r in enumerate(g):
        for x, c in enumerate(r):
            yield ((x, y), c)

def gcopy(g):
    return [list(r) for r in g]

def gfreeze(g):
    return tuple(''.join(_) for _ in g)

def stepc(g, pt, dir):
    x, y = pt
    if dir == '>':
        x += 1
    elif dir == '<':
        x -= 1
    elif dir == 'v':
        y += 1
    elif dir == '^':
        y -= 1

    if 0 <= x < len(g[0]) and 0 <= y < len(g):
        return ((x, y), g[y][x])
    return None, None

def getc(g, pt):
    return g[pt[1]][pt[0]]

def setc(g, pt, c):
    g[pt[1]][pt[0]] = c

def neighbors4(g, pt):
    x, y = pt
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        xp, yp = x + dx, y + dy
        if 0 <= xp < len(g[0]) and 0 <= yp < len(g):
            yield (xp, yp), g[yp][xp]

def neighbors4d(g, pt):
    x, y = pt
    for dx, dy in [(-1, -1), (1, 1), (1, -1), (-1, 1)]:
        xp, yp = x + dx, y + dy
        if 0 <= xp < len(g[0]) and 0 <= yp < len(g):
            yield (xp, yp), g[yp][xp]

def swapc(g, pt1, pt2):
    tmp = getc(g, pt1)
    setc(g, pt1, getc(g, pt2))
    setc(g, pt2, tmp)

def gsize(g):
    return len(g[0]), len(g)

def gbox(g):
    # bounding box coordinates inclusive
    return (0, 0), (len(g[0])-1, len(g)-1)

def gdraw(g, ppg=1, colors=None, clear=False, filename=None):
    global _gfx

    assert ppg >= 1, ppg

    size = gsize(g)

    if _gfx is None or clear or _gfx.size != size:
        import pygame
        pygame.quit()

        _gfx = SimpleNamespace()
        pygame.init()

        _gfx.size = size

        w, h = ppg * size[0], ppg * size[1]

        if not filename:
            _gfx.display = pygame.display
            _gfx.display.set_mode((w, h))
            _gfx.pa = pygame.PixelArray(pygame.display.get_surface())
        else:
            _gfx.surface = pygame.Surface((w, h))
            _gfx.pa = pygame.PixelArray(_gfx.surface)
        _gfx.ppg = ppg

        base_colors = {' ': 0, '.': 0, '#': 192, 'X': (255, 0, 0), 'O': (0, 0, 255)}
        if colors:
            tmp = colors
            colors = base_colors
            base_colors.update(tmp)
        else:
            colors = base_colors

        _gfx.colors = {c: (v, v, v) if isinstance(v, int) else v for c, v in colors.items()}

    # fill background
    _gfx.pa[:] = bg = _gfx.colors[' ']

    # pixels per grid
    ppg = _gfx.ppg

    ox, oy = gbox(g)[0]

    for pt, c in giter(g):
        if (col := _gfx.colors[c]) != bg:
            gx = pt[0] - ox
            gy = pt[1] - oy
            _gfx.pa[gx*ppg:gx*ppg + ppg, gy*ppg : gy*ppg + ppg] = col

    if not filename:
        _gfx.display.update()
    else:
        pygame.image.save(_gfx.surface, filename)
