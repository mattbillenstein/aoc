#!/usr/bin/env pypy3

import sys
from collections import defaultdict

from functools import cache
from simple_grid import *
from graph import a_star

DEBUG = sys.argv.count('-v')

def debug(*args):
    if DEBUG:
        print(*args)

def parse_input():
    return ([_.strip('\r\n') for _ in sys.stdin],)

def part1(g, min_steps=1, max_steps=3):
    mx, my = gsize(g)
    start, end = gbox(g)

    @cache
    def neighbors(ptdir):
        # emit every point where we might make a turn wrt min/max steps and
        # current point/dir
        pt, dir = ptdir
        L = []
        x, y = pt
        if dir in '<>':
            cost1 = cost2 = 0
            for dy in range(1, max_steps+1):
                ny = y+dy
                if 0 <= ny < my:
                    cost1 += int(g[ny][x])
                    if dy >= min_steps:
                        L.append((((x, ny), 'v'), cost1))
                ny = y-dy
                if 0 <= ny < my:
                    cost2 += int(g[ny][x])
                    if dy >= min_steps:
                        L.append((((x, ny), '^'), cost2))
        elif dir in 'v^':
            cost1 = cost2 = 0
            for dx in range(1, max_steps+1):
                nx = x+dx
                if 0 <= nx < mx:
                    cost1 += int(g[y][nx])
                    if dx >= min_steps:
                        L.append((((nx, y), '>'), cost1))
                nx = x-dx
                if 0 <= nx < mx:
                    cost2 += int(g[y][nx])
                    if dx >= min_steps:
                        L.append((((nx, y), '<'), cost2))

        # prefer bigger jumps closer to the goal, just sort by npt
        L.sort(reverse=True)
        return L

    def heuristic(a, b):
        # Manhattan distance
        # unwrap from ptdir and [ptdir...]
        a, b = a[0], b[0][0]
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    # direction is important since we need to turn at each point, so need to
    # search from/to each dir
    cost = sys.maxsize
    path = None

    ends = [(end, '>'), (end, 'v')]
    for sdir in '>v':
        c, p = a_star((start, sdir), ends, neighbors, heuristic)
        if c < cost:
            cost = c
            path = p

    print(cost)
    debug(path)

def part2(grid):
    part1(grid, 4, 10)

def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)
    if '2' in sys.argv:
        part2(*data)

if __name__ == '__main__':
    main()
