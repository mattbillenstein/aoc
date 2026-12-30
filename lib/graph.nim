import std/tables
import std/heapqueue

const DIJKSTRA_MAX_DIST* = high(int) div 2

type Task*[T] = tuple[dist:int, item: T]

proc dijkstra*[T](graph: Table[T, seq[tuple[v: T, w: int]]], start: T): Table[T, int] =
  var pq = HeapQueue[Task[T]]()
  var dist = initTable[T, int]()
  for v in graph.keys:
    let d = if v == start: 0 else: DIJKSTRA_MAX_DIST
    dist[v] = d
    pq.push((d, v))

  while len(pq) > 0:
    let (d, u) = pq.pop()

    # ignore stale tasks
    if d > dist[u]:
      continue

    for v, w in graph[u].items:
      let alt = dist[u] + w
      if alt < dist[v]:
        pq.push((alt, v))
        dist[v] = alt

  return dist
