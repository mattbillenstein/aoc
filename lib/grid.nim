import std/strutils

type
  Grid* = seq[seq[char]]
  Point* = tuple[x, y: int]

proc initGrid*(): Grid = @[]

let PtNone*: Point = (low(int), low(int))

proc gprint*(g: Grid) =
  for row in g:
    echo(join(row))

iterator giter*(g: Grid): tuple[pt: Point, c: char] =
  for y, row in g:
    for x, c in row:
      yield ((x, y), c)

proc stepc*(g: Grid, pt: Point, dir: char): tuple[pt: Point, c: char] =
  var (x, y) = pt
  if dir == '>':
    x += 1
  elif dir == '<':
    x -= 1
  elif dir == 'v':
    y += 1
  elif dir == '^':
    y -= 1

  if 0 <= x and x < len(g[0]) and 0 <= y and y < len(g):
    return ((x, y), g[y][x])
  return (PtNone, '\7')

iterator neighbors4*(g: Grid, pt: Point): tuple[pt: Point, c: char] =
  for dir in "<>v^":
    let (npt, nc) = stepc(g, pt, dir)
    if npt != PtNone:
      yield (npt, nc)
