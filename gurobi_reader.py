# gurobi_reader.py

import gurobipy as gp

def read_lp(file_path):
    """
    Reads a Gurobi .lp file and returns variables and constraints info.

    Args:
        file_path (str): Path to the .lp file

    Returns:
        variables (dict): {var_name: {'lb': float, 'ub': float, 'type': str}}
        constraints (dict): {constr_name: {'sense': str, 'rhs': float, 'coeffs': {var_name: coeff}}}
    """
    # Read the LP file into a Gurobi model
    model = gp.read(file_path)
    
  # --- Extract variables ---
    variables = {}
    for var in model.getVars():
        variables[var.varName] = {
            'lb': var.lb,
            'ub': var.ub,
            'type': var.vType  # 'C', 'I', or 'B'
        }
