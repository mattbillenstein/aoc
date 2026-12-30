import std/heapqueue
import std/tables

type
  Task*[T] = ref object
    priority: int
    count: int
    removed: bool
    item: T

proc `<`*[T](a, b: Task[T]): bool =
  if a.priority == b.priority:
    return a.count < b.count
  return a.priority < b.priority

type
  PriorityQueue*[T] = object
    heap*: HeapQueue[Task[T]]
    entries*: Table[T, Task[T]]
    counter: int

proc add_task*[T](pq: var PriorityQueue[T], item: T, priority: int) =
  if pq.entries.hasKey(item):
    pq.entries[item].removed = true
  pq.counter += 1
  let task = Task[T](priority: priority, count: pq.counter, item: item)
  pq.heap.push(task)
  pq.entries[item] = task

proc pop_task*[T](pq: var PriorityQueue[T]): T =
  while len(pq.entries) > 0:
    let task = pq.heap.pop()
    if not task.removed:
      pq.entries.del(task.item)
      return task.item

proc contains*[T](pq: PriorityQueue[T], item: T): bool =
  return pq.entries.hasKey(item)

proc len*[T](pq: PriorityQueue[T]): int =
  return len(pq.entries)
