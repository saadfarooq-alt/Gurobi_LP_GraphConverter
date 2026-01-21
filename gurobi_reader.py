# parser/gurobi_reader.py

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

    # --- Extract constraints ---
    constraints = {}
    for constr in model.getConstrs():
        # Extract non-zero coefficients for each variable in this constraint
        coeffs = {var.varName: model.getCoeff(constr, var)
                  for var in model.getVars() if model.getCoeff(constr, var) != 0}

        constraints[constr.constrName] = {
            'sense': constr.Sense,  # '=' '<' '>'
            'rhs': constr.RHS,
            'coeffs': coeffs
        }

    return variables, constraints

# --- Test code (optional) ---
if __name__ == "__main__":
    lp_file = "example.lp"  # Replace with your LP file path
    vars_info, constrs_info = read_lp(lp_file)

    print("Variables:")
    for v, info in vars_info.items():
        print(v, info)

    print("\nConstraints:")
    for c, info in constrs_info.items():
        print(c, info)
