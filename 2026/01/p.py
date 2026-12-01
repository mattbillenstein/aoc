#!/usr/bin/env pypy3

import sys
from collections import defaultdict

def debug(*args):
    if DEBUG:
        print(*args)

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    return (lines,)

def part(data):
    d = defaultdict(int)
    for id in data:
        d[int(id)] += 1
    L = list(d.items())
    L.sort(key=lambda x: x[1])

    if '1' in sys.argv:
        print(L[-3][0] * L[-2][0] * L[-1][0])

    if '2' in sys.argv:
        print(L[0][0] * L[1][0] * L[2][0])

def main():
    data = parse_input()
    part(*data)

if __name__ == '__main__':
    main()
