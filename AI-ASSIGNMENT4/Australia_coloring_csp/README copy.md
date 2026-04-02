# Task 1 — Australia Map Coloring (CSP)

## Problem Statement
Color the 7 principal states and territories of Australia — WA, NT, SA, Q, NSW, V, T — using the minimum number of colors such that no two adjacent regions share the same color.

## CSP Formulation

| Component   | Definition |
|-------------|------------|
| Variables   | Each state/territory: WA, NT, SA, Q, NSW, V, T |
| Domain      | {Red, Green, Blue, Yellow} for every variable |
| Constraints | Adjacent states must have different colors |

## Adjacency Graph
```
WA  — NT, SA
NT  — WA, SA, Q
SA  — WA, NT, Q, NSW, V
Q   — NT, SA, NSW
NSW — SA, Q, V
V   — SA, NSW
T   — (island, no neighbours)
```

## Algorithm
- **Backtracking Search** with:
  - **Forward Checking** — prunes domains after each assignment
  - **MRV** (Minimum Remaining Values) — selects the most constrained variable next
  - **Least Constraining Value** — tries the value that rules out fewest neighbour options first

## How to Run
```bash
pip install matplotlib networkx
python australia_csp.py
```

## Output
- Console: coloring assignment + nodes explored + colors used
- File: `australia_output.png` — graph visualisation
