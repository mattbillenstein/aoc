#!/usr/bin/env pypy3

import sys

DEBUG = sys.argv.count('-v')

def debug(*args):
    if DEBUG:
        print(*args)

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    return (lines,)

def part1(data):
    tot = 0
    for code in data:
        # check each possible length x by assigning each given at position
        # mod x - if we find a conflict, inc and continue
        for cnt in range(1, 100000):
            instr = [None] * cnt
            conflict = False
            for i, c in enumerate(code):
                if c == '?':
                    continue

                if instr[i % cnt] not in (None, c):
                    conflict = True
                    break

                instr[i % cnt] = c

            if not conflict:
                tot += cnt
                debug(code, cnt)
                break

    print(tot)
        
def part2(data):
    # same as part1, but entire input as one code
    part1([''.join(data)])

def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)
    if '2' in sys.argv:
        part2(*data)

if __name__ == '__main__':
    main()
