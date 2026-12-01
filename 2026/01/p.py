#!/usr/bin/env pypy3

import math
import sys
from collections import defaultdict

def parse_input():
    lines = [int(_.strip('\r\n')) for _ in sys.stdin]
    return (lines,)

def part(data):
    d = defaultdict(int)
    for id in data:
        d[id] += 1

    L = list(d.items())
    L.sort(key=lambda x: x[1])
    L = [_[0] for _ in L]

    if '1' in sys.argv:
        print(math.prod(L[-3:]))

    if '2' in sys.argv:
        print(math.prod(L[:3]))

def main():
    data = parse_input()
    part(*data)

if __name__ == '__main__':
    main()
