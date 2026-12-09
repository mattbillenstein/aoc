#!/usr/bin/env pypy3

import itertools
import math
import sys
import time
from collections import defaultdict
from functools import lru_cache
from pprint import pprint

from grid import Grid

DEBUG = sys.argv.count('-v')

def debug(*args):
    if DEBUG:
        print(*args)

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    return (lines,)

costs = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

def part1(data):
    g = Grid(data, '.#|-F7LJ')
    g.print()

    changed = 1
    while changed > 0:
        changed = 0

        def setc(pt, c):
            nonlocal changed
            g.setc(pt, c)
            changed += 1

        for pt, c in g.iterc():
            n = {_: g.stepc(pt, _)[1] for _ in '<>^v'}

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

    print()
    g.print()

    tot = 0
    for pt, c in g.iterc():
        tot += costs.get(c, 0) * (1 + pt[0]*1000 + pt[1])
    print(tot)

def part2(data):
    pass

def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)
    if '2' in sys.argv:
        part2(*data)

if __name__ == '__main__':
    main()
