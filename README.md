# Gurobi LP Graph Visualizer

## Overview

Linear programs often encode rich structural information, but that structure is difficult to see when models are represented purely as algebraic constraints. This project provides a tool that **parses Gurobi `.lp` files and converts them into graph representations**, enabling structural inspection, visualization, and analysis of optimization models.

The primary focus of the project is to construct a **constraint–variable bipartite graph**, where:

* Each constraint is represented as a node
* Each decision variable is represented as a node
* An edge connects a variable to a constraint if the variable appears in that constraint
* Edge weights correspond to the variable’s coefficient in the constraint

This representation makes dependencies explicit and supports both visualization and downstream graph-based analysis.

---

## Motivation

When working with large or automatically generated LPs, it is often hard to answer questions such as:

* Which variables interact with which constraints?
* Are there dense or sparse regions in the model?
* Does the LP exhibit recognizable structure (e.g., network flow–like behavior)?

By translating LPs into graphs, this tool helps:

* **Debug optimization models**
* **Understand model structure at scale**
* **Support teaching and visualization of optimization concepts**
* **Lay groundwork for structural detection (e.g., flow models, decomposable subproblems)**

---

## Features

* Parses standard Gurobi `.lp` files using Gurobi’s native API
* Extracts variables, constraints, and coefficients reliably
* Constructs a constraint–variable bipartite graph using NetworkX
* Stores semantic information as graph attributes (constraint type, coefficients, etc.)
* Supports graph visualization via standard Python plotting tools

---

## High-Level Architecture

The project is structured to separate concerns cleanly:

```
parser/        # Reads and interprets .lp files
  └── gurobi_reader.py

graph/         # Converts parsed models into graph representations
  └── builder.py

visualize/     # Handles layout and visualization
  └── draw.py

main.py        # Entry point
```

This design allows the parsing, graph construction, and visualization components to evolve independently.

---

## Graph Model

The current implementation builds a **bipartite graph**:

* **Left partition:** Constraints
* **Right partition:** Variables
* **Edges:** Variable appears in constraint
* **Edge attributes:** Coefficient value

This approach is general and works for *any* linear program, regardless of domain.

Future versions may extend this to detect and extract specialized graph structures (e.g., flow networks).

---

## Technologies Used

* **Python 3**
* **Gurobi (`gurobipy`)** for reliable LP parsing
* **NetworkX** for graph representation and manipulation
* **Matplotlib / Graphviz** (optional) for visualization

---

## Example Use Case

1. Provide a `.lp` file describing a linear program
2. Parse the model and extract constraints and variables
3. Construct the corresponding bipartite graph
4. Visualize or export the graph for analysis

This workflow makes it easier to reason about large or complex LPs beyond raw algebraic form.

---

## Limitations

* Requires a working Gurobi installation and license
* Currently focuses on structural representation, not optimization or solution analysis
* Visualization layout may become cluttered for very large models

---

## Future Work

* Detection of network flow and other special LP structures
* Interactive visualizations for large graphs
* Export to GraphML / JSON for downstream tooling
* Integration with solution values (e.g., highlighting active constraints)

---

## Background

This project was developed as an exploration at the intersection of **optimization, graph theory, and software tooling**, with the goal of making mathematical structure more accessible through visualization and analysis.
