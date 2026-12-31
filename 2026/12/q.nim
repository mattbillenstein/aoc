#!/usr/bin/env nimbang
#nimbang-args c -d:release
#nimbang-settings hideDebugInfo

import os
import std/sequtils
import std/strutils
import std/tables

import memo

import graph
import grid

var DEBUG = 0

proc print(args: varargs[string, `$`]) =
  echo args.join(" ")

type
  Room = tuple[r, m: Grid]
  Rooms = Table[char, Room]

proc parse_input(): Rooms =
  var room = '\0'
  var m_r = 'r'
  var grid = default(Grid)

  for line in stdin.lines:
    var ln = strip(line)
    if ln.startswith("Room"):
      room = ln[6]
      result[room] = default(Room)
    elif ln == "":
      if len(grid) > 0:
        if m_r == 'r':
          result[room].r = grid
        else:
          result[room].m = grid
        m_r = if m_r == 'm': 'r' else: 'm'
        grid = default(Grid)
    else:
      grid.add(ln.toSeq())

  # store last grid, no newline after this
  result[room].m = grid

proc part1(rooms: Rooms) =
  let size = len(rooms['T'].m)
  let mx = size - 1
  let mid = size div 2
  let sides = {'L': (0, mid), 'R': (mx, mid), 'T': (mid, 0), 'B': (mid, mx)}.toTable
  let steps = {'L': ('<', 'R'), 'R': ('>', 'L'), 'T': ('^', 'B'), 'B': ('v', 'T')}.toTable

  proc dijkstra_x(t: char, lvl: int): Table[char, Table[char, int]] {.memoized.} =
    if lvl == 0:
      # mundane, neighbors are any . one step away
      let g = rooms[t].m
      var graph: Table[Point, seq[tuple[v: Point, w: int]]]
      for pt, c in giter(g):
        if c == '.':
          for npt, nc in neighbors4(g, pt):
            if nc == '.':
              graph.mgetOrPut(pt, @[]).add((npt, 1))

      for side, pt in sides:
        let dist = dijkstra(graph, pt)
        for s, pt2 in sides:
          if s != side and dist.getOrDefault(pt2, DIJKSTRA_MAX_DIST) < DIJKSTRA_MAX_DIST:
            result.mgetOrPut(side, default(Table[char, int]))[s] = dist[pt2]

      return

    let g = rooms[t].r
    var graph: Table[PointChar, seq[tuple[v: PointChar, w: int]]]
    for pt, c in giter(g):
      for s in sides.keys:
        # other sides this grid
        let dist = dijkstra_x(c, lvl-1)
        if dist.hasKey(s):
          for ns, d in dist[s]:
            graph.mgetOrPut((pt, s), @[]).add(((pt, ns), d))

        # adjacent grids one step away
        let (step, ns) = steps[s]
        let (npt, _) = stepc(g, pt, step)
        if npt != PtNone:
          graph.mgetOrPut((pt, s), @[]).add(((npt, ns), 1))

    for side, pt in sides:
      let dist = dijkstra(graph, (pt, side))
      for s, pt2 in sides:
        if s != side and dist.getOrDefault((pt2, s), DIJKSTRA_MAX_DIST) < DIJKSTRA_MAX_DIST:
          result.mgetOrPut(side, default(Table[char, int]))[s] = dist[(pt2, s)]

  print(dijkstra_x('T', 9)['L']['R'])

proc main() =
  let args = commandLineParams()
  for arg in args:
    if arg == "-v":
      DEBUG += 1

  let data = parse_input()

  if "1" in args:
    part1(data)

main()
