"""Pure-Python exact search for a nonempty 4-regular subgraph.

Branch on a vertex v: either v is out, or v is in and we choose exactly
4 of its neighbours to join to v in the subgraph (those neighbours are
then in, each needing total degree 4). Prune when an 'in' vertex cannot
reach degree 4. Twin pair => union is 4-regular, so no 4-regular
subgraph => no twin pair.
"""
import itertools, sys, time

def find_4reg(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v); adj[v].append(u)
    # state: 0 undecided, 1 in, 2 out; deg = chosen degree so far
    nodes = [0]
    def avail_of(v, state, deg, chosen):
        return [w for w in adj[v]
                if state[w] != 2 and deg[w] < 4
                and (min(v, w), max(v, w)) not in chosen]
    def rec(state, deg, chosen):
        nodes[0] += 1
        # feasibility of 'in' vertices
        pending = []
        for v in range(n):
            if state[v] == 1 and deg[v] < 4:
                av = avail_of(v, state, deg, chosen)
                if deg[v] + len(av) < 4:
                    return None
                pending.append((len(av), v, av))
        if pending:
            pending.sort()
            _, v, av = pending[0]
            need = 4 - deg[v]
            for extra in itertools.combinations(av, need):
                state2 = state[:]; deg2 = deg[:]; chosen2 = set(chosen)
                deg2[v] = 4
                for w in extra:
                    state2[w] = 1; deg2[w] += 1
                    chosen2.add((min(v, w), max(v, w)))
                r = rec(state2, deg2, chosen2)
                if r is not None:
                    return r
            return None
        cand = [v for v in range(n) if state[v] == 0]
        if not cand:
            if any(state[v] == 1 for v in range(n)):
                return chosen
            return None
        v = min(cand, key=lambda v: len(adj[v]))
        # branch 1: v out
        state2 = state[:]; state2[v] = 2
        r = rec(state2, deg, chosen)
        if r is not None:
            return r
        # branch 2: v in, choose its 4 neighbours
        nbrs = [w for w in adj[v] if state[w] != 2 and deg[w] < 4]
        if len(nbrs) < 4:
            return None
        for four in itertools.combinations(nbrs, 4):
            state2 = state[:]; deg2 = deg[:]; chosen2 = set(chosen)
            state2[v] = 1; deg2[v] = 4
            for w in four:
                state2[w] = 1; deg2[w] += 1
                chosen2.add((min(v, w), max(v, w)))
            r = rec(state2, deg2, chosen2)
            if r is not None:
                return r
        return None
    res = rec([0]*n, [0]*n, set())
    return res, nodes[0]

BASE_EDGES = [(0,7),(5,7),(0,8),(6,8),(1,9),(2,9),(2,10),(3,10),(7,10),
 (1,11),(4,11),(8,11),(10,11),(4,12),(6,12),(7,12),(9,12),(3,13),(5,13),
 (8,13),(9,13),(0,14),(1,14),(2,14),(3,14),(4,14),(5,14),(6,14),(0,15),
 (1,15),(2,15),(3,15),(4,15),(5,15),(6,15),(7,15),(8,15),(9,15),(10,15),
 (11,15),(12,15),(13,15),(0,16),(1,16),(2,16),(3,16),(4,16),(5,16),(6,16),
 (7,16),(8,16),(9,16),(10,16),(11,16),(12,16),(13,16),(14,16),(15,16)]

if __name__ == "__main__":
    k5 = list(itertools.combinations(range(5), 2))
    print("K5 4-reg:", find_4reg(5, k5))
    edges = BASE_EDGES + [(0,17),(9,17),(15,17),(16,17)]
    print("62-edge graph:", len(edges), "edges, 18 vertices")
    t0 = time.time()
    res, nodes = find_4reg(18, edges)
    print(f"4-regular subgraph: {res} (search nodes {nodes}, {time.time()-t0:.2f}s)")
    print("PASS a(18) >= 62" if res is None else "FAIL")
    # sensitivity control: base + edge (0,1) must contain one
    t0 = time.time()
    res2, nodes2 = find_4reg(17, BASE_EDGES + [(0,1)])
    print(f"control base+(0,1): found={res2 is not None} (nodes {nodes2}, {time.time()-t0:.2f}s)")
