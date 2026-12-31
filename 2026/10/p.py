#!/usr/bin/env pypy3

import copy
import sys

from graph import bfs, dfs
from simple_grid import *

DEBUG = sys.argv.count('-v')

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    grids = [[]]
    for line in lines:
        if line:
            grids[-1].append([_ for _ in line])
        else:
            grids.append([])
    return (grids,)

def min_shelter_dist(grid):
    robots = []
    shelters = set()
    for pt, c in giter(grid):
        if c == '@':
            robots.append(pt)
        elif c == 'S':
            shelters.add(pt)

    g = grid
    ends = set(shelters)

    n = lambda pt: [p for p, c in neighbors4(g, pt) if c in '.S']

    tot = 0
    for r in robots:
        dists = bfs(r, n, ends)
        assert len(dists) == 1
        tot += dists[0][1]
    return tot

def part1(grids):
    grids = copy.deepcopy(grids)
    p = 1
    for g in grids:
        p *= min_shelter_dist(g)
    print(p)

class State:
    def __init__(self, path, robots, grid, shelters, dists):
        self.path = path
        self.robots = tuple(sorted(robots))
        self.g = grid
        self.shelters = shelters
        self.dists = dists

        self.done = all(_ in self.shelters for _ in self.robots)
        self.key = self.robots
        self.cost = len(self.path) + max(self.dists[_] for _ in self.robots)

    def next(self):
        # try to move every robot every direction
        for d in 'v<>^':
            robots = []
            for r in self.robots:
                pt, c = stepc(self.g, r, d)
                if c == '.':
                    r = pt
                robots.append(r)

            # if nothing moved, no reason to proceed
            if robots != self.robots:
                yield State(self.path + d, robots, self.g, self.shelters, self.dists)

    def __lt__(self, other):
        return self.cost < other.cost

    def __repr__(self):
        return f'State({repr(self.path)}, {self.cost}, {self.robots}, {self.done})'

def sim(path, robots, shelters, g):
    g = gcopy(g)
    for r in robots:
        setc(g, r, '@')
    for s in shelters:
        setc(g, s, 'S')

    print()
    gprint(g)

    for d in path:
        nrobots = []
        for r in robots:
            pt, c = stepc(g, r, d)
            if c in '.S':
                r = pt
            nrobots.append(r)

        for s in shelters:
            setc(g, s, 'S')
        for r in robots:
            setc(g, r, '.')
        for r in nrobots:
            setc(g, r, '@')
        robots = nrobots
        
        print()
        print(d)
        gprint(g)

def part2(grids):
    grids = copy.deepcopy(grids)
    p = 1
    for g in grids:
        robots = []
        shelters = set()
        for pt, c in giter(g):
            if c == '@':
                robots.append(pt)
                setc(g, pt, '.')
            elif c == 'S':
                shelters.add(pt)
                setc(g, pt, '.')

        n = lambda pt: [p for p, c in neighbors4(g, pt) if c == '.']

        dists = {}
        for pt, c in giter(g):
            if c == '.':
                dists[pt] = bfs(pt, n, shelters)[0][1]

        state = State('', robots, g, shelters, dists)
        best = dfs(state)

        if DEBUG > 0:
            print(best)
        if DEBUG > 1:
            sim(best.path, robots, shelters, g)

        p *= len(best.path)

    print(p)

def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)
    if '2' in sys.argv:
        part2(*data)

if __name__ == '__main__':
    main()


