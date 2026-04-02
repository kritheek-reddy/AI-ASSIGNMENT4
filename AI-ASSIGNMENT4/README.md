# AI Assignment 4 — Constraint Satisfaction Problems (CSP)

## Overview
Four CSP problems implemented in Python using **Backtracking Search** with **Forward Checking** and **MRV (Minimum Remaining Values)** heuristic.

| Folder | Task |
|--------|------|
| `1_australia_map_coloring/` | Map coloring for 7 Australian states/territories |
| `2_telangana_map_coloring/` | Map coloring for 33 Telangana districts |
| `3_sudoku_csp/`             | Sudoku solver (ref. 5.2.6) |
| `4_cryptarithmetic_csp/`    | SEND + MORE = MONEY (ref. Fig. 5.2a) |

## Common CSP Framework

All four tasks share the same core algorithm:

```
function BACKTRACKING-SEARCH(csp):
    return BACKTRACK({}, csp)

function BACKTRACK(assignment, csp):
    if assignment complete → return assignment
    var ← SELECT-UNASSIGNED-VARIABLE(csp)   # MRV
    for value in ORDER-DOMAIN-VALUES(var):   # Least Constraining Value
        if value consistent with assignment:
            assignment[var] ← value
            inferences ← FORWARD-CHECK(csp, var, value)
            if inferences ≠ failure:
                result ← BACKTRACK(assignment, csp)
                if result ≠ failure → return result
        remove {var=value} from assignment
    return failure
```

## Requirements
```bash
pip install matplotlib networkx   # needed for Tasks 1 & 2 only
# Tasks 3 & 4 use pure Python
```

## How to Run Each Task
```bash
cd 1_australia_map_coloring && python australia_csp.py
cd 2_telangana_map_coloring && python telangana_csp.py
cd 3_sudoku_csp             && python sudoku_csp.py
cd 4_cryptarithmetic_csp    && python cryptarithmetic_csp.py
```
