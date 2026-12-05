#!/usr/bin/env pypy3

import itertools
import random
import sys

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    return (lines[0].split(),)

def calc(disp, b):
    # only works on test and my input probably
    last = disp
    if b == '[1->9]':
        disp = int(str(disp).replace('1', '9'))
    elif b == '[0->9]':
        disp = int(str(disp).replace('0', '9').lstrip('0'))
    elif b == '[oct]':
        disp = int(oct(disp)[2:])
    elif b == '[*9]':
        disp *= 9
    elif b == '[3]':
        disp = int((str(disp) + '3').lstrip('0'))
    elif b == '[bksp]':
        disp = int(str(disp)[:-1] or '0')
    elif b == '[/2]':
        disp = disp // 2
    elif b == '[*8]':
        disp *= 8
    elif b == '[7]':
        disp = int((str(disp) + '7').lstrip('0'))
    elif b == '[9]':
        disp = int((str(disp) + '9').lstrip('0'))
    else:
        print(b)
        assert 0

    if len(str(disp)) > 4:
        disp = last

    return disp

def part1(buttons, presses=3):
    nums = set()
    for repeat in range(0, presses+1):
        for tup in itertools.product(buttons, repeat=repeat):
            disp = 0
            for b in tup:
                disp = calc(disp, b)
            nums.add(disp)
    print(sum(nums))

def part2(buttons):
    # put numbers we can reach in q and check every single button press against
    # that number for new numbers we can reach
    nums = set()

    q = [0]
    while q:
        disp = q.pop()
        for b in buttons:
            x = calc(disp, b)
            if x not in nums:
                nums.add(x)
                q.append(x)

    print(sum(nums))

def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)
    if '2' in sys.argv:
        part2(*data)

if __name__ == '__main__':
    main()
