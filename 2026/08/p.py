#!/usr/bin/env pypy3

import math
import sys

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1])
    length = int(lines[2].split()[-1])
    return (seed, start, length)

def extend(seed, start, length):
    s = seed
    n = 0
    while len(s) < (start + length * 2):
        n += 1
        s = s + s[n-1:2*(n-1)+1][::-1]
        #print(n, len(s), s)
    return s

def part1(seed, start, length):
    s = extend(seed, start, length)
    pw = s[start-1:start+length-1]
    print(pw)

def part2(seed, start, length):
    start += 100000000000000

    s = ''
    for idx in range(start - 1, start - 1 + length):
        while idx >= len(seed):
            # triangular number offset
            x = idx - len(seed)

            # inverse triangular number formula
            n = (math.isqrt(8 * x + 1) - 1) // 2

            # nth triangular number; start of "block"
            nstart = n*(n+1)//2

            # In the nth round, the end of the block we copied is at 2*n, go
            # back from there offset places to get the source index...
            nidx = 2*n - (x - nstart)

            #print(idx, n, x, nstart, nidx)

            idx = nidx

        s += seed[idx]

    print(s)

def part2a(seed, start, length):
    # first slow solution
    start += 100000000000000

    # inc position by n until we pass the needed start
    pos = len(seed)
    n = 1
    while pos < start:
        a, b = n, 2 * n - 1
        pos += n
        #print(pos, n, b, a, list(range(b, a-1, -1)))
        n += 1

    # now back up 1 and generate the list of indexes
    n -= 1
    pos -= n
    a, b = n, 2 * n - 1
    L = list(range(b, a-1, -1))
    L2 = L[start - pos - 1:start - pos - 1 + length]

    # extend the seed to the max needed index
    s = extend(seed, max(L2), 1)

    # convert back to seed
    pw = ''.join(s[_-1] for _ in L2)
    print(pw)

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
