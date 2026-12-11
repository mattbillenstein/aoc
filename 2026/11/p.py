#!/usr/bin/env pypy3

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
    return (lines,)

def part1(lines):
    lines = list(lines)
    for i, line in enumerate(lines):
        if ' if ' in line:
            lines[i] += ' else acc'
    prog = '\n'.join(lines)

    d = {'acc': 2026}
    exec(prog, locals=d)
    print(d['acc'])

def test(lines, acc):
    lines = list(lines)
    for i, line in enumerate(lines):
        if ' if ' in line:
            lines[i] += ' else acc'
    d = {'acc': acc}
    debug(d)
    for line in lines:
        exec(line, locals=d)
        debug(d, line)
    return d['acc']

def part2(lines):
    print(test(lines, 134551950632194))
    duh

    lines = [[int(b) if b[-1].isdigit() else b for b in a.split()][2:] for a in lines]

    ranges = [[2026, 2026]]
    print(ranges)

    for line in reversed(lines):
        if len(line) > 3:
            for r in ranges:
                if line[1] == '+':
                    p0 = r[0] + line[2]
                    p1 = r[1] + line[2]
                    if line[5] == '<':
                        if p0 < line[6]:
                            r[0] = p0
                        if p1 < line[6]:
                            r[1] = p1
                    else:
                        assert line[5] == '>'
                        if p0 > line[6]:
                            r[0] = p0
                        if p1 > line[6]:
                            r[1] = p1
                else:
                    assert line[1] == '-'
                    c0, c1 = r
                    p0 = line[0] - r[0]
                    assert line[0] - p0 == c0
                    p1 = line[0] - r[1]
                    assert line[0] - p1 == c1

                    if line[5] == '<':
                        if p0 < line[6]:
                            r[0] = p0
                        if p1 < line[6]:
                            r[1] = p1
                    else:
                        assert line[5] == '>'
                        if p0 > line[6]:
                            r[0] = p0
                        if p1 > line[6]:
                            r[1] = p1
        else:
            for r in ranges:
                if line[1] == '+':
                    r[0] -= line[2]
                    r[1] -= line[2]
                else:
                    assert line[1] == '-', line[1]
                    r[0] = line[0] - r[0]
                    r[1] = line[0] - r[1]

        debug(ranges, line)


def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)
    if '2' in sys.argv:
        part2(*data)

if __name__ == '__main__':
    main()
