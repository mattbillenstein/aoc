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

def num_locs(id, i, lines):
    # Recursively compute how many locations solve for the given range and
    # instruction
    if i >= len(lines):
        return 1

    line = lines[i]
    ids = map_id(id, line)
    debug(i, id, len(ids), line)
    return sum(num_locs(_, i+1, lines) for _ in ids)

def part2(lines):
    # Count solutions recursively...

    # Cleanup data a bit and reverse
    lines = list(reversed([[int(b) if b[-1].isdigit() else b for b in a.split()][2:] for a in lines]))

    # sanity checks
    for line in lines:
        assert len(line) in (3, 7), len(line)
        assert line[1] in '+-'
        if len(line) == 7:
            assert line[3] == 'if'
            assert line[4] == 'acc'
            assert line[5] in '<>'

    print(num_locs(2026, 0, lines))

def map_id(id, line):
    ids = []
    if len(line) > 3:
        # the < and > operators introduce a discontinuity which may
        # change or even eliminate ranges, we need to figure out which new
        # ranges solve for existing ranges...
        pivot = line[6]
        if line[1] == '-' and line[5] == '<':
            p = line[0] - id
            if id >= pivot:
                ids.append(id)
            else:
                duh

            if p < pivot:
                ids.append(p)
            elif p0 >= pivot:
                pass
            else:
                duh

        elif line[1] == '+' and line[5] == '<':
            p = id - line[2]
            if id >= pivot:
                ids.append(id)
            else:
                # not valid
                pass

            if p < pivot:
                ids.append(p)
            elif p >= pivot:
                # not valid
                pass
            else:
                duh

        elif line[1] == '-' and line[5] == '>':
            p = line[0] - id

            if id <= pivot:
                ids.append(id)
            elif id >= pivot:
                # not valid
                pass
            else:
                duh

            if p > pivot:
                ids.append(p)
            elif p1 <= pivot:
                # not valid
                pass
            else:
                duh

        elif line[1] == '+' and line[5] == '>':
            p = id - line[2]

            if id <= pivot:
                ids.append(id)
            elif id > pivot:
                # not valid
                pass
            else:
                duh

            if p > pivot:
                ids.append(p)
            elif p <= pivot:
                # not valid
                pass
            else:
                duh

    else:
        # simple add/subtract, just shifts the existing ranges
        if line[1] == '+':
            ids.append(id - line[2])
        else:
            ids.append(line[0] - id)

    return ids

def part2a(lines):
    # Actually compute instead of just counting all solutions

    # Cleanup data a bit and reverse
    lines = list(reversed([[int(b) if b[-1].isdigit() else b for b in a.split()][2:] for a in lines]))

    # sanity checks
    for line in lines:
        assert len(line) in (3, 7), len(line)
        assert line[1] in '+-'
        if len(line) == 7:
            assert line[3] == 'if'
            assert line[4] == 'acc'
            assert line[5] in '<>'

    ids = [2026]
    for line in lines:
        newids = []
        for id in ids:
            newids += map_id(id, line)
        debug(ids, len(ids))
        ids = sorted(set(newids))
        debug(ids, len(ids))
        debug(line)
        debug()

    debug(ids)
    print(len(ids))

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
