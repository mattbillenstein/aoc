#!/usr/bin/env pypy3

import itertools
import math
import sys
import time
from collections import defaultdict
from functools import lru_cache
from pprint import pprint

from graph import bfs
from simple_grid import *

DEBUG = sys.argv.count('-v')

def debug(*args):
    if DEBUG:
        print(*args)

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    grids = {}
    grid = []
    for line in lines:
        if line.startswith('Room'):
            room = line[6]
            if room not in grids:
                grids[room] = rooms = {'r': None, 'm': None, 'd': {}}
        elif line == '':
            if grid:
                if not rooms['r']:
                    rooms['r'] = grid
                elif not rooms['m']:
                    rooms['m'] = grid
            grid = []
        else:
            grid.append(line)
    rooms['m'] = grid
    return (grids,)

def expand(room, lvl, grids):
    # expand room and store adjacency list via bfs
    size = len(grids['T']['m'])
    m = size * size - 1
    g = [['.'] * (size * size) for _ in range(size * size)]
    for tpt, t in giter(grids[room]['r']):
        tile = grids[t]['r' if lvl > 0 else 'm']
        for pt, c in giter(tile):
            g[tpt[1] * size + pt[1]][tpt[0] * size + pt[0]] = c

    is_left = lambda pt: pt[0] == 0
    is_right = lambda pt: pt[0] == m
    is_top = lambda pt: pt[1] == 0
    is_bot = lambda pt: pt[1] == m

    # collect tile in/out points
    pts = set()
    if lvl == 0:
        for pt, c in giter(g):
            if c == '.' and (pt[0] in (0, m) or pt[1] in (0, m)):
                pts.add(pt)

        def neighbors(pt):
            return [npt for npt, c in neighbors4(g, pt) if c == '.']
    else:
        for tpt, t in giter(g):
            if tpt[0] in (0, m) or tpt[1] in (0, m):
                d = grids[t]['d'].get(lvl-1, {})
                for pt, L in d.items():
                    if (is_left(tpt) and is_left(pt)) \
                        or (is_right(tpt) and is_right(pt)) \
                        or (is_top(tpt) and is_top(pt)) \
                        or (is_bot(tpt) and is_bot(pt)):
                        pts.add((tpt, pt))

        # for reconstructing the path with distance
        prev = {}

        def neighbors(pt):
            # given (tpt, pt) is always going into the subgrid, emit neighbors
            # from this point going through the grid to the next grid input
            tpt, pt = pt
            t = getc(g, tpt)
            edges = grids[t]['d'].get(lvl-1, {}).get(pt, [])
            for dpt, dist in edges:
                if is_left(dpt):
                    npt, c = stepc(g, tpt, '<')
                    # same y, right
                    cpt = (m, dpt[1])
                elif is_right(dpt):
                    npt, c = stepc(g, tpt, '>')
                    # same y, left
                    cpt = (0, dpt[1])
                elif is_top(dpt):
                    npt, c = stepc(g, tpt, '^')
                    # same x, bot
                    cpt = (dpt[0], m)
                elif is_bot(dpt):
                    npt, c = stepc(g, tpt, 'v')
                    # same x, top
                    cpt = (dpt[0], 0)
                else:
                    assert 0

                if 0:
                    print()
                    print(tpt, pt, t)
                    print(edges)
                    print(npt, c, cpt)

                if npt is None:
                    # came to edge, emit that point at dist
                    prev[(tpt, dpt)] = ((tpt, pt), dist)
                    yield (tpt, dpt)
                else:
                    nedges = grids[c]['d'].get(lvl-1, {}).get(cpt, {})
                    if nedges:
                        # we can get to the connecting point in dist+1 steps
                        prev[(npt, cpt)] = ((tpt, pt), dist+1)
                        yield (npt, cpt)

    dists = {}
    for pt in pts:
        d = bfs(pt, neighbors, pts - {pt})
        # update actual dist here from prev
        if d:
            dists[pt] = d
    if dists:
        grids[room]['d'][lvl] = dists

    print('DISTS', room, lvl, dists)


def part1(grids):
    # we can expand boards starting at the bottom, then bfs at each level -
    # then the solution is just a bfs over the top T...
    for lvl in range(9):
        for room, v in grids.items():
            expand(room, lvl, grids)
            print(room, lvl, grids[room]['d'].get(lvl))

def part2(data):
    pass

def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)
    if '2' in sys.argv:
        part2(*data)

if __name__ == '__main__':
    main()
