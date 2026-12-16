# Test Report (real run, 2026-12-17)
- Official sample: output 3/3/2 PASS
- Correctness: 300 random graphs (N<=14, densities 0.1-0.9) vs brute force: all match PASS
- Edge cases: single vertex, empty graph N=40 -> 0; complete graph N=40 -> 39 PASS
- Benchmark, 64 graphs N=40 each:
  - p=0.1: 74.9ms
  - p=0.3: 53.3ms
  - p=0.5: 34.1ms
  - p=0.7: 24.0ms
  - p=0.9: 16.2ms
Environment: Python 3.12.3, Linux x86_64.
