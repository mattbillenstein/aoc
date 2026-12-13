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
    #print(test(lines, 134551950632194))
    #print(test(lines, 461))
    #duh

    lines = [[int(b) if b[-1].isdigit() else b for b in a.split()][2:] for a in lines]

    ranges = [(2026, 2026)]
    for line in reversed(lines):
        newranges = []
        if len(line) > 3:
            # the < and > operators introduce a discontinuity which may
            # split or otherwise changes ranges, we need to figure out which
            # new ranges solve for existing ranges...
            assert line[1] in '+-'
            assert line[3] == 'if'
            assert line[4] == 'acc'
            assert line[5] in '<>'

            pivot = line[6]
            for r in ranges:
                if line[1] == '-' and line[5] == '<':
                    p0, p1 = line[0] - r[0], line[0] - r[1]
                    if r[0] >= pivot:
                        newranges.append(r)
                    else:
                        # split
                        duh

                    if p1 < pivot:
                        newranges.append((p0, p1))
                    elif p0 >= pivot:
                        pass
                    else:
                        # split
                        duh

                elif line[1] == '+' and line[5] == '<':
                    p0, p1 = r[0] - line[2], r[1] - line[2]
                    if r[0] >= pivot:
                        newranges.append(r)
                    else:
                        # split
                        duh

                    if p1 < pivot:
                        newranges.append((p0, p1))
                    elif p0 >= pivot:
                        # not valid
                        pass
                    else:
                        # split
                        duh

                elif line[1] == '-' and line[5] == '>':
                    p0, p1 = line[0] - r[0], line[0] - r[1]

                    if r[1] <= pivot:
                        newranges.append(r)
                    elif r[0] >= pivot:
                        # not valid
                        pass
                    else:
                        # split
                        duh

                    if p0 > pivot:
                        newranges.append((p0, p1))
                    elif p1 <= pivot:
                        # not valid
                        pass
                    else:
                        # split
                        duh

                elif line[1] == '+' and line[5] == '>':
                    p0, p1 = r[0] - line[2], r[1] - line[2]

                    if r[1] <= pivot:
                        newranges.append(r)
                    elif r[0] >= pivot:
                        # not valid
                        pass
                    else:
                        # split
                        duh

                    if p0 > pivot:
                        newranges.append((p0, p1))
                    elif p1 <= pivot:
                        # not valid
                        pass
                    else:
                        # split
                        duh
                else:
                    assert 0
        else:
            # simple add/subtract, just shifts the existing ranges
            for r in ranges:
                if line[1] == '+':
                    newranges.append((r[0] - line[2], r[1] - line[2]))
                else:
                    newranges.append((line[0] - r[0], line[0] - r[1]))

        debug()
        debug(line)
        debug(ranges)
        debug(newranges)
        debug()

        ranges = sorted(set([_ for _ in newranges if _[0] <= _[1]]))

        # merge ranges
        newranges = []
        r = ranges[0]
        i = 1
        while i < len(ranges):
            if r[1] == ranges[i][0] - 1:
                r = (r[0], ranges[i][1])
            else:
                newranges.append(r)
                r = ranges[i]
            i += 1

    debug(ranges)
    print(sum(b-a+1 for a, b in ranges))

def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)
    if '2' in sys.argv:
        part2(*data)

if __name__ == '__main__':
    main()
