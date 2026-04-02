"""
Task 1 — Australia Map Coloring using CSP
Colors 7 principal states/territories so no two adjacent regions share a color.
Uses Backtracking with Forward Checking + MRV + Degree heuristics.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx
from collections import defaultdict

# ── 1. Problem Definition ────────────────────────────────────────────────────

STATES = ['WA', 'NT', 'SA', 'Q', 'NSW', 'V', 'T']

NEIGHBORS = {
    'WA':  ['NT', 'SA'],
    'NT':  ['WA', 'SA', 'Q'],
    'SA':  ['WA', 'NT', 'Q', 'NSW', 'V'],
    'Q':   ['NT', 'SA', 'NSW'],
    'NSW': ['SA', 'Q', 'V'],
    'V':   ['SA', 'NSW'],
    'T':   []           # Tasmania is an island – no land neighbours
}

COLORS = ['Red', 'Green', 'Blue', 'Yellow']

# ── 2. CSP Solver ────────────────────────────────────────────────────────────

class MapColoringCSP:
    def __init__(self, variables, neighbors, colors):
        self.variables = variables
        self.neighbors = neighbors
        self.colors    = colors
        self.domains   = {v: list(colors) for v in variables}
        self.assignment = {}
        self.nodes_explored = 0

    # ── Constraint check ──────────────────────────────────────────────────
    def is_consistent(self, var, color, assignment):
        for nb in self.neighbors[var]:
            if nb in assignment and assignment[nb] == color:
                return False
        return True

    # ── Forward Checking ──────────────────────────────────────────────────
    def forward_check(self, var, color, domains):
        new_domains = {v: list(d) for v, d in domains.items()}
        for nb in self.neighbors[var]:
            if nb not in self.assignment:
                if color in new_domains[nb]:
                    new_domains[nb].remove(color)
                if not new_domains[nb]:
                    return None          # domain wipe-out
        return new_domains

    # ── MRV heuristic ─────────────────────────────────────────────────────
    def select_unassigned_variable(self, domains):
        unassigned = [v for v in self.variables if v not in self.assignment]
        # MRV: fewest remaining values
        mrv = min(unassigned, key=lambda v: len(domains[v]))
        return mrv

    # ── Degree heuristic (tie-breaker) ────────────────────────────────────
    def order_domain_values(self, var, domains):
        def least_constraining(color):
            count = 0
            for nb in self.neighbors[var]:
                if nb not in self.assignment and color in domains[nb]:
                    count += 1
            return count
        return sorted(domains[var], key=least_constraining)

    # ── Backtracking search ───────────────────────────────────────────────
    def backtrack(self, domains):
        if len(self.assignment) == len(self.variables):
            return True

        var = self.select_unassigned_variable(domains)

        for color in self.order_domain_values(var, domains):
            self.nodes_explored += 1
            if self.is_consistent(var, color, self.assignment):
                self.assignment[var] = color
                new_domains = self.forward_check(var, color, domains)
                if new_domains is not None:
                    if self.backtrack(new_domains):
                        return True
                del self.assignment[var]

        return False

    def solve(self):
        success = self.backtrack(self.domains)
        return self.assignment if success else None


# ── 3. Visualisation ─────────────────────────────────────────────────────────

COLOR_MAP = {
    'Red':    '#E74C3C',
    'Green':  '#27AE60',
    'Blue':   '#2980B9',
    'Yellow': '#F1C40F',
}

# Approximate (lon, lat) centres for layout
POS = {
    'WA':  (121.6, -26.0),
    'NT':  (133.4, -19.5),
    'SA':  (135.5, -30.0),
    'Q':   (144.5, -22.5),
    'NSW': (146.5, -32.0),
    'V':   (144.5, -37.0),
    'T':   (146.5, -42.0),
}

def visualise(assignment):
    G = nx.Graph()
    G.add_nodes_from(STATES)
    for state, nbs in NEIGHBORS.items():
        for nb in nbs:
            G.add_edge(state, nb)

    node_colors = [COLOR_MAP[assignment[s]] for s in G.nodes()]

    plt.figure(figsize=(10, 7))
    nx.draw_networkx(
        G,
        pos=POS,
        node_color=node_colors,
        node_size=3000,
        font_size=12,
        font_weight='bold',
        edge_color='#555555',
        width=2,
        with_labels=True,
    )

    legend_patches = [
        mpatches.Patch(color=COLOR_MAP[c], label=f"{c} — "
                       + ", ".join(s for s in STATES if assignment.get(s) == c))
        for c in COLORS if any(assignment.get(s) == c for s in STATES)
    ]
    plt.legend(handles=legend_patches, loc='lower left', fontsize=10)
    plt.title('Australia Map Coloring — CSP Solution', fontsize=15, fontweight='bold')
    plt.axis('off')
    plt.tight_layout()
    plt.savefig('australia_output.png', dpi=150)
    plt.show()
    print("Saved → australia_output.png")


# ── 4. Main ───────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    csp = MapColoringCSP(STATES, NEIGHBORS, COLORS)
    solution = csp.solve()

    if solution:
        print("\n✅ Solution found!\n")
        print(f"{'State':<8} {'Color'}")
        print("-" * 18)
        for state in STATES:
            print(f"{state:<8} {solution[state]}")
        print(f"\nNodes explored : {csp.nodes_explored}")
        print(f"Colors used    : {len(set(solution.values()))}")
        visualise(solution)
    else:
        print("❌ No solution found.")
