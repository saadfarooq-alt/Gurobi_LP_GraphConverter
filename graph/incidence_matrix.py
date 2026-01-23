# graph/incidence_matrix.py

import numpy as np

def build_weighted_incidence_matrix(variables, constraints):
    """
    Builds a weighted node–arc incidence matrix for an LP.

    Nodes:
        - Variables
        - Constraints

    Arcs:
        - Variable -> Constraint if variable appears in constraint

    Incidence convention:
        +coeff  at variable node
        -coeff  at constraint node

    Returns:
        B (np.ndarray): incidence matrix (nodes x arcs)
        node_index (dict): node name -> row index
        arc_list (list): list of (var, constraint) arcs
    """

    # --- Nodes ---
    var_nodes = list(variables.keys())
    constr_nodes = list(constraints.keys())
    nodes = var_nodes + constr_nodes

    node_index = {node: i for i, node in enumerate(nodes)}

    # --- Arcs ---
    arc_list = []
    arc_weights = []

    for cname, cinfo in constraints.items():
        for var, coeff in cinfo["coeffs"].items():
            arc_list.append((var, cname))
            arc_weights.append(coeff)

    num_nodes = len(nodes)
    num_arcs = len(arc_list)

    # --- Incidence Matrix ---
    B = np.zeros((num_nodes, num_arcs))

    for j, ((var, cname), weight) in enumerate(zip(arc_list, arc_weights)):
        B[node_index[var], j] = weight
        B[node_index[cname], j] = -weight

    return B, node_index, arc_list

