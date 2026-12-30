import std/tables

import priority_queue

proc dijkstra*[T](graph: Table[T, seq[tuple[v: T, w: int]]], start: T): Table[T, int] =
  var pq = PriorityQueue[T]()
  var dist = initTable[T, int]()
  for v in graph.keys:
    let d = if v == start: 0 else: high(int) div 2
    dist[v] = d
    pq.add_task(v, d)

  while len(pq) > 0:
    let u = pq.pop_task()
    for v, w in graph[u].items:
      if v in pq:
        let alt = dist[u] + w
        if alt < dist[v]:
          pq.add_task(v, alt)
          dist[v] = alt

  return dist
