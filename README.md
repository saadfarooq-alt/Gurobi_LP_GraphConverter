# Gurobi LP Graph Converter

Convert Gurobi `.lp` models into graph-oriented structures for inspection and visualization.

## What is in this repository

This project currently includes two graph workflows:

1. **General LP → weighted incidence graph**
   - Reads an LP file with `gurobipy`
   - Extracts variable/constraint structure
   - Builds a weighted node–arc incidence matrix
   - Converts the matrix to a NetworkX graph
   - Visualizes the resulting graph in a window

2. **Transshipment-focused directed graph utilities**
   - A small hard-coded transshipment example graph
   - A parser that infers supply/transshipment/demand node sets from LP variable + constraint naming

## Repository layout

```text
main.py                          # CLI entry point for LP -> incidence matrix -> NetworkX graph
parser/
  gurobi_reader.py               # Reads .lp with gurobipy, extracts variables/constraints
graph/
  incidence_matrix.py            # Builds weighted incidence matrix
  nx_builder.py                  # Converts incidence matrix + arc list into NetworkX graph
  transshipment.py               # Hard-coded directed transshipment demo graph
examples/
  example.lp                     # Small generic LP example
  transshipment.lp               # Transshipment LP example
  transshipment_eg2.lp           # Additional transshipment-style LP
  transshipment_graph.py         # LP-driven transshipment graph parser/visualizer
