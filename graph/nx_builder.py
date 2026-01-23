# graph/nx_builder.py

import networkx as nx

def incidence_to_networkx(B, node_index, arc_list):
    """
    Converts a weighted node–arc incidence matrix into a NetworkX graph.

    Args:
        B (np.ndarray): incidence matrix (nodes x arcs)
        node_index (dict): node name -> row index
        arc_list (list): list of (variable, constraint) arcs

    Returns:
        G (nx.Graph): bipartite graph with weights
    """

    G = nx.Graph()

    # Reverse node_index for lookup
    index_node = {i: n for n, i in node_index.items()}

    # Add nodes
    for node in node_index:
        node_type = "variable" if node not in arc_list else "constraint"
        G.add_node(node)

    # Add edges using arc list
    for j, (var, constr) in enumerate(arc_list):
        weight = abs(B[node_index[var], j])
        G.add_edge(var, constr, weight=weight)

    return G
