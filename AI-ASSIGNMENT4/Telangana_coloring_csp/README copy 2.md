# Task 2 — Telangana 33 Districts Map Coloring (CSP)

## Problem Statement
Color all 33 districts of Telangana such that no two adjacent (border-sharing) districts have the same color, using the minimum number of colors.

## CSP Formulation

| Component   | Definition |
|-------------|------------|
| Variables   | Each of the 33 Telangana districts |
| Domain      | {Red, Green, Blue, Yellow, Orange, Purple} per variable |
| Constraints | Adjacent districts must have different colors |

## Districts Covered (33)
Adilabad, Kumurambheem Asifabad, Mancherial, Nirmal, Nizamabad, Jagtial, Peddapalli, Karimnagar, Rajanna Sircilla, Kamareddy, Medak, Siddipet, Jangaon, Jayashankar Bhupalapally, Mulugu, Bhadradri Kothagudem, Khammam, Suryapet, Nalgonda, Yadadri Bhuvanagiri, Medchal-Malkajgiri, Hyderabad, Rangareddy, Vikarabad, Sangareddy, Mahabubabad, Warangal Urban, Warangal Rural, Hanamkonda, Mahabubnagar, Nagarkurnool, Jogulamba Gadwal, Wanaparthy.

## Algorithm
- **Backtracking Search** with:
  - **Forward Checking** — eliminates inconsistent values from unassigned neighbours
  - **MRV** (Minimum Remaining Values) — picks most constrained district next
  - **Least Constraining Value** — orders colors to maximize future flexibility

## How to Run
```bash
pip install matplotlib networkx
python telangana_csp.py
```

## Output
- Console: full district → color mapping + stats
- File: `telangana_output.png` — graph visualisation of the coloring
