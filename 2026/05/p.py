#!/usr/bin/env pypy3

import sys

def button(b):
    # convert button to callable
    if b == '[oct]':
        f = lambda x: min(int(oct(x)[2:]), 9999)
    elif b == '[bksp]':
        f = lambda x: min(x // 10, 9999)
    elif b[2:4] == '->':
        f = lambda x, a=b[1], b=b[4]: min(int(str(x).replace(a, b).lstrip('0') or '0'), 9999)
    elif b[1] == '*':
        f = lambda x, y=int(b[2]): min(x * y, 9999)
    elif b[1] == '/':
        f = lambda x, y=int(b[2]): min(x // y, 9999)
    else:
        f = lambda x, y=b[1]: min(int((str(x) + y).lstrip('0')), 9999)
    return f

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    return([button(_) for _ in lines[0].split()],)

def part1(buttons):
    nums = set()
    for a in buttons:
        for b in buttons:
            for c in buttons:
                disp = c(b(a(0)))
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
            x = b(disp)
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
