import random, itertools, time, sys
sys.path.insert(0, '.')
from main import min_vertex_cover

def brute(n, edges):
    for k in range(n+1):
        for c in itertools.combinations(range(n), k):
            s=set(c)
            if all(u in s or v in s for u,v in edges):
                return k
    return n

random.seed(42)
# correctness vs brute force
for trial in range(300):
    n = random.randint(1, 14)
    p = random.choice([0.1,0.3,0.5,0.7,0.9])
    edges = [(i,j) for i in range(n) for j in range(i+1,n) if random.random()<p]
    a, b = min_vertex_cover(n, edges), brute(n, edges)
    assert a == b, (n, edges, a, b)
print('correctness: 300 random graphs vs brute force PASS')
# edge cases
assert min_vertex_cover(1, []) == 0
assert min_vertex_cover(40, []) == 0
assert min_vertex_cover(40, [(i,j) for i in range(40) for j in range(i+1,40)]) == 39
print('edge cases PASS')
# benchmark N=40, T=64 worst-ish densities
for p in [0.1, 0.3, 0.5, 0.7, 0.9]:
    graphs=[]
    for _ in range(64):
        edges=[(i,j) for i in range(40) for j in range(i+1,40) if random.random()<p]
        graphs.append(edges)
    t0=time.perf_counter()
    ans=[min_vertex_cover(40,e) for e in graphs]
    dt=time.perf_counter()-t0
    print(f'benchmark p={p}: 64 graphs N=40 in {dt*1000:.1f}ms, answers {min(ans)}-{max(ans)}')
