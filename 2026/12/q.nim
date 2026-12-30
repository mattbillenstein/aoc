#!/usr/bin/env nimbang
#nimbang-args c -d:release
#nimbang-settings hideDebugInfo

import os
import std/sequtils
import std/strformat
import std/strutils
import std/tables
import std/heapqueue

import priority_queue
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

  return rooms

proc part1(rooms: Rooms) =
  gprint(rooms['T'].m)

  let g = rooms['T'].r
  for pt, c in giter(g):
    let x = rooms[c].m
    print()
    print(pt, c)
    gprint(x)

  var pq = PriorityQueue[string]()
  pq.add_task("hi", 123)
  pq.add_task("hi", 123)
  print(pq.entries["hi"][])
  print(pq.heap[0][])
  print(pq.heap[1][])

  print(len(pq))
  print(pq.contains("hi"))
  print(pq.pop_task())
  print(pq.contains("hi"))

  print(len(pq))

proc main() =
  let args = commandLineParams()
  for arg in args:
    if arg == "-v":
      DEBUG += 1

  let data = parse_input()

  if "1" in args:
    part1(data)

main()
