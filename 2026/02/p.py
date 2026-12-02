#!/usr/bin/env pypy3

import sys
from collections import defaultdict

DEBUG = sys.argv.count('-v')

def debug(*args):
    if DEBUG:
        print(*args)

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    return (lines[0],)

def part1(prog):
    waypoints = 'roygbv'
    idx = dist = 0
    for c in prog:
        idx = (idx + 1) % len(waypoints)
        dist += 1
        while waypoints[idx] != c:
            idx = (idx + 1) % len(waypoints)
            dist += 1
    print(dist)

def part2(prog):
    d = defaultdict(int)
    for c in prog:
        d[c] += 1

    debug(d)

    # We don't need to actually step, we can simply take repeated 6-step
    # jumps between same letter and 5 steps when we transition between
    # letters... So, just math it in the waypoints order.

    waypoints = 'roygbv'

    tot = 1  # initial 6-step from the first r

    for c in waypoints:
        # 5 to the first next letter, then 6 between the rest for that
        # letter.
        tot += 5 + (d[c] - 1) * 6

    print(tot)

def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)
    if '2' in sys.argv:
        part2(*data)

if __name__ == '__main__':
    main()
