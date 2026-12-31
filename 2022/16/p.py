#!/usr/bin/env pypy3

import re
import sys
from collections import defaultdict
from pprint import pprint

from graph import dijkstra

DEBUG = sys.argv.count('-v')

def debug(*args):
    if DEBUG:
        print(*args)

def parse_input():
    lines = [_.strip('\r\n') for _ in sys.stdin]

    valves = {}
    edges = {}
    for line in lines:
        mobj = re.match(r'^Valve ([A-Z]+) has flow rate=([0-9]+); tunnels? leads? to valves? ([ ,A-Z]+)$'
, line)
        name, rate, others = mobj.groups()
        others = others.split(', ')

        valves[name] = int(rate)
        edges[name] = others

    return valves, edges

def part(valves, edges):
    # eliminate zero valves except AA and compute distance to all other
    # non-zero valves - we dijkstra with every valve as a start, could
    # Floyd-Warshall as well
    valves = {k: r for k, r in valves.items() if r > 0 or k == 'AA'}
    dists = {}
    graph = {k: [(e, 1) for e in v] for k, v in edges.items()}
    for valve, rate in valves.items():
        d, _ = dijkstra(graph, valve)
        dists[valve] = [(n, d) for n, d in d.items() if n in valves and n != valve and n != 'AA']

    if DEBUG > 1:
        pprint(dists)

    # not entirely my idea here, but tired of fighting with heuristic
    # algorithms ala A-Star
    #
    # enumerate all paths and store the best score for opened valves in that
    # path - bit-pack magic for the set of opened valves

    bits = {_: 2**i for i, _ in enumerate(sorted([_ for _ in dists if _ != 'AA']))}
    bits['AA'] = 0
    debug(bits)

    def dfs(path, best):
        score = sum(valves[v] * (30-t) for v, t in path)
        key = sum(bits[v] for v, _ in path)
        if score > best[key]:
            best[key] = score

        v, t = path[-1]
        visited = set(_[0] for _ in path)
        nxt = [(u, t+d+1) for u, d in dists[v] if t+d+1 <= 30 and u not in visited]
        if not nxt:
            return (score, path)
        return max(dfs(path + (_,), best) for _ in nxt)

    if '1' in sys.argv:
        score, path = dfs((('AA', 0),), best := defaultdict(int))
        debug(path)
        print(score)

    if '2' in sys.argv:
        # all paths after training the elephant
        dfs((('AA', 4),), best := defaultdict(int))

        # sum of best two disjoint paths
        mx = 0
        for k1, v1 in best.items():
            for k2, v2 in best.items():
                if k1 & k2 == 0:
                    if v1 + v2 > mx:
                        mx = v1 + v2

        print(mx)

def main():
    data = parse_input()
    part(*data)

if __name__ == '__main__':
    main()
