#!/usr/bin/env pypy3

import sys

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    return (lines,)

def part(data):
    from z3 import Real, Solver, sat

    solver = Solver()

    vals = {}

    for line in data:
        if 'is at' in line:
            line = line.split()
            a = line[0]
            x, y = [int(_) for _ in line[-1].split(',')]
            if a in vals:
                ax, ay = vals[a]
            else:
                vals[a] = ax, ay = Real(f'{a}x'), Real(f'{a}y')

            solver.add(ax == x)
            solver.add(ay == y)

        elif 'is between' in line:
            line = line.split()
            a, b, c = line[0], line[3], line[5]
            if a in vals:
                ax, ay = vals[a]
            else:
                vals[a] = ax, ay = Real(f'{a}x'), Real(f'{a}y')
            if b in vals:
                bx, by = vals[b]
            else:
                vals[b] = bx, by = Real(f'{b}x'), Real(f'{b}y')
            if c in vals:
                cx, cy = vals[c]
            else:
                vals[c] = cx, cy = Real(f'{c}x'), Real(f'{c}y')

            solver.add(ax == (bx + cx) / 2)
            solver.add(ay == (by + cy) / 2)

        else:
            line = line.split()
            a, b = line[0], line[-1]
            dx, dy = [int(_) for _ in line[2].split(',')]
            if a in vals:
                ax, ay = vals[a]
            else:
                vals[a] = ax, ay = Real(f'{a}x'), Real(f'{a}y')
            if b in vals:
                bx, by = vals[b]
            else:
                vals[b] = bx, by = Real(f'{b}x'), Real(f'{b}y')

            solver.add(ax == bx + dx)
            solver.add(ay == by + dy)

    # 4. Check if a solution exists and print it
    assert solver.check() == sat, 'No solution?'

    model = solver.model()

    if 0:
        for k in sorted(vals):
            x, y = vals[k]
            print()
            print(k, x, y)
            x, y = (model[x].as_long(), model[y].as_long())
            print(k, x, y)

    if '1' in sys.argv:
        x, y = vals['SHOVEL']
        x, y = (model[x].as_long(), model[y].as_long())
        print(f'{x},{y}')

    if '2' in sys.argv and 'X' in vals:
        x, y = vals['X']
        x, y = (model[x].as_long(), model[y].as_long())
        print(f'{x},{y}')

def part2(data):
    pass

def main():
    data = parse_input()
    part(*data)

if __name__ == '__main__':
    main()
