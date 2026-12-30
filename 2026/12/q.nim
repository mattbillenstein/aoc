#!/usr/bin/env nimbang
#nimbang-args c -d:release
#nimbang-settings hideDebugInfo

import os
import std/sequtils
import std/strutils
import std/tables
import std/heapqueue

import memo

import graph
import grid

var DEBUG = 0

proc print(args: varargs[string, `$`]) =
  echo args.join(" ")

type
  Room = tuple
    r: Grid
    m: Grid
  Rooms = Table[char, Room]

proc initRoom(): Room = (initGrid(), initGrid())

proc parse_input(): Table[char, Room] =
  var rooms = initTable[char, Room]()
  var room = ' '
  var m_r = 'r'
  var grid = initGrid()

  for line in stdin.lines:
    var ln = strip(line)
    if ln.startswith("Room"):
      room = ln[6]
      rooms[room] = initRoom()
    elif ln == "":
      if len(grid) > 0:
        if m_r == 'r':
          rooms[room].r = grid
        else:
          rooms[room].m = grid
        m_r = if m_r == 'm': 'r' else: 'm'
        grid = initGrid()
    else:
      grid.add(ln.toSeq())

  # store last grid, no newline after this
  rooms[room].m = grid

  return rooms

proc part1(rooms: Rooms) =
  let size = len(rooms['T'].m)
  let mx = size - 1
  let mid = size div 2
  let sides = {'L': (0, mid), 'R': (mx, mid), 'T': (mid, 0), 'B': (mid, mx)}.toTable
  let steps = {'L': ('<', 'R'), 'R': ('>', 'L'), 'T': ('^', 'B'), 'B': ('v', 'T')}.toTable

  proc dijkstra_x(t: char, side: char, lvl: int): Table[char, int] {.memoized.} =
    if lvl == 0:
      # mundane, neighbors are any . one step away
      let g = rooms[t].m
      var graph = initTable[Point, seq[tuple[v: Point, w: int]]]()
      for pt, c in giter(g):
        if c == '.':
          for npt, nc in neighbors4(g, pt):
            if nc == '.':
              if pt notin graph:
                graph[pt] = @[]
              graph[pt].add((npt, 1))

      let dist = dijkstra(graph, sides[side])
      for s, pt in sides:
        if s != side and dist.getOrDefault(sides[s], DIJKSTRA_MAX_DIST) < DIJKSTRA_MAX_DIST:
          result[s] = dist[sides[s]]

      return

    let g = rooms[t].r
    var graph = initTable[tuple[pt: Point, c: char], seq[tuple[v: tuple[pt: Point, c: char], w: int]]]()
    for pt, c in giter(g):
      for s in sides.keys:
        # other sides this grid
        for ns, d in dijkstra_x(c, s, lvl-1):
          if (pt, s) notin graph:
            graph[(pt, s)] = @[]
          graph[(pt, s)].add(((pt, ns), d))

        # adjacent grids one step away
        let (step, ns) = steps[s]
        let (npt, _) = stepc(g, pt, step)
        if npt != PtNone:
          if (pt, s) notin graph:
            graph[(pt, s)] = @[]
          graph[(pt, s)].add(((npt, ns), 1))

    let dist = dijkstra(graph, (sides[side], side))
    for s, pt in sides:
      if s != side and dist.getOrDefault((sides[s], s), DIJKSTRA_MAX_DIST) < DIJKSTRA_MAX_DIST:
        result[s] = dist[(sides[s], s)]
    let x = 1/0

  print(dijkstra_x('T', 'L', 9)['R'])

proc main() =
  let args = commandLineParams()
  for arg in args:
    if arg == "-v":
      DEBUG += 1

  let data = parse_input()

  if "1" in args:
    part1(data)

main()
