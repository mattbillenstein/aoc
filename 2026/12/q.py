#!/usr/bin/env pypy3

import sys
from collections import defaultdict
from functools import cache

from graph import dijkstra
from simple_grid import *

from p import parse_input

def part1(grids):
    # all grids are the same size and square, record points of interest -
    # simplification in that at every level, we trace only through the center
    # of each grid so we can ignore other entrances and exits
    size = len(grids['T']['m'])
    mx = size - 1
    mid = size // 2
    sides = {'L': (0, mid), 'R': (mx, mid), 'T': (mid, 0), 'B': (mid, mx)}

    @cache
    def dijkstra_(t, lvl):
        if lvl == 0:
            # mundane expansion, just dijkstra the simple grid with each neighbor
            # being distance 1 away
            g = grids[t]['m']
            graph = {
                pt: [(npt, 1) for npt, nc in neighbors4(g, pt) if nc == '.']
                    for pt, c in giter(g) if c == '.'
            }
            dists = {}
            for side, pt in sides.items():
                dist, _ = dijkstra(graph, sides[side])
                dists[side] = {_: dist[sides[_]] for _ in sides if _ != side and dist[sides[_]] < sys.maxsize}
            return dists

        # recursive expansion - from a given (pt, side) get distance to other
        # sides and the one possible neighboring grid 1 step away

        g = grids[t]['r']
        graph = defaultdict(list)
        for pt, c in giter(g):
            for s in sides:
                # other sides in this grid
                for ns, dist in dijkstra_(c, lvl-1)[s].items():
                    graph[pt, s].append(((pt, ns), dist))

                # one step away to adjacent grid
                step, ns = {'L': '<R', 'R': '>L', 'T': '^B', 'B': 'vT'}[s]
                npt, _ = stepc(g, pt, step)
                if npt:
                    graph[pt, s].append(((npt, ns), 1))

        dists = {}
        for side in sides:
            dist, _ = dijkstra(graph, (sides[side], side))
            dists[side] = {
                _: dist[sides[_], _]
                for _ in sides if _ != side and dist.get((sides[_], _), sys.maxsize) < sys.maxsize
            }
        return dists

    # 8 recursive expansions + 1 mundane expansion
    print(dijkstra_('T', 9)['L']['R'])

def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)

if __name__ == '__main__':
    main()
