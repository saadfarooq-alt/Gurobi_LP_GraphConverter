# main.py

import sys
from parser.gurobi_reader import read_lp

def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <path_to_lp_file>")
        sys.exit(1)

    lp_file = sys.argv[1]

    try:
        variables, constraints = read_lp(lp_file)
    except Exception as e:
        print(f"Error reading LP file: {e}")
        sys.exit(1)

    print("\n=== VARIABLES ===")
    for var, info in variables.items():
        print(f"{var}: lb={info['lb']}, ub={info['ub']}, type={info['type']}")

    print("\n=== CONSTRAINTS ===")
    for cname, cinfo in constraints.items():
        coeffs_str = " + ".join(
            f"{coef}*{var}" for var, coef in cinfo["coeffs"].items()
        )
        print(f"{cname}: {coeffs_str} {cinfo['sense']} {cinfo['rhs']}")

if __name__ == "__main__":
    main()
