#!/usr/bin/env pypy3

import copy
import itertools
import math
import sys
import time
from collections import defaultdict
from functools import lru_cache
from pprint import pprint

from graph import dfs
from grid import Grid

DEBUG = sys.argv.count('-v')

def debug(*args):
    if DEBUG:
        print(*args)

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    return (lines,)

def gprint(g):
    for row in g:
        print(''.join(row))

def giter(g):
    for y, r in enumerate(g):
        for x, c in enumerate(r):
            yield ((x, y), c)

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

    if 0 <= x < len(g) and 0 <= y < len(g[0]):
        return ((x, y), g[y][x])
    return None, None

def deduce(g):
    changed = 1
    while changed > 0:
        changed = 0

        def setc(pt, c):
            nonlocal changed
            x, y = pt
            g[y][x] = c
            changed += 1

        for pt, c in giter(g):
            n = {_: stepc(g, pt, _)[1] for _ in '<>^v'}

            #print(pt, c, n, changed)

            # corners
            if c == '.':
                if n['<'] in (None, '#', '7', 'J', '|'):
                    if n['^'] in (None, '#', 'J', 'L', '-'):
                        # cannot connect left or up = F
                        setc(pt, 'F')
                    elif n['v'] in (None, '#', 'F', '7', '-'):
                        # cannot connect left or down = L
                        setc(pt, 'L')
                    elif n['>'] in (None, '#', '|', 'F', 'L',):
                        # cannot connect left or right = |
                        setc(pt, '|')

                if n['>'] in (None, '#', 'L', 'F', '|'):
                    if n['^'] in (None, '#', 'J', 'L', '-'):
                        # cannot connect right or up = 7
                        setc(pt, '7')
                    elif n['v'] in (None, '#', 'F', '7', '-'):
                        # cannot connect right or down = J
                        setc(pt, 'J')

                if n['^'] in (None, '#', 'L', 'J', '-'):
                    if n['v'] in (None, '#', 'F', '7', '-'):
                        # cannot connect up or down = -
                        setc(pt, '-')

                if n['<'] in ('F', 'L', '-'):
                    if n['>'] in ('7', 'J', '-'):
                        # connects both left and right = -
                        setc(pt, '-')

                if n['^'] in ('F', '7', '|'):
                    if n['v'] in ('L', 'J', '|'):
                        # connects both up and down = |
                        setc(pt, '|')
                    elif n['<'] in ('F', '-', 'L',):
                        # connects up and left = J
                        setc(pt, 'J')
                    elif n['>'] in ('7', '-', 'J'):
                        # connects up and right = L
                        setc(pt, 'L')

                if n['v'] in ('L', 'J', '|'):
                    if n['<'] in ('L', '-', 'F'):
                        # connects down and left = 7
                        setc(pt, '7')
                    elif n['>'] in ('7', '-', 'J'):
                        # connects down and right = F
                        setc(pt, 'F')

def cost(g):
    costs = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
    }

    tot = 0
    for pt, c in giter(g):
        tot += costs.get(c, 0) * (1 + pt[0]*1000 + pt[1])
    return tot

def part1(data):
    g = Grid(data, '.#|-F7LJ')

    if DEBUG > 0:
        g.print()

    deduce(g)

    if DEBUG > 0:
        print()
        g.print()

    print(cost(g))

def find_start(g):
    for pt, c in giter(g):
        if c in 'FLJ7|-':
            if c == 'F':
                dir = '>'
            elif c == 'L':
                dir = '^'
            elif c == 'J':
                dir = '<'
            elif c in '7':
                dir = 'v'
            elif c in '-':
                dir = '>'
            elif c in '|':
                dir = 'v'
            else:
                assert 0
            return pt, dir

def trace(g, pt, dir):
    visited = set([pt])
    while 1:
        pt, c = stepc(g, pt, dir)
        if DEBUG > 1:
            print('trace', pt, c)
        if pt is None:
            # off the grid
            return None, None, None

        if pt in visited: 
            if len(visited) == sum(1 if v in '-|F7JL' else 0 for _, v in giter(g)):
                return None, None, 'done'
            else:
                # made a loop, but not filled
                if DEBUG > 0:
                    print('bad loop')
                    gprint(g)
                return None, None, None

        if c == '#' \
            or (dir == '>' and c in 'FL|') \
            or (dir == '<' and c in '7J|') \
            or (dir == 'v' and c in '7F-') \
            or (dir == '^' and c in 'JL-'):
            # dead end
            return None, None, None

        visited.add(pt)

        if c == '.':
            break

        elif c == 'F':
            assert dir in '^<', dir
            dir = '>' if dir == '^' else 'v'
        elif c == 'J':
            assert dir in '>v', dir
            dir = '^' if dir == '>' else '<'
        elif c == '7':
            assert dir in '>^', dir
            dir = 'v' if dir == '>' else '<'
        elif c == 'L':
            assert dir in '<v', dir
            dir = '^' if dir == '<' else '>'

    return pt, c, dir

