#!/usr/bin/env python3
"""Generate canneal netlists of arbitrary size (format: header 'N max_x max_y', then
'name type fanin1 fanin2 END' per element). PARSEC native = 2.5M elements; the official
input tarballs are not redistributed with this repo, so we generate equivalents.
Usage: gen_netlist.py N GRID OUT  (e.g. 2500000 2500 2500000.nets; requires N < GRID*GRID)
Deterministic: seed=42. Used for the zsim translation study (2026-12-28)."""
import random, sys
n, grid, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
assert n < grid*grid, "num_elements must be < grid^2 (netlist.cpp asserts this)"
random.seed(42)
with open(out, "w") as f:
    f.write(f"{n}\t{grid}\t{grid}\n")
    for i in range(n):
        f.write(f"e{i:x}\t1\te{random.randrange(n):x}\te{random.randrange(n):x}\tEND\n")
