'''
faster, simpler grid interface using just functions, lists, and chars
'''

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

def swapc(g, pt1, pt2):
    tmp = getc(g, pt1)
    setc(g, pt1, getc(g, pt2))
    setc(g, pt2, tmp)
