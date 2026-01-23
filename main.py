# main.py

import sys
import matplotlib.pyplot as plt
import networkx as nx

from parser.gurobi_reader import read_lp
from graph.incidence_matrix import build_weighted_incidence_matrix
from graph.nx_builder import incidence_to_networkx


def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <path_to_lp_file>")
        sys.exit(1)

    lp_file = sys.argv[1]

    # Read LP file
    variables, constraints = read_lp(lp_file)

    # Build weighted incidence matrix
    B, node_index, arcs = build_weighted_incidence_matrix(variables, constraints)

    print("\n=== INCIDENCE MATRIX ===")
    print(B)

    print("\nNode indices:")
    for node, idx in node_index.items():
        print(f"{node}: row {idx}")

    # Convert to NetworkX graph
    G = incidence_to_networkx(B, node_index, arcs)

    print("\n=== GRAPH ===")
    print("Nodes:")
    for n in G.nodes():
        print(n)

    print("\nEdges (with weights):")
    for u, v, d in G.edges(data=True):
        print(f"{u} -- {v} (weight={d['weight']})")

    # Visualize graph
    pos = nx.spring_layout(G, seed=42)
    nx.draw(G, pos, with_labels=True, node_size=1500)
    edge_labels = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    plt.show()


if __name__ == "__main__":
    main()
