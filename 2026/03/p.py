#!/usr/bin/env pypy3

import sys

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    pts = set()
    for i, row in enumerate(lines):
        for j, c in enumerate(row):
            if c == '#':
                pts.add((i, j))
    return (pts,)

def part1(pts):
    # how many squares
    cnt = 0
    for pt1 in pts:
        for pt2 in pts:
            if pt1[1] == pt2[1] and pt2[0] > pt1[0]:
                dist = pt2[0] - pt1[0]
                pt3 = (pt1[0], pt1[1] + dist)
                pt4 = (pt1[0] + dist, pt1[1] + dist)
                #print(pt1, pt2, pt3, pt4, dist)
                if pt3 in pts and pt4 in pts:
                    cnt += 1
    print(cnt)

def part2(pts):
    # how many squares, any rotation
    cnt = 0
    for pt1 in pts:
        for pt2 in pts:
            if pt2[1] >= pt1[1] and pt2[0] > pt1[0]:
                distx = pt2[0] - pt1[0]
                disty = pt2[1] - pt1[1]

                # bottom left
                pt3 = (pt1[0] - disty, pt1[1] + distx)

                # bottom right
                pt4 = (pt2[0] - disty, pt2[1] + distx)

                #print(pt1, pt2, pt3, pt4, distx, disty)
                if pt3 in pts and pt4 in pts:
                    cnt += 1
    print(cnt)

def main():
    data = parse_input()
    if '1' in sys.argv:
        part1(*data)
    if '2' in sys.argv:
        part2(*data)

if __name__ == '__main__':
    main()
