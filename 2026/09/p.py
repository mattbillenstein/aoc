#!/usr/bin/env pypy3

import copy
import itertools
import math
import sys
import time
from collections import defaultdict
from functools import lru_cache
from pprint import pprint

DEBUG = sys.argv.count('-v')

def debug(*args):
    if DEBUG:
        print(*args)

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    g = []
    for line in lines:
        g.append([_ for _ in line])
    return (g,)

# faster, simpler grid interface using just lists and chars

def gprint(g):
    for row in g:
        print(''.join(row))

def giter(g):
    for y, r in enumerate(g):
        for x, c in enumerate(r):
            yield ((x, y), c)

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

    if 0 <= x < len(g) and 0 <= y < len(g[0]):
        return ((x, y), g[y][x])
    return None, None

def getc(g, pt):
    return g[pt[1]][pt[0]]

def neighbors4(g, pt):
    x, y = pt
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        xp, yp = x + dx, y + dy
        if 0 <= xp < len(g[0]) and 0 <= yp < len(g):
            yield (xp, yp)

def deduce(g):
    changed = 1
    while changed > 0:
        changed = 0

        def setc(pt, c):
            nonlocal changed
            x, y = pt
            g[y][x] = c
            changed += 1

        for pt, c in giter(g):
            n = {_: stepc(g, pt, _)[1] for _ in '<>^v'}

            #print(pt, c, n, changed)

            # corners
            if c == '.':
                if n['<'] in (None, '#', '7', 'J', '|'):
                    if n['^'] in (None, '#', 'J', 'L', '-'):
                        # cannot connect left or up = F
                        setc(pt, 'F')
                    elif n['v'] in (None, '#', 'F', '7', '-'):
                        # cannot connect left or down = L
                        setc(pt, 'L')
                    elif n['>'] in (None, '#', '|', 'F', 'L',):
                        # cannot connect left or right = |
                        setc(pt, '|')

                if n['>'] in (None, '#', 'L', 'F', '|'):
                    if n['^'] in (None, '#', 'J', 'L', '-'):
                        # cannot connect right or up = 7
                        setc(pt, '7')
                    elif n['v'] in (None, '#', 'F', '7', '-'):
                        # cannot connect right or down = J
                        setc(pt, 'J')

                if n['^'] in (None, '#', 'L', 'J', '-'):
                    if n['v'] in (None, '#', 'F', '7', '-'):
                        # cannot connect up or down = -
                        setc(pt, '-')

                if n['<'] in ('F', 'L', '-'):
                    if n['>'] in ('7', 'J', '-'):
                        # connects both left and right = -
                        setc(pt, '-')

                if n['^'] in ('F', '7', '|'):
                    if n['v'] in ('L', 'J', '|'):
                        # connects both up and down = |
                        setc(pt, '|')
                    elif n['<'] in ('F', '-', 'L',):
                        # connects up and left = J
                        setc(pt, 'J')
                    elif n['>'] in ('7', '-', 'J'):
                        # connects up and right = L
                        setc(pt, 'L')

                if n['v'] in ('L', 'J', '|'):
                    if n['<'] in ('L', '-', 'F'):
                        # connects down and left = 7
                        setc(pt, '7')
                    elif n['>'] in ('7', '-', 'J'):
                        # connects down and right = F
                        setc(pt, 'F')

def cost(g):
    costs = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    tot = 0
    for pt, c in giter(g):
        tot += costs.get(c, 0) * (1 + pt[0]*1000 + pt[1])
    return tot

def part1(g):
    g = copy.deepcopy(g)
    if DEBUG > 0:
        gprint(g)

    deduce(g)

    if DEBUG > 0:
        print()
        gprint(g)

    print(cost(g))

def find_start(g):
    options = {
        'F': '>',
        'L': '^',
        'J': '<',
        '7': 'v',
        '-': '>',
        '|': 'v',
    }
    for pt, c in giter(g):
        if c in options:
            return pt, options[c]
    assert 0

def trace(g, start=None, dir=None):
    cnt = sum(1 if c in 'FLJ7-|' else 0 for _, c in giter(g))

    if not start:
        start, dir = find_start(g)
    pt = start

    visited = set([pt])
    while 1:
        pt, c = stepc(g, pt, dir)

        if c == '.':
            # tiling check mode, this is ok
            return True

        if pt is None:
            # off the grid
            break

        if pt in visited:
            return len(visited) == sum(1 if v in '-|F7JL' else 0 for _, v in giter(g))

        if c == '#' \
            or (dir == '>' and c in 'FL|') \
            or (dir == '<' and c in '7J|') \
            or (dir == 'v' and c in '7F-') \
            or (dir == '^' and c in 'JL-'):
            # dead end
            break

        visited.add(pt)

        if c == 'F':
            assert dir in '^<', dir
            dir = '>' if dir == '^' else 'v'
        elif c == 'J':
            assert dir in '>v', dir
            dir = '^' if dir == '>' else '<'
        elif c == '7':
            assert dir in '>^', dir
            dir = 'v' if dir == '>' else '<'
        elif c == 'L':
            assert dir in '<v', dir
            dir = '^' if dir == '<' else '>'

    return False

