"""
Task 2 — Telangana 33 Districts Map Coloring using CSP
Colors all 33 districts so no two adjacent districts share a color.
Uses Backtracking with Forward Checking + MRV heuristic.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx

# ── 1. 33 Districts of Telangana ─────────────────────────────────────────────

DISTRICTS = [
    'Adilabad', 'Kumurambheem_Asifabad', 'Mancherial', 'Nirmal',
    'Nizamabad', 'Jagtial', 'Peddapalli', 'Karimnagar',
    'Rajanna_Sircilla', 'Kamareddy', 'Medak', 'Siddipet',
    'Jangaon', 'Jayashankar_Bhupalapally', 'Mulugu', 'Bhadradri_Kothagudem',
    'Khammam', 'Suryapet', 'Nalgonda', 'Yadadri_Bhuvanagiri',
    'Medchal_Malkajgiri', 'Hyderabad', 'Rangareddy', 'Vikarabad',
    'Sangareddy', 'Mahabubabad', 'Warangal_Urban', 'Warangal_Rural',
    'Hanamkonda', 'Mahabubnagar', 'Nagarkurnool', 'Jogulamba_Gadwal',
    'Wanaparthy',
]

# Adjacency based on actual Telangana district borders
NEIGHBORS = {
    'Adilabad':                  ['Kumurambheem_Asifabad', 'Nirmal', 'Mancherial'],
    'Kumurambheem_Asifabad':     ['Adilabad', 'Mancherial'],
    'Mancherial':                ['Adilabad', 'Kumurambheem_Asifabad', 'Nirmal', 'Jagtial', 'Peddapalli'],
    'Nirmal':                    ['Adilabad', 'Mancherial', 'Jagtial', 'Nizamabad', 'Kamareddy'],
    'Nizamabad':                 ['Nirmal', 'Kamareddy', 'Sangareddy'],
    'Jagtial':                   ['Mancherial', 'Nirmal', 'Karimnagar', 'Rajanna_Sircilla', 'Peddapalli'],
    'Peddapalli':                ['Mancherial', 'Jagtial', 'Karimnagar', 'Jayashankar_Bhupalapally', 'Mulugu'],
    'Karimnagar':                ['Jagtial', 'Peddapalli', 'Rajanna_Sircilla', 'Siddipet', 'Yadadri_Bhuvanagiri'],
    'Rajanna_Sircilla':          ['Jagtial', 'Karimnagar', 'Siddipet', 'Kamareddy', 'Nizamabad'],
    'Kamareddy':                 ['Nizamabad', 'Nirmal', 'Rajanna_Sircilla', 'Medak', 'Sangareddy'],
    'Medak':                     ['Kamareddy', 'Sangareddy', 'Siddipet', 'Medchal_Malkajgiri'],
    'Siddipet':                  ['Karimnagar', 'Rajanna_Sircilla', 'Kamareddy', 'Medak', 'Medchal_Malkajgiri', 'Yadadri_Bhuvanagiri'],
    'Jangaon':                   ['Warangal_Rural', 'Hanamkonda', 'Suryapet', 'Yadadri_Bhuvanagiri', 'Medchal_Malkajgiri'],
    'Jayashankar_Bhupalapally':  ['Peddapalli', 'Mulugu', 'Mahabubabad', 'Warangal_Rural', 'Hanamkonda'],
    'Mulugu':                    ['Peddapalli', 'Jayashankar_Bhupalapally', 'Bhadradri_Kothagudem'],
    'Bhadradri_Kothagudem':      ['Mulugu', 'Mahabubabad', 'Khammam'],
    'Khammam':                   ['Bhadradri_Kothagudem', 'Mahabubabad', 'Suryapet', 'Nalgonda'],
    'Suryapet':                  ['Khammam', 'Nalgonda', 'Jangaon', 'Yadadri_Bhuvanagiri'],
    'Nalgonda':                  ['Khammam', 'Suryapet', 'Yadadri_Bhuvanagiri', 'Medchal_Malkajgiri', 'Rangareddy', 'Mahabubnagar'],
    'Yadadri_Bhuvanagiri':       ['Karimnagar', 'Siddipet', 'Medchal_Malkajgiri', 'Jangaon', 'Suryapet', 'Nalgonda'],
    'Medchal_Malkajgiri':        ['Medak', 'Siddipet', 'Jangaon', 'Yadadri_Bhuvanagiri', 'Nalgonda', 'Hyderabad', 'Rangareddy', 'Sangareddy'],
    'Hyderabad':                 ['Medchal_Malkajgiri', 'Rangareddy'],
    'Rangareddy':                ['Hyderabad', 'Medchal_Malkajgiri', 'Nalgonda', 'Mahabubnagar', 'Vikarabad', 'Sangareddy'],
    'Vikarabad':                 ['Rangareddy', 'Sangareddy', 'Mahabubnagar'],
    'Sangareddy':                ['Nizamabad', 'Kamareddy', 'Medak', 'Medchal_Malkajgiri', 'Rangareddy', 'Vikarabad'],
    'Mahabubabad':               ['Jayashankar_Bhupalapally', 'Bhadradri_Kothagudem', 'Khammam', 'Warangal_Rural', 'Jangaon'],
    'Warangal_Urban':            ['Warangal_Rural', 'Hanamkonda'],
    'Warangal_Rural':            ['Jayashankar_Bhupalapally', 'Mahabubabad', 'Jangaon', 'Hanamkonda', 'Warangal_Urban'],
    'Hanamkonda':                ['Jayashankar_Bhupalapally', 'Warangal_Rural', 'Warangal_Urban', 'Jangaon'],
    'Mahabubnagar':              ['Rangareddy', 'Nalgonda', 'Vikarabad', 'Nagarkurnool', 'Wanaparthy'],
    'Nagarkurnool':              ['Mahabubnagar', 'Wanaparthy', 'Jogulamba_Gadwal', 'Nalgonda'],
    'Jogulamba_Gadwal':          ['Nagarkurnool', 'Wanaparthy'],
    'Wanaparthy':                ['Mahabubnagar', 'Nagarkurnool', 'Jogulamba_Gadwal'],
}

COLORS = ['Red', 'Green', 'Blue', 'Yellow', 'Orange', 'Purple']

# ── 2. CSP Solver (same engine as Task 1) ────────────────────────────────────

class MapColoringCSP:
    def __init__(self, variables, neighbors, colors):
        self.variables  = variables
        self.neighbors  = neighbors
        self.colors     = colors
        self.domains    = {v: list(colors) for v in variables}
        self.assignment = {}
        self.nodes_explored = 0

    def is_consistent(self, var, color, assignment):
        for nb in self.neighbors.get(var, []):
            if nb in assignment and assignment[nb] == color:
                return False
        return True

    def forward_check(self, var, color, domains):
        new_domains = {v: list(d) for v, d in domains.items()}
        for nb in self.neighbors.get(var, []):
            if nb not in self.assignment:
                if color in new_domains[nb]:
                    new_domains[nb].remove(color)
                if not new_domains[nb]:
                    return None
        return new_domains

    def select_unassigned_variable(self, domains):
        unassigned = [v for v in self.variables if v not in self.assignment]
        return min(unassigned, key=lambda v: len(domains[v]))

    def order_domain_values(self, var, domains):
        def least_constraining(color):
            return sum(
                1 for nb in self.neighbors.get(var, [])
                if nb not in self.assignment and color in domains[nb]
            )
        return sorted(domains[var], key=least_constraining)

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
        return self.assignment if self.backtrack(self.domains) else None


# ── 3. Visualisation ─────────────────────────────────────────────────────────

COLOR_HEX = {
    'Red':    '#E74C3C',
    'Green':  '#27AE60',
    'Blue':   '#3498DB',
    'Yellow': '#F1C40F',
    'Orange': '#E67E22',
    'Purple': '#8E44AD',
}

# Approximate positions (lon, lat) for district centres
POS = {
    'Adilabad':                  (78.5,  19.7),
    'Kumurambheem_Asifabad':     (79.5,  19.6),
    'Mancherial':                (79.45, 18.87),
    'Nirmal':                    (78.35, 18.85),
    'Nizamabad':                 (78.1,  18.67),
    'Jagtial':                   (79.0,  18.78),
    'Peddapalli':                (79.4,  18.6),
    'Karimnagar':                (79.12, 18.44),
    'Rajanna_Sircilla':          (78.8,  18.38),
    'Kamareddy':                 (78.3,  18.32),
    'Medak':                     (78.25, 18.05),
    'Siddipet':                  (78.85, 18.1),
    'Jangaon':                   (79.15, 17.73),
    'Jayashankar_Bhupalapally':  (79.9,  18.2),
    'Mulugu':                    (80.0,  18.0),
    'Bhadradri_Kothagudem':      (80.6,  17.55),
    'Khammam':                   (80.15, 17.25),
    'Suryapet':                  (79.63, 17.15),
    'Nalgonda':                  (79.27, 17.05),
    'Yadadri_Bhuvanagiri':       (79.3,  17.55),
    'Medchal_Malkajgiri':        (78.55, 17.7),
    'Hyderabad':                 (78.48, 17.38),
    'Rangareddy':                (78.0,  17.25),
    'Vikarabad':                 (77.9,  17.35),
    'Sangareddy':                (77.95, 17.62),
    'Mahabubabad':               (80.0,  17.6),
    'Warangal_Urban':            (79.58, 17.98),
    'Warangal_Rural':            (79.6,  17.85),
    'Hanamkonda':                (79.55, 17.95),
    'Mahabubnagar':              (77.99, 16.74),
    'Nagarkurnool':              (78.33, 16.5),
    'Jogulamba_Gadwal':          (77.8,  16.23),
    'Wanaparthy':                (78.07, 16.37),
}

def visualise(assignment):
    G = nx.Graph()
    G.add_nodes_from(DISTRICTS)
    for d, nbs in NEIGHBORS.items():
        for nb in nbs:
            G.add_edge(d, nb)

    node_colors = [COLOR_HEX[assignment[d]] for d in G.nodes()]
    labels = {d: d.replace('_', '\n') for d in DISTRICTS}

    plt.figure(figsize=(18, 16))
    nx.draw_networkx(
        G,
        pos=POS,
        node_color=node_colors,
        node_size=1800,
        font_size=5.5,
        font_weight='bold',
        edge_color='#444444',
        width=1.2,
        labels=labels,
        with_labels=True,
    )

    used_colors = sorted(set(assignment.values()))
    legend_patches = [
        mpatches.Patch(color=COLOR_HEX[c], label=c) for c in used_colors
    ]
    plt.legend(handles=legend_patches, loc='lower left', fontsize=11, title='Colors')
    plt.title('Telangana 33 Districts — Map Coloring (CSP)', fontsize=16, fontweight='bold', pad=20)
    plt.axis('off')
    plt.tight_layout()
    plt.savefig('telangana_output.png', dpi=180)
    plt.show()
    print("Saved → telangana_output.png")


# ── 4. Main ───────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    csp = MapColoringCSP(DISTRICTS, NEIGHBORS, COLORS)
    solution = csp.solve()

    if solution:
        print("\n✅ Solution found!\n")
        print(f"{'District':<35} {'Color'}")
        print("-" * 45)
        for d in DISTRICTS:
            print(f"{d:<35} {solution[d]}")
        print(f"\nNodes explored : {csp.nodes_explored}")
        print(f"Colors used    : {len(set(solution.values()))}")
        visualise(solution)
    else:
        print("❌ No solution found.")
