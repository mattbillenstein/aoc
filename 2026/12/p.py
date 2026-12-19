#!/usr/bin/env pypy3

import sys
import time
from functools import cache

from graph import bfs, bfs_path
from simple_grid import *

DEBUG = sys.argv.count('-v')

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    grids = {}
    grid = []
    for line in lines:
        if line.startswith('Room'):
            room = line[6]
            if room not in grids:
                grids[room] = rooms = {'r': None, 'm': None}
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

def pt_side(a, b):
    # return inbound side for traveling from a to b
    d = (b[0]-a[0], b[1]-a[1])
    return {(-1, 0): 'L', (1, 0): 'R', (0, -1): 'T', (0, 1): 'B'}[d]

def add_sides(path, size):
    # augment path with sides
    if path[0][0] == 0:
        sdir = 'L'
    elif path[0][0] == size-1:
        sdir = 'R'
    elif path[0][1] == 0:
        sdir = 'T'
    elif path[0][1] == size-1:
        sdir = 'B'
    else:
        assert 0, (path, size)

    if path[-1][0] == 0:
        edir = 'L'
    elif path[-1][0] == size-1:
        edir = 'R'
    elif path[-1][1] == 0:
        edir = 'T'
    elif path[-1][1] == size-1:
        edir = 'B'

    dirs = [sdir + pt_side(path[0], path[1])] \
        + [pt_side(path[i], path[i-1]) + pt_side(path[i], path[i+1]) for i in range(1, len(path)-1)] \
        + [pt_side(path[-1], path[-2]) + edir]

    return list(zip(path, dirs))
        
def part1(grids):
    # Hmm, it's like a fractal...
    #
    # Starting with T and 8 recursions and 1 mundane, so 10 total expansions.
    # For the test this is 5^10 = 9,765,625 on a side
    # For input this is 19^10 = 6,131,066,257,801 or 6.13 trillion...
    #
    # Roughly I think we can expand and tile, then figure out which tiles bfs
    # traces out and where we enter/exit. Then we can continue to recurse on each tile and
    # do it again to get a better and better distance.
    #
    # cache() and sum to get the final answer
    #
    # It seems we only enter/exit from the grid midpoints, so ignore other
    # points.

    @cache
    def expand(room, times, tile=False):
        # expand and optionally tile room
        if times == 0:
            return gfreeze(grids[room]['m' if tile else 'r'])

        last = expand(room, times-1)

        size = len(grids['T']['r'])

        g = [['.'] * (len(last) * size) for _ in range(len(last) * size)]
        for tpt, t in giter(last):
            for pt, c in giter(grids[t]['m' if tile else 'r']):
                g[tpt[1] * size + pt[1]][tpt[0] * size + pt[0]] = c

        return gfreeze(g)

    @cache
    def trace(t, sides):
        # trace expanded t from sides[0] to sides[1]
        g = expand(t, 1, True)
        assert all(_ in 'LRTB' for _ in sides), sides
        size = len(g)
        mid = size // 2
        mx = size - 1

        pts = {'L': (0, mid), 'R': (mx, mid), 'T': (mid, 0), 'B': (mid, mx)}

        start = pts[sides[0]]
        end = pts[sides[1]]

        assert g[start[1]][start[0]] == g[end[1]][end[0]] == '.'

        prev = {}
        def neighbors(pt):
            for npt, c in neighbors4(g, pt):
                if c == '.':
                    if npt not in prev:
                        prev[npt] = pt
                    yield npt

        bfs(start, neighbors, end)
        return bfs_path(start, end, prev)

    @cache
    def calc_distance(t, sides, lvl):
        subpath = trace(t, sides)
        if lvl == 0:
            # distance is one less than number of pts in path
            return len(subpath) - 1

        g = expand(t, 0)
        size = len(grids[t]['r'])
        path = list({(x // size, y // size): None for x, y in subpath})
        path_sides = add_sides(path, size)

        if DEBUG > 0:
            g = expand(t, 0)
            gprint(g)
            print()
            print(path)
            print(path_sides)
            print()

            if DEBUG > 1:
                x = gcopy(expand(t, 1, tile=True))
                for pt in subpath:
                    setc(x, pt, 'X')
                gprint(x)
                print()

                if DEBUG > 2:
                    gdraw(x, 2000 // len(x))
                    time.sleep(10)

        dist = 0
        for pt, sides in path_sides:
            nt = getc(g, pt)
            # Add 1 for stitching tiles together...
            dist += calc_distance(nt, sides, lvl-1) + 1

        # Subtract 1 to remove last stitch to nothing...
        return dist - 1

    if 0:
        display_height = 2100
        # draw grid/path for ever expanding grids
        for i in range(10):
            g = gcopy(expand('T', i, True))

            prev = {}
            def neighbors(pt):
                for npt, c in neighbors4(g, pt):
                    if c == '.':
                        if npt not in prev:
                            prev[npt] = pt
                        yield npt

            start = (0, len(g)//2)
            end = (len(g[0])-1, len(g)//2)

            bfs(start, neighbors, end)
            path = bfs_path(start, end, prev)

            for pt in path:
                setc(g, pt, 'X')

            gdraw(g, (display_height // len(g)) or 1)  #, filename=f'img{i}.png')
            time.sleep(3)

            if len(g) > display_height:
                return

    dist = calc_distance('T', 'LR', 8)
    print(dist)

def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)

if __name__ == '__main__':
    main()