_last = 0.0
def solve(g, pt, dir, result):
    global _last

    if DEBUG > 1:
        print()
        print(pt, dir)
        gprint(g)

    if 1 and time.time() - _last > 10:
        print()
        print(pt, dir)
        gprint(g)
        _last = time.time()

    pt, c, dir = trace(g, pt, dir)
    if dir == 'done':
        result[0] = copy.deepcopy(g)
        return

    if pt is None:
        return

    if DEBUG > 1:
        print('solve', pt, c, dir)

    if c == '.':
        # try options and recurse
        options = {
            '>': [('-', '>'), ('7', 'v'), ('J', '^')],
            '<': [('-', '<'), ('F', 'v'), ('L', '^')],
            '^': [('|', '^'), ('7', '<'), ('F', '>')],
            'v': [('|', 'v'), ('J', '<'), ('L', '>')],
        }

        if DEBUG > 1:
            print()
            print('----', pt, dir)
            gprint(g)

        for nc, ndir in options[dir]:
            g[pt[1]][pt[0]] = nc
            if DEBUG > 1:
                print('place', pt, nc)
            solve(g, pt, ndir, result)
            g[pt[1]][pt[0]] = '.'

        if DEBUG > 1:
            print()
            gprint(g)
            print('----')

def part2(data):
    g = []
    for line in data:
        g.append([_ for _ in line])

    if DEBUG > 0:
        gprint(g)

    deduce(g)

    if DEBUG > 0:
        print()
        gprint(g)

    start, dir = find_start(g)

    result = [None]
    solve(g, start, dir, result)

    g = result[0]

    if DEBUG > 0:
        print()
        gprint(g)

    print(cost(g))

if 0:
    class State:
        def __init__(self, g, pt=None, dir=None):
            self.g = g
            self.pt = pt
            self.dir = dir

        def loops(self):
            g = self.g
            if any(c == '.' for _, c in g.iterc()):
                return False

            pts = {(pt, c) for pt, c in g.iterc() if c != '#'}

            start, c = pts.pop()
            if c in ('F', '|'):
                dir = '^'
            elif c == 'L':
                dir = '<'
            elif c == 'J':
                dir = 'v'
            elif c in ('7', '-'):
                dir = '>'
            else:
                assert 0

            pt = start
            while 1:
                print(pt, c, dir)
                if c == 'F':
                    assert dir in '^<', dir
                    dir = '>' if dir == '^' else 'v'
                elif c == 'J':
                    assert dir in '>v', dir
                    dir = '^' if dir == '>' else '<'
                elif c == '7':
                    assert dir in '>^', dir
                    dir = 'v' if dir == '>' else '<'
                elif c == 'L':
                    assert dir in '<v', dir
                    dir = '^' if dir == '<' else '>'

                pt, c = g.stepc(pt, dir)
                if pt == start:
                    print('break', pts)
                    break
                pts.remove((pt, c))

            print()
            g.print()
            return not pts

        @property
        def done(self):
            return self.loops()

        @property
        def key(self):
            return self.g.hash()

        @property
        def cost(self):
            return sum(1 if c == '.' else 0 for _, c in g.iterc())

        def next(self):
            # pick a cell, assign valid value if possible, deduce, and yield
            for pt, c in self.g.iterc():
                if c == '.':
                    n = {_: self.g.stepc(pt, _)[1] for _ in '<>^v'}
                    c_up     = n['^'] in ('F', '7', '|')
                    c_down   = n['v'] in ('L', 'J', '|')
                    c_left   = n['<'] in ('F', 'L', '-')
                    c_right  = n['>'] in ('J', '7', '-')
                    nc_up    = n['^'] in (None, '#', 'L', 'J', '-')
                    nc_down  = n['v'] in (None, '#', 'F', '7', '-')
                    nc_left  = n['<'] in (None, '#', 'J', '7', '|')
                    nc_right = n['>'] in (None, '#', 'F', 'L', '|')

                    did_set = False
                    if not nc_up and not nc_down and not c_left and not c_right:
                        did_set = True
                        g = self.g.copy()
                        g.setc(pt, '|')
                        deduce(g)
                        yield State(g)

                    if not nc_left and not nc_right and not c_up and not c_down:
                        did_set = True
                        g = self.g.copy()
                        g.setc(pt, '-')
                        deduce(g)
                        yield State(g)

                    if not nc_right and not nc_down and not c_up and not c_left:
                        did_set = True
                        g = self.g.copy()
                        g.setc(pt, 'F')
                        deduce(g)
                        yield State(g)

                    if not nc_left and not nc_down and not c_up and not c_right:
                        did_set = True
                        g = self.g.copy()
                        g.setc(pt, '7')
                        deduce(g)
                        yield State(g)

                    if not nc_right and not nc_up and not c_down and not c_left:
                        did_set = True
                        g = self.g.copy()
                        g.setc(pt, 'L')
                        deduce(g)
                        yield State(g)

                    if not nc_left and not nc_up and not c_down and not c_right:
                        did_set = True
                        g = self.g.copy()
                        g.setc(pt, 'J')
                        deduce(g)
                        yield State(g)

                    if did_set:
                        break

    best = dfs(State(g.copy()))

    if DEBUG > 0:
        print()
        best.g.print()

    print(cost(best.g))

def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)
    if '2' in sys.argv:
        part2(*data)

if __name__ == '__main__':
    main()
