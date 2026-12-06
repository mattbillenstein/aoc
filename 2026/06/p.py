#!/usr/bin/env pypy3

import sys
from collections import defaultdict

from graph import bfs

DEBUG = sys.argv.count('-v')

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
    # bfs from every corner to every other node, the node equidistant from each
    # corner will show up at the same distance in each search
    dists = set()
    for id, s in lights.items():
        if len(s) == 2:
            ends = set(lights) - {id}
            L = bfs(id, lambda x: lights[x], ends)
            if not dists:
                dists.update(L)
            else:
                dists.intersection_update(L)

            if len(dists) == 1:
                break
    print(dists.pop()[0])

def part2(lights):
    # collect corners/edges and unfold starting at a corner
    corners = set()
    edges = set()
    for id, s in lights.items():
        if len(s) == 2:
            corners.add(id)
        elif len(s) == 3:
            edges.add(id)

    for c in corners:
        for e in lights[c]: # layout L->R with both orientations...
            grid = [[c, e]]
            placed = set(grid[0])

            def next_in_row(prev=None, above=None):
                if prev and above:
                    s = lights[prev] & lights[above] - placed
                elif prev:
                    s = lights[prev] & (edges | corners) - placed
                elif above:
                    s = lights[above] & (edges | corners) - placed
                else:
                    assert 0

                if not s:
                    return None
                assert len(s) == 1
                return s.pop()

            # top row, fill edges L -> R to next corner
            n = e
            while n not in corners:
                n = next_in_row(prev=n)
                grid[-1].append(n)
                placed.add(n)

            # next rows until all placed, fill using prev in row and node above
            # from not placed
            while len(placed) < len(lights):
                grid.append([])
                prev = None
                for above in grid[-2]:
                    n = next_in_row(prev=prev, above=above)
                    grid[-1].append(n)
                    placed.add(n)
                    prev = n

            # check relative x / y ordering of points for correct orientation,
            # then compute wanted node coordinates relative to one of the given points.
            #
            # real input
            # 1 at 47,30; 2 at 29,59; 3 at 56,35
            wanted, given, gx, gy = '2026', '3', 56, 35
            if len(grid) < 10:
                # test input
                # 1 at 11,20; 2 at 10,22; 3 at 12,20
                # 7 at 12,22
                wanted, given, gx, gy = '7', '3', 12, 20

            # compute existing coordinates for nodes we care about test/input
            coords = {}
            for j in range(len(grid)):
                for i in range(len(grid[j])):
                    id = grid[j][i]
                    if id in ('1', '2', '3', wanted):
                        coords[id] = (i, j)

            # just so happens, order of nodes is the same as test
            if coords['2'][0] <= coords['1'][0] <= coords['3'][0] \
                and coords['1'][1] <= coords['3'][1] <= coords['2'][1]:
                if DEBUG > 0:
                    print()
                    for row in grid:
                        print(''.join(f'{_:>5}' for _ in row))
                    print(coords)

                # compute dx/dy from a given point
                dx = gx - coords[given][0]
                dy = gy - coords[given][1]

                # and add to our wanted point
                x, y = coords[wanted]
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