def flood(g, pt):
    # flood fill empty cells at pt to build region
    q = [pt]
    visited = set()
    while q:
        pt = q.pop()
        visited.add(pt)
        for npt in neighbors4(g, pt):
            c = g[npt[1]][npt[0]]
            if c == '.' and npt not in visited:
                q.append(npt)
    return tuple(sorted(visited, key=lambda pt: (pt[1], pt[0])))

def check_tiling(g, tiling):
    g = copy.deepcopy(g)
    for pt, c in tiling.items():
        g[pt[1]][pt[0]] = c

    #gprint(g)

    dirs = {
        'F': '>',
        'L': '^',
        'J': '<',
        '7': 'v',
        '-': '>',
        '|': 'v',
    }

    for pt, c in tiling.items():
        if not trace(g, pt, dirs[c]):
            return False
    return True

def foo():
    # check the tiling is valid, if it has loops, reject it
    print(tiling)
    for pt, c in tiling.items():
        print()
        visited = set()
        dir = dirs[c]

        while 1:
            print(pt, c, dir)
            visited.add(pt)
            x, y = pt
            if dir == '>':
                pt = (x+1, y)
            elif dir == '<':
                pt = (x-1, y)
            elif dir == 'v':
                pt = (x, y+1)
            elif dir == '^':
                pt = (x, y-1)

            if pt in visited:
                # looped
                return False

            c = tiling.get(pt)
            if not c:
                break

            dir = {
                '>': {'-': '>', 'J': '^', '7': 'v'},
                '<': {'-': '<', 'L': '^', 'F': 'v'},
                'v': {'|': 'v', 'L': '>', 'J': '<'},
                '^': {'|': '^', 'F': '>', '7': '<'},
            }[dir][c]

    return True


def fill(g, region, tiling=None):
    # Yield valid tilings for region
    tiling = dict(tiling or {})
    pt, region = region[0], region[1:]

    n = {}
    for look in '<>^v':
        npt, nc = stepc(g, pt, look)
        n[look] = tiling.get(npt, nc)

    c_up     = n['^'] in ('F', '7', '|')
    c_down   = n['v'] in ('L', 'J', '|')
    c_left   = n['<'] in ('F', 'L', '-')
    c_right  = n['>'] in ('J', '7', '-')
    nc_up    = n['^'] in (None, '#', 'L', 'J', '-')
    nc_down  = n['v'] in (None, '#', 'F', '7', '-')
    nc_left  = n['<'] in (None, '#', 'J', '7', '|')
    nc_right = n['>'] in (None, '#', 'F', 'L', '|')

    conds = [
        ('|', not nc_up and not nc_down and not c_left and not c_right),
        ('-', not nc_left and not nc_right and not c_up and not c_down),
        ('F', not nc_right and not nc_down and not c_up and not c_left),
        ('7', not nc_left and not nc_down and not c_up and not c_right),
        ('L', not nc_right and not nc_up and not c_down and not c_left),
        ('J', not nc_left and not nc_up and not c_down and not c_right),
    ]

    for c, cond in conds:
        if cond:
            tiling[pt] = c
            if region:
                for t in fill(g, region, tiling):
                    yield t
            else:
                if check_tiling(g, tiling):
                    yield dict(tiling)

def solve(g, regions):
    # recursively trace all possible tilings of the entire grid, this is still
    # pretty slow, how to prune?
    if not regions:
        #print()
        #gprint(g)
        if trace(g):
            return g
        return None

    g = copy.deepcopy(g)

    region, regions = regions[0], regions[1:]

    for tiling in region[1]:
        for pt, c in tiling.items():
            g[pt[1]][pt[0]] = c
        x = solve(g, regions)
        if x:
            return x

def part2(g):
    # try filling each empty region with a valid complete tiling and then
    # tracing
    g = copy.deepcopy(g)
    if DEBUG > 0:
        gprint(g)

    deduce(g)

    if DEBUG > 0:
        print()
        gprint(g)

    regions = []
    for pt, c in giter(g):
        if c == '.' and not any(pt in _[0] for _ in regions):
            region = flood(g, pt)
            tilings = list(fill(g, region))
            regions.append((region, tilings))

    for r, ts in regions:
        print(len(r), len(ts))
    print(math.prod(len(ts) for r, ts in regions))

    # now just dfs all combinations of tilings and trace
    g = solve(g, regions)

    if DEBUG > 0:
        print()
        gprint(g)

    print(cost(g))

def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)
    if '2' in sys.argv:
        part2(*data)

if __name__ == '__main__':
    main()
