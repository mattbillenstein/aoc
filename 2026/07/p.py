#!/usr/bin/env pypy3

import sys
from collections import defaultdict

from z3 import Real, Solver, sat

DEBUG = sys.argv.count('-v')

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]
    rules = []
    for line in lines:
        line = line.split()
        if line[2] == 'at':
            a = line[0]
            x, y = [int(_) for _ in line[3].split(',')]
            rules.append(('at', a, x, y))

        elif line[2] == 'between':
            a, b, c = line[0], line[3], line[5]
            rules.append(('between', a, b, c))

        else:
            a, b = line[0], line[4]
            dx, dy = [int(_) for _ in line[2].split(',')]
            rules.append(('delta', a, b, dx, dy))

    return (rules,)

def part(rules):
    # Some midpoints fall on non-integer coordinates, thus we need Real here...
    solver = Solver()

    for op, *rest in rules:
        if op == 'at':
            a, x, y = rest
            ax, ay = Real(f'{a}x'), Real(f'{a}y')
            solver.add(ax == x)
            solver.add(ay == y)

        elif op == 'between':
            a, b, c = rest
            ax, ay = Real(f'{a}x'), Real(f'{a}y')
            bx, by = Real(f'{b}x'), Real(f'{b}y')
            cx, cy = Real(f'{c}x'), Real(f'{c}y')
            solver.add(ax == (bx + cx) / 2)
            solver.add(ay == (by + cy) / 2)

        elif op == 'delta':
            a, b, dx, dy = rest
            ax, ay = Real(f'{a}x'), Real(f'{a}y')
            bx, by = Real(f'{b}x'), Real(f'{b}y')
            solver.add(ax == bx + dx)
            solver.add(ay == by + dy)

    assert solver.check() == sat, 'No solution?'

    model = solver.model()

    vals = defaultdict(lambda: [None, None])
    for name, decl in sorted([(_.name(), _) for _ in model.decls()]):
        if DEBUG > 0:
            print(name, model[decl])
        n = name[:-1]
        xy = 0 if name[-1] == 'x' else 1
        vals[n][xy] = model[decl].py_value()

    if DEBUG > 0:
        for name, pt in vals.items():
            print(name, pt)

    if '1' in sys.argv:
        x, y = vals['SHOVEL']
        assert int(x) == x
        assert int(y) == y
        print(f'{int(x)},{int(y)}')

    if '2' in sys.argv and 'X' in vals:
        x, y = vals['X']
        assert int(x) == x
        assert int(y) == y
        print(f'{int(x)},{int(y)}')

def main():
    data = parse_input()
    part(*data)

if __name__ == '__main__':
    main()
