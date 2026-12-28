#!/usr/bin/env pypy3

import sys
import time
from functools import cache

from graph import bfs, bfs_path, dijkstra, PriorityQueue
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


def part1(grids):
    # all grids are the same size and square, record points of interest -
    # simplification in that at every level, we trace only through the center
    # of each grid so we can ignore other entrances and exits
    size = len(grids['T']['m'])
    mx = size - 1
    mid = size // 2
    sides = {'L': (0, mid), 'R': (mx, mid), 'T': (mid, 0), 'B': (mid, mx)}

    @cache
    def dijkstra0(t, side):
        # mundane expansion, just dijkstra the simple grid with each neighbor
        # being distance 1 away
        g = grids[t]['m']

        start = sides[side]
        
        pq = PriorityQueue()
        dist = {}
        prev = {}
        for pt, c in giter(g):
            if c == '.':
                dist[pt] = d = 0 if pt == start else sys.maxsize
                prev[pt] = None
                pq.add_task(pt, d)

        while pq:
            pt = pq.pop_task()
            for npt, c in neighbors4(g, pt):
                if c == '#':
                    continue
                if npt in pq:
                    alt = dist[pt] + 1
                    if alt < dist[npt]:
                        pq.add_task(npt, alt)
                        dist[npt] = alt
                        prev[npt] = pt

        return {_: dist[sides[_]] for _ in sides if _ != side and dist[sides[_]] < sys.maxsize}


    @cache
    def dijkstra(t, side, lvl):
        if lvl == 0:
            return dijkstra0(t, side)

        # recursive expansion - from a given (pt, side) get distance to other
        # sides and the one possible neighboring grid 1 step away

        g = grids[t]['r']

        start = (sides[side], side)

        pq = PriorityQueue()
        dist = {}
        prev = {}
        for pt, c in giter(g):
            for s in 'LRTB':
                dist[(pt, s)] = d = 0 if (pt, s) == start else sys.maxsize
                prev[(pt, s)] = None
                pq.add_task((pt, s), d)

        while pq:
            pt, s = pq.pop_task()
            t = getc(g, pt)

            # Other sides of this grid
            dists = dijkstra(t, s, lvl-1)
            for ns, d in dists.items():
                if (pt, ns) in pq:
                    alt = dist[(pt, s)] + d
                    if alt < dist[(pt, ns)]:
                        pq.add_task((pt, ns), alt)
                        dist[(pt, ns)] = alt
                        prev[(pt, ns)] = (pt, s)

            # Neighbor grid from this side in one step
            step, ns = {'L': '<R', 'R': '>L', 'T': '^B', 'B': 'vT'}[s]
            npt, _ = stepc(g, pt, step)
            if npt:
                if (npt, ns) in pq:
                    alt = dist[(pt, s)] + 1
                    if alt < dist[(npt, ns)]:
                        pq.add_task((npt, ns), alt)
                        dist[(npt, ns)] = alt
                        prev[(npt, ns)] = (pt, s)
                

        return {_: dist[(sides[_], _)] for _ in sides if _ != side and dist[(sides[_], _)] < sys.maxsize}

    dists = dijkstra('T', 'L', 9)
    print(dists['R'])

def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)

if __name__ == '__main__':
    main()
