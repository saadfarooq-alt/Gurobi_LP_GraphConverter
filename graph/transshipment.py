# transshipment_graph_general.py

import networkx as nx
import matplotlib.pyplot as plt
import gurobipy as gp
import re
import sys

def parse_transshipment_lp(lp_file):
    """
    Parses a transshipment LP and extracts:
    - nodes: supply, transshipment, demand
    - edges with cost weights
    """
    model = gp.read(lp_file)

    # --- Parse objective for costs ---
    obj = model.getObjective()
    edges = []

    for var in model.getVars():
        coeff = obj.getCoeff(var)
        # Variable name format: x_S1_T1
        match = re.match(r"x_(\w+)_(\w+)", var.varName)
        if match:
            u, v = match.groups()
            edges.append((u, v, coeff))

    # --- Parse constraints for node types ---
    supply_nodes = set()
    demand_nodes = set()
    trans_nodes = set()

    for constr in model.getConstrs():
        name = constr.constrName.lower()
        # Heuristic based on constraint name
        if "supply" in name:
            for var in model.getVars():
                if model.getCoeff(constr, var) != 0:
                    match = re.match(r"x_(\w+)_(\w+)", var.varName)
                    if match:
                        u, _ = match.groups()
                        supply_nodes.add(u)
        elif "demand" in name:
            for var in model.getVars():
                if model.getCoeff(constr, var) != 0:
                    match = re.match(r"x_(\w+)_(\w+)", var.varName)
                    if match:
                        _, v = match.groups()
                        demand_nodes.add(v)
        else:
            for var in model.getVars():
                if model.getCoeff(constr, var) != 0:
                    match = re.match(r"x_(\w+)_(\w+)", var.varName)
                    if match:
                        u, v = match.groups()
                        if u not in supply_nodes and u not in demand_nodes:
                            trans_nodes.add(u)
                        if v not in supply_nodes and v not in demand_nodes:
                            trans_nodes.add(v)

    return supply_nodes, trans_nodes, demand_nodes, edges


def build_graph(supply_nodes, trans_nodes, demand_nodes, edges):
    G = nx.DiGraph()

    # Add nodes
    for n in supply_nodes:
        G.add_node(n, type="supply")
    for n in trans_nodes:
        G.add_node(n, type="transshipment")
    for n in demand_nodes:
        G.add_node(n, type="demand")

    # Add edges with cost weights
    for u, v, w in edges:
        G.add_edge(u, v, weight=w)

    return G


def visualize_graph(G):
    # Layout: supply -> transshipment -> demand
    pos = {}
    pos.update({n: (0, i) for i, n in enumerate([n for n, d in G.nodes(data=True) if d["type"] == "supply"])})
    pos.update({n: (1, i) for i, n in enumerate([n for n, d in G.nodes(data=True) if d["type"] == "transshipment"])})
    pos.update({n: (2, i) for i, n in enumerate([n for n, d in G.nodes(data=True) if d["type"] == "demand"])})

    # Colors
    node_colors = []
    for n, d in G.nodes(data=True):
        if d["type"] == "supply":
            node_colors.append("lightgreen")
        elif d["type"] == "transshipment":
            node_colors.append("orange")
        else:
            node_colors.append("lightblue")

    nx.draw(G, pos, with_labels=True, node_color=node_colors, node_size=1500, arrowsize=20)
    edge_labels = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    plt.title("Transshipment Problem Graph")
    plt.show()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python transshipment_graph_general.py <path_to_lp_file>")
        sys.exit(1)

    lp_file = sys.argv[1]
    supply, trans, demand, edges = parse_transshipment_lp(lp_file)
    G = build_graph(supply, trans, demand, edges)
    visualize_graph(G)
