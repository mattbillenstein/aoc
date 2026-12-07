#!/usr/bin/env pypy3

import sys

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    return (lines,)

def part(data):
    # why do we need Real instead of Int here?

    from z3 import Real, Solver, sat

    solver = Solver()

    for line in data:
        if 'is at' in line:
            line = line.split()
            a = line[0]
            x, y = [int(_) for _ in line[-1].split(',')]
            ax, ay = Real(f'{a}x'), Real(f'{a}y')

            solver.add(ax == x)
            solver.add(ay == y)

        elif 'is between' in line:
            line = line.split()
            a, b, c = line[0], line[3], line[5]
            ax, ay = Real(f'{a}x'), Real(f'{a}y')
            bx, by = Real(f'{b}x'), Real(f'{b}y')
            cx, cy = Real(f'{c}x'), Real(f'{c}y')

            solver.add(ax == (bx + cx) / 2)
            solver.add(ay == (by + cy) / 2)

        else:
            line = line.split()
            a, b = line[0], line[-1]
            dx, dy = [int(_) for _ in line[2].split(',')]
            ax, ay = Real(f'{a}x'), Real(f'{a}y')
            bx, by = Real(f'{b}x'), Real(f'{b}y')

            solver.add(ax == bx + dx)
            solver.add(ay == by + dy)

    # 4. Check if a solution exists and print it
    assert solver.check() == sat, 'No solution?'

    model = solver.model()

    if 0:
        for decl in model.decls():
            print(decl, model[decl])

    if '1' in sys.argv:
        x, y = Real('SHOVELx'), Real('SHOVELy')
        x, y = (model[x].as_long(), model[y].as_long())
        print(f'{x},{y}')

    if '2' in sys.argv:
        x, y = Real('Xx'), Real('Xy')
        x, y = (model[x].as_long(), model[y].as_long())
        print(f'{x},{y}')

def part2(data):
    pass

def main():
    data = parse_input()
    part(*data)

if __name__ == '__main__':
    main()
