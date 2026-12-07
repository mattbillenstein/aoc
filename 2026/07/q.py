#!/usr/bin/env pypy3

import sys
from collections import defaultdict
from pprint import pprint

from grid import SparseGrid

DEBUG = sys.argv.count('-v')

def debug(*args):
    if DEBUG:
        print(*args)

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    locs = {}
    betweens = set()
    deltas = set()
    for line in lines:
        if 'is at' in line:
            line = line.split()
            pt = tuple([int(_) for _ in line[-1].split(',')])
            locs[line[0]] = pt
        elif 'is between' in line:
            line = line.split()
            betweens.add( (line[0],) + tuple(sorted([line[3], line[5]])) )
        else:
            line = line.split()
            dx, dy = [int(_) for _ in line[2].split(',')]
            deltas.add((line[0], line[-1], dx, dy))

    return (locs, deltas, betweens)

def part(locs, deltas, betweens):
    changed = True
    while changed:
        print(len(locs), len(deltas), len(betweens))
        changed = False
        if 1:
            aliases = {}
            for _ in range(10):
                dupes = defaultdict(list)
                for a, b, c in betweens:
                    dupes[(b, c)].append(a)
                    dupes[(a, c)].append(b)
                    dupes[(a, b)].append(c)
                for a, b, dx, dy in deltas:
                    dupes[(b, dx, dy)].append(a)
                    dupes[(a, -dx, -dy)].append(b)

                for k, L in dupes.items():
                    if len(L) > 1:
                        a = f'A{len(aliases)}'
                        for x in L:
                            aliases[x] = a

                locs = {aliases.get(k, k): v for k, v in locs.items()}
                betweens = set([
                    (aliases.get(a, a),) + tuple(sorted([aliases.get(b, b), aliases.get(c, c)])) for a, b, c in betweens
                ])
                deltas = set([
                    (aliases.get(a, a), aliases.get(b, b), dx, dy) for a, b, dx, dy in deltas
                ])

        for tup in list(deltas):
            a, b, dx, dy = tup
            if b in locs:
                x, y = locs[b]
                pt = (x + dx, y + dy)
                if a in locs:
                    assert locs[a] == pt
                else:
                    locs[a] = pt
                deltas.remove(tup)
                changed = True
            elif a in locs:
                x, y = locs[a]
                pt = (x - dx, y - dy)
                if b in locs:
                    assert locs[b] == pt
                else:
                    locs[b] = pt
                deltas.remove(tup)
                changed = True
            
        for tup in list(betweens):
            a, b, c = tup
            if b in locs and c in locs:
                bx, by = locs[b]
                cx, cy = locs[c]
                locs[a] = ((bx + cx) // 2, (by + cy) // 2)
                betweens.remove(tup)
                changed = True
            elif a in locs and b in locs:
                # project c
                ax, ay = locs[a]
                bx, by = locs[b]
                dx, dy = ax-bx, ay-by
                locs[c] = (ax + dx, ay + dy)
                betweens.remove(tup)
                changed = True
            elif a in locs and c in locs:
                # project b
                ax, ay = locs[a]
                cx, cy = locs[c]
                dx, dy = ax-cx, ay-cy
                locs[b] = (ax + dx, ay + dy)
                betweens.remove(tup)
                changed = True

    if '1' in sys.argv:
        x, y = locs['SHOVEL']
        print(f"{x},{y}")

    if 1:
        for k, pt in locs.items():
            print((k, 'at', pt))
        for tup in sorted(deltas):
            print(tup, 'delta')
        for tup in sorted(betweens):
            print(tup, 'between')

    for tup in list(betweens):
        a, b, c in tup
        if a in locs or b in locs or c in locs:
            print(tup, locs.get(a), locs.get(b), locs.get(c))
            duh

#    g = SparseGrid([])
#    for _, pt in locs.items():
#        g.setc(pt, '#')
#    g.draw()
#    import time
#    time.sleep(100)

def main():
    data = parse_input()
    part(*data)

if __name__ == '__main__':
    main()
