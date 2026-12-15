#!/usr/bin/env pypy3

import sys

from algo import merge_ranges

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

def map_range(r, line):
    x, y = r
    assert x <= y, r

    xp, yp = (line[0] - y, line[0] - x) if line[1] == '-' else (x - line[2], y - line[2])

    if len(line) == 3:
        # simple add/subtract, just shifts the existing ranges
        return [(xp, yp)]

    L = []
    pivot = line[6]

    if line[5] == '<':
        # max of affected range
        yp = min(yp, pivot - 1)
        if y >= max(x, pivot):
            # unaffected range
            L.append((max(x, pivot), y))
    else:
        # >
        # min of affected range
        xp = max(xp, pivot + 1)
        if x <= min(y, pivot):
            # unaffected range
            L.append((x, min(y, pivot)))
    if xp <= yp:
        L.append((xp, yp))
            
    return L

def part2(lines):
    assert map_range((1, 1), ['acc', '+', -1]) == [(2, 2)]
    assert map_range((1, 2), ['acc', '+', 1]) == [(0, 1)]

    x = sorted(map_range((10, 30), ['acc', '+', -5, 'if', 'acc', '>', 20]))
    assert x == [(10, 20), (21, 35)], x

    x = sorted(map_range((10, 30), ['acc', '+', -5, 'if', 'acc', '<', 20]))
    assert x == [(15, 19), (20, 30)], x

    x = sorted(map_range((10, 30), ['acc', '+', 5, 'if', 'acc', '>', 20]))
    assert x == [(10, 20), (21, 25)], x

    x = sorted(map_range((10, 30), ['acc', '+', 5, 'if', 'acc', '<', 20]))
    assert x == [(5, 19), (20, 30)], x

    lines = [[int(b) if b[-1].isdigit() else b for b in a.split()][2:] for a in lines]
    lines.reverse()

    # sanity checks
    for line in lines:
        assert len(line) in (3, 7)
        assert line[1] in '+-'
        if len(line) > 3:
            assert line[3] == 'if'
            assert line[4] == 'acc'
            assert line[5] in '<>'

    ranges = [(2026, 2026)]
    for line in lines:
        newranges = []
        for r in ranges:
            newranges += map_range(r, line)

        debug()
        debug(line)
        debug(ranges)
        debug(newranges)

        ranges = merge_ranges(newranges)

        debug(ranges)
        debug()

    print(sum(b-a+1 for a, b in ranges))

def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)
    if '2' in sys.argv:
        part2(*data)

if __name__ == '__main__':
    main()
