#!/usr/bin/env pypy3

import sys
import time
from pprint import pprint

from simple_grid import *

DEBUG = sys.argv.count('-v')

def debug(*args):
    if DEBUG:
        print(*args)

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    return (gcopy(lines),)

def bfs(frontier, grid, end=None):
    # Record key/door position and distance reachable from given point...
    found = []

    if not isinstance(frontier, (list, set)):
        frontier = [(frontier, frozenset())]

    distance = 0
    visited = set()
    while 1:
        next_frontier = set()
        for x, doors in frontier:
            c = getc(grid, x)
            if 'a' <= c <= 'z':
                found.append((c, distance, doors))
            elif 'A' <= c <= 'Z':
                doors = doors.union(c.lower())

            visited.add(x)
            for y, c in neighbors4(grid, x):
                if c == '#':
                    continue
                if y not in visited:
                    next_frontier.add((y, doors))

        frontier = next_frontier

        if not frontier:
            return found

        distance += 1

class State:
    def __init__(self, pos, dist, keys, all_keys, edges):
        self.pos = pos
        self.dist = dist
        self.keys = keys
        self.all_keys = all_keys
        self.edges = edges

    def copy(self):
         return State(self.pos, self.dist, set(self.keys), self.all_keys, self.edges)

    def __repr__(self):
        keys = ''.join(self.keys)
        return f'State({self.pos}, {self.dist}, {keys})'

best_at = {}
_last = 0.0

def dfs(state, best):
    global _last, best_at

    if state.dist > best[0]:
        return

    if len(state.keys) > 1:
        at = (tuple(sorted(state.keys)), state.pos)
        bdist = best_at.get(at, sys.maxsize)
        if state.dist > bdist:
            return
        elif state.dist < bdist:
            best_at[at] = state.dist

    if state.keys == state.all_keys:
        if state.dist < best[0]:
            best[0] = state.dist

#    if time.time() - _last > 10:
#        _last = time.time()
#        debug(best[0], state)

    # only search N closest points...
    cnt = 5
    for v, d, doors in state.edges[state.pos]:
        if v not in state.keys and state.keys.issuperset(doors) and cnt > 0:
            cnt -= 1
            s = state.copy()
            s.pos = v
            s.dist += d
            s.keys.add(v)
            dfs(s, best)

def part1(grid):
    g = gcopy(grid)

    if DEBUG:
        gprint(g)

    edges = {}
    all_keys = set()

    starts = []
    for pt, c in giter(g):
        if c == '@':
            starts.append(pt)
            setc(g, pt, '.')
            edges[c] = bfs(pt, g)
            all_keys = set([_[0] for _ in edges[c]])

    for pt, c in giter(g):
        if 'a' <= c <= 'z':
            setc(g, pt, '.')
            edges[c] = bfs(pt, g)
            setc(g, pt, c)

    if DEBUG:
        pprint(edges)

    state = State('@', 0, set(), all_keys, edges)

    best = [sys.maxsize]
    dfs(state, best)

    print(best[0])

def part2(grid):
    g = gcopy(grid)

    # Min steps with 4 robots - one in each quadrant
    global best_at

    if DEBUG:
        gprint(g)

    # draw in the cross and 4 start points if there's only one start point...
    ats = [_ for _, c in giter(g) if c == '@']
    if len(ats) == 1:
        pt = ats[0]
        setc(g, pt, '#')

        setc(g, (pt[0], pt[1]-1), '#')
        setc(g, (pt[0], pt[1]+1), '#')
        setc(g, (pt[0]-1, pt[1]), '#')
        setc(g, (pt[0]+1, pt[1]), '#')

        setc(g, (pt[0]-1, pt[1]-1), '@')
        setc(g, (pt[0]+1, pt[1]-1), '@')
        setc(g, (pt[0]-1, pt[1]+1), '@')
        setc(g, (pt[0]+1, pt[1]+1), '@')

    if DEBUG:
        print()
        gprint(g)

    points = {}

    starts = []
    for pt, c in giter(g):
        if c == '@':
            starts.append(pt)
            setc(g, pt, '.')
        elif 'a' <= c <= 'z':
            points[c] = pt

    tot = 0
    for spt in starts:
        best_at = {}
        edges = {}
        found = bfs(spt, g)
        all_keys = set([_[0] for _ in found])
        edges['@'] = [(_[0], _[1], _[2].intersection(all_keys)) for _ in found]

        for c, dist, doors in edges['@']:
            pt = points[c]
            setc(g, pt, '.')
            found = bfs(pt, g)
            setc(g, pt, c)

            # just ignore doors not in this quadrant, assume they'll be
            # unlocked by another robot before we get to them... This doesn't
            # work on the 72-step example (test-p2.txt) - it calculates 70...
            edges[c] = [(_[0], _[1], _[2].intersection(all_keys)) for _ in found]

        if DEBUG:
            pprint(edges)

        state = State('@', 0, set(), all_keys, edges)
        best = [sys.maxsize]
        dfs(state, best)

        tot += best[0]

    print(tot)

def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)
    if '2' in sys.argv:
        part2(*data)

if __name__ == '__main__':
    main()
