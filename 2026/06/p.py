#!/usr/bin/env pypy3

import itertools
import math
import sys
import time
from collections import defaultdict
from functools import lru_cache
from pprint import pprint

from graph import bfs

DEBUG = sys.argv.count('-v')

def debug(*args):
    if DEBUG:
        print(*args)

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    lights = defaultdict(set)
    for line in lines:
        id, other = line.split('-')
        lights[id] = set(other.split(','))

    # fill in all connections
    for id, s in list(lights.items()):
        for x in s:
            lights[x].add(id)

    return (lights,)

def part1(lights):
    # bfs to every other end, the node with minimum total distance to every
    # other node is the center one.

    m = 1e10
    for id, s in lights.items():
        ends = set(lights)
        ends.remove(id)
        L = bfs(id, lambda x: lights[x], ends)
        tot = sum(_[1] for _ in L)
        if tot < m:
            m = tot
            node = id

    print(node)

def part2(lights):
    # collect corners/edges and unfold starting at a corner
    corners = set()
    edges = set()
    for id, s in lights.items():
        if len(s) == 2:
            corners.add(id)
        elif len(s) == 3:
            edges.add(id)

    #print(corners)
    #print(edges)

    for c in corners:
        for e in lights[c]: # layout L->R with both orientations...
            row = [c]
            grid = [row]
            placed = set(row)

            def next_in_row(prev=None, above=None):
                if prev and above:
                    s = lights[prev] & lights[above] - placed
                elif prev:
                    s = lights[prev] & edges - placed
                elif above:
                    s = lights[above] & (edges | corners) - placed
                else:
                    assert 0

                if not s:
                    return None
                return s.pop()

            # top row, fill edges L -> R
            n = e
            while n:
                row.append(n)
                placed.add(n)
                n = next_in_row(prev=n)

            # corner at end of top row
            n = (lights[row[-1]] & corners - placed).pop()
            row.append(n)
            placed.add(n)

            # next row
            while len(placed) < len(lights):
                prow = row
                row = []
                grid.append(row)
                prev = None
                for above in prow:
                    n = next_in_row(prev=prev, above=above)
                    prev = n
                    placed.add(n)
                    row.append(n)

            coords = {}
            for j in range(len(grid)):
                for i in range(len(grid[j])):
                    id = grid[j][i]
                    if id in ('1', '2', '3', '7', '2026'):
                        coords[id] = (i, j)

            if DEBUG > 0:
                print()
                for row in grid:
                    print(''.join(f'{_:>5}' for _ in row))

                print(coords)

            # check relative x / y ordering of points, then compute 2026
            # relative to one of the given points.
            if len(grid) < 10:
                # test input
                # 1 at 11,20; 2 at 10,22; 3 at 12,20
                # 7 at 12,22
                if coords['2'][0] < coords['1'][0] < coords['3'][0] \
                    and coords['1'][1] <= coords['3'][1] <= coords['2'][1]:
                    dx = 12 - coords['3'][0]
                    dy = 20 - coords['3'][1]
                    x, y = coords['7']
                    print(f'{x+dx},{y+dy}')
                    return
                
            else:
                if coords['2'][0] < coords['1'][0] < coords['3'][0] \
                    and coords['1'][1] < coords['3'][1] < coords['2'][1]:
                    # 3 is at 56,35 - add delta to 2026
                    dx = 56 - coords['3'][0]
                    dy = 35 - coords['3'][1]
                    x, y = coords['2026']
                    print(f'{x+dx},{y+dy}')
                    return


def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)
    if '2' in sys.argv:
        part2(*data)

if __name__ == '__main__':
    main()
