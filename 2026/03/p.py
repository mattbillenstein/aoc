#!/usr/bin/env pypy3

import sys

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]

    # keep set of potential corner points
    pts = set()
    for i, row in enumerate(lines):
        for j, c in enumerate(row):
            if c == '#':
                pts.add((i, j))

    return (pts,)

def part(pts):
    # count squares based on corners with/out rotation
    cnt1 = cnt2 = 0
    for pt1 in pts:
        for pt2 in pts:
            if pt2[1] >= pt1[1] and pt2[0] > pt1[0]:
                dx = pt2[0] - pt1[0]
                dy = pt2[1] - pt1[1]

                # clockwise rotation, bottom left/right points are
                # -dy in x and + dx in y
                pt3 = (pt1[0] - dy, pt1[1] + dx)
                pt4 = (pt2[0] - dy, pt2[1] + dx)

                #print(pt1, pt2, pt3, pt4, dx, dy)

                if pt3 in pts and pt4 in pts:
                    if pt1[1] == pt2[1]:
                        cnt1 += 1
                    cnt2 += 1

    if '1' in sys.argv:
        print(cnt1)
    if '2' in sys.argv:
        print(cnt2)

def main():
    data = parse_input()
    part(*data)

if __name__ == '__main__':
    main()
