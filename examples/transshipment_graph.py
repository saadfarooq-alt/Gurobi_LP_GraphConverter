# transshipment_graph.py

import networkx as nx
import matplotlib.pyplot as plt

def build_transshipment_graph():
    # Nodes by type
    supply_nodes = ["S1", "S2"]
    trans_nodes = ["T1"]
    demand_nodes = ["D1", "D2"]

    # Edges: (from, to, cost)
    edges = [
        ("S1", "T1", 2),
        ("S1", "D1", 4),
        ("S1", "D2", 5),
        ("S2", "T1", 3),
        ("S2", "D1", 2),
        ("S2", "D2", 3),
        ("T1", "D1", 1),
        ("T1", "D2", 2)
    ]

    G = nx.DiGraph()

    # Add nodes with attributes
    for node in supply_nodes:
        G.add_node(node, type="supply")
    for node in trans_nodes:
        G.add_node(node, type="transshipment")
    for node in demand_nodes:
        G.add_node(node, type="demand")

    # Add edges with cost as weight
    for u, v, w in edges:
        G.add_edge(u, v, weight=w)

    return G

def visualize_graph(G):
    # Positions for bipartite-ish layout
    pos = {}
    # Supply on the left
    pos.update({n: (0, i) for i, n in enumerate([n for n, d in G.nodes(data=True) if d["type"]=="supply"])})
    # Transshipment in the middle
    pos.update({n: (1, i) for i, n in enumerate([n for n, d in G.nodes(data=True) if d["type"]=="transshipment"])})
    # Demand on the right
    pos.update({n: (2, i) for i, n in enumerate([n for n, d in G.nodes(data=True) if d["type"]=="demand"])})

    # Draw nodes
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
    G = build_transshipment_graph()
    visualize_graph(G)
