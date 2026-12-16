import sys
sys.setrecursionlimit(10000)

def max_clique_size(adj, n):
    # adj: list of int bitmasks (no self loops). Tomita-style branch and bound with greedy coloring.
    best = 0
    # initial greedy clique lower bound
    order = sorted(range(n), key=lambda v: -bin(adj[v]).count('1'))
    cand = (1 << n) - 1
    size = 0
    for v in order:
        if cand >> v & 1:
            size += 1
            cand &= adj[v]
    best = size

    def color_sort(P):
        # returns list of (vertex, color) in coloring order
        verts = []
        colors = []
        color = 0
        p = P
        while p:
            color += 1
            q = p
            while q:
                lsb = q & -q
                v = lsb.bit_length() - 1
                verts.append(v); colors.append(color)
                p &= ~lsb
                q &= ~lsb
                q &= ~adj[v]
        return verts, colors

    def expand(P, depth):
        nonlocal best
        verts, colors = color_sort(P)
        for i in range(len(verts) - 1, -1, -1):
            if depth + colors[i] <= best:
                return
            v = verts[i]
            newP = P & adj[v]
            if newP:
                expand(newP, depth + 1)
            elif depth + 1 > best:
                best = depth + 1
            P &= ~(1 << v)
    expand((1 << n) - 1, 0)
    return best

def min_vertex_cover(n, edges):
    if n == 0 or not edges:
        return 0
    adj = [0]*n
    for u, v in edges:
        if u == v: continue
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    # split into connected components (ignore isolated vertices)
    seen = 0
    total = 0
    for s in range(n):
        if adj[s] == 0 or (seen >> s) & 1:
            continue
        # BFS component
        comp = []
        stack = [s]; seen |= 1 << s
        while stack:
            x = stack.pop(); comp.append(x)
            nb = adj[x] & ~seen
            while nb:
                lsb = nb & -nb; y = lsb.bit_length()-1
                seen |= lsb; stack.append(y); nb &= ~lsb
        m = len(comp)
        if m == 1:
            continue
        idx = {v:i for i,v in enumerate(comp)}
        # complement graph within component (for max independent set = max clique)
        comp_mask = 0
        for v in comp: comp_mask |= 1 << v
        cadj = [0]*m
        for i, v in enumerate(comp):
            non_nb = comp_mask & ~adj[v] & ~(1 << v)
            mask = 0
            while non_nb:
                lsb = non_nb & -non_nb; y = lsb.bit_length()-1
                mask |= 1 << idx[y]; non_nb &= ~lsb
            cadj[i] = mask
        mis = max_clique_size(cadj, m)
        total += m - mis
    return total

def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ''
    it = iter(nums)
    t = next(it)
    out = []
    for _ in range(t):
        try:
            n = next(it); m = next(it)
        except StopIteration:
            break
        edges = []
        for _ in range(m):
            try:
                u = next(it); v = next(it)
            except StopIteration:
                break
            edges.append((u, v))
        out.append(str(min_vertex_cover(n, edges)))
    return '\n'.join(out)

if __name__ == '__main__':
    import os
    inp = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    outd = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    files = []
    if os.path.isdir(inp):
        files = [f for f in os.listdir(inp) if f.endswith('.in')]
    if files:
        os.makedirs(outd, exist_ok=True)
        for f in files:
            with open(os.path.join(inp, f)) as fh:
                ans = solve(fh.read())
            with open(os.path.join(outd, f[:-3] + '.out'), 'w') as fh:
                fh.write(ans + '\n' if ans else '')
    else:
        sys.stdout.write(solve(sys.stdin.read()))
