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
    # expand room and return adjacency list via bfs
    size = len(grids['T']['m'])
    m = size * size - 1
    g = [['.'] * (size * size) for _ in range(size*size)]
    for pt, t in giter(grids[room]['r']):
        tile = grids[t]['r' if lvl > 0 else 'm']
        for tpt, c in giter(tile):
            g[pt[1] * size + tpt[1]][pt[0] * size + tpt[0]] = c

    pts = set()
    if lvl == 0:
        # any . on the perimeter
        for pt, c in giter(g):
            if c == '.' and (pt[0] in (0, m) or pt[1] in (0, m)):
                pts.add(pt)

        def neighbors(pt):
            return [npt for npt, c in neighbors4(g, pt) if c == '.']
    else:
        pass

    grids[room]['d'][lvl] = dists = {}

    for pt in pts:
        d = bfs(pt, neighbors, pts - {pt})
        if d:
            dists[pt] = d


def part1(grids):
    # we can expand boards starting at the bottom, then bfs at each level -
    # then the solution is just a bfs over the top T...
    for room, v in grids.items():
        #print(room, v)
        for lvl in range(9):
            expand(room, lvl, grids)
            print(room, lvl, grids[room]['d'][lvl])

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
