#!/usr/bin/env pypy3

import copy
import itertools
import math
import sys
import time
from collections import defaultdict
from functools import lru_cache
from pprint import pprint

DEBUG = sys.argv.count('-v')

def debug(*args):
    if DEBUG:
        print(*args)

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    g = []
    for line in lines:
        g.append([_ for _ in line])

    return (g,)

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

def getc(g, pt):
    return g[pt[1]][pt[0]]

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

def part1(g):
    g = copy.deepcopy(g)
    if DEBUG > 0:
        gprint(g)

    deduce(g)

    if DEBUG > 0:
        print()
        gprint(g)

    print(cost(g))

def find_start(g):
    options = {
        'F': '>',
        'L': '^',
        'J': '<',
        '7': 'v',
        '-': '>',
        '|': 'v',
    }
    for pt, c in giter(g):
        if c in options:
            return pt, options[c]
    assert 0

def trace(g, pt, dir):
    visited = set([pt])
    while 1:
        pt, c = stepc(g, pt, dir)
        if pt is None:
            # off the grid
            return None, None, None

        if pt in visited: 
            if len(visited) == sum(1 if v in '-|F7JL' else 0 for _, v in giter(g)):
                return None, None, 'done'
            else:
                # made a loop, but not filled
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

    return pt, c, dir

def solve(g, pt, dir, result):
    pt, c, dir = trace(g, pt, dir)
    if dir == 'done':
        result[0] = copy.deepcopy(g)
        return

    if pt is None:
        return

    if c == '.':
        # try options and recurse
        options = {
            '>': [('-', '>'), ('7', 'v'), ('J', '^')],
            '<': [('-', '<'), ('F', 'v'), ('L', '^')],
            '^': [('|', '^'), ('7', '<'), ('F', '>')],
            'v': [('|', 'v'), ('J', '<'), ('L', '>')],
        }

        for nc, ndir in options[dir]:
            g[pt[1]][pt[0]] = nc
            solve(g, pt, ndir, result)
            g[pt[1]][pt[0]] = '.'

def part2(g):
    g = copy.deepcopy(g)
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

def trace_strands(g):
    odir = {'^': 'v', 'v': '^', '<': '>', '>': '<'}

    starts = []
    for pt, c in giter(g):
        if c in 'F7LJ-|':
            look = {
                'F': 'v>',
                '7': 'v<',
                'L': '^>',
                'J': '^<',
                '-': '<>',
                '|': 'v^',
            }
            for dir in look[c]:
                npt, nc = stepc(g, pt, dir)
                if nc == '.':
                    starts.append((pt, c, odir[dir]))
                    break

    strands = []
    visited = set()

    print(starts)
    print()

    for pt, c, dir in starts:
        if pt in visited:
            continue

        strand = []
        strands.append(strand)
        strand.append((pt, c, dir))

        while 1:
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

            pt, c = stepc(g, pt, dir)
            if c == '.':
                break
            
            strand.append((pt, c, dir))
            visited.add(pt)
        
        print(strand)

def part2a(g):
    g = copy.deepcopy(g)
    if DEBUG > 0:
        gprint(g)

    deduce(g)

    if DEBUG > 0:
        print()
        gprint(g)

    strands = trace_strands(g)

def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)
    if '2' in sys.argv:
        part2(*data)
    if '2a' in sys.argv:
        part2a(*data)

if __name__ == '__main__':
    main()
