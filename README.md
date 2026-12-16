# Minimum Vertex Cover: Fast Exact Graph Kernel

Exact minimum vertex cover solver in pure Python (standard library only, no network),
built for the make.fun bounty "Minimum Vertex Cover: Fast Exact Graph Kernel".

## Problem
Input: integer T (1..64), then T graphs. Each graph: `N M` (1<=N<=40) followed by M lines `u v`.
Output: exact minimum vertex cover size per graph, one integer per line.

## Algorithm
Minimum vertex cover = N - maximum independent set.
Maximum independent set is computed as a maximum clique on the complement graph
using a Tomita-style branch-and-bound with greedy coloring and int bitmasks,
after splitting the graph into connected components.

## Usage
    python3 main.py < sample.txt
Expected output: 3 / 3 / 2

## Tests
    python3 test_main.py
300 random graphs verified against brute force, edge cases, and N=40 benchmarks.
See TEST_REPORT.md for real results.
