#!/usr/bin/env pypy3

import sys

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    return (lines[0].split(),)

def calc(disp, b):
    # only works on test and my input probably
    if b == '[oct]':
        x = int(oct(disp)[2:])
    elif b == '[bksp]':
        x = int(str(disp)[:-1] or '0')
    elif b[2:4] == '->':
        x = int(str(disp).replace(b[1], b[4]).lstrip('0') or '0')
    elif b[1] == '*':
        x = disp * int(b[2])
    elif b[1] == '/':
        x = disp // int(b[2])
    elif b[1] == '*':
        x = disp * int(b[2])
    else:
        # [3]
        x = int((str(disp) + b[1]).lstrip('0'))

    if x <= 9999:
        return x
    return disp

def part1(buttons, presses=3):
    nums = set()
    for a in buttons:
        for b in buttons:
            for c in buttons:
                disp = calc(calc(calc(0, a), b), c)
                nums.add(disp)
    print(sum(nums))

def part2(buttons):
    # put numbers we can reach in q and check every single button press against
    # those numbers for new numbers we can reach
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
