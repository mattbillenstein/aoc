#!/usr/bin/env pypy3

import copy
import sys

from graph import bfs, dfs

DEBUG = sys.argv.count('-v')

# faster, simpler grid interface using just lists and chars
def gprint(g):
    for row in g:
        print(''.join(row))

def giter(g):
    for y, r in enumerate(g):
        for x, c in enumerate(r):
            yield ((x, y), c)

def gcopy(g):
    return copy.deepcopy(g)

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

    if 0 <= x < len(g[0]) and 0 <= y < len(g):
        return ((x, y), g[y][x])
    return None, None

def getc(g, pt):
    return g[pt[1]][pt[0]]

def setc(g, pt, c):
    g[pt[1]][pt[0]] = c

def neighbors4(g, pt):
    x, y = pt
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        xp, yp = x + dx, y + dy
        if 0 <= xp < len(g[0]) and 0 <= yp < len(g):
            yield (xp, yp), g[yp][xp]

def swapc(g, pt1, pt2):
    tmp = getc(g, pt1)
    setc(g, pt1, getc(g, pt2))
    setc(g, pt2, tmp)

def debug(*args):
    if DEBUG:
        print(*args)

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
        for d in 'v<>^':
            # try to move every robot
            robots = []
            for r in self.robots:
                pt, c = stepc(self.g, r, d)
                if c == '.':
                    r = pt
                robots.append(r)

            if robots != self.robots:
                yield State(self.path + d, robots, self.g, self.shelters, self.dists)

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


